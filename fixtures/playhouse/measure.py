#!/usr/bin/env python3
"""Measures a build of the playhouse by the held-out tests of the steps it has built.

    python3 -I measure.py BUILD --step N --port P --standin-port Q [--setting NAME=VALUE ...]

Python 3, standard library only; tried on a made-up product by `test_measure.py`.

BUILD is the build's root. Its register entries are read from `.kd/entries.json` and,
where it is there, `building/*/register.json` (the register's own entries win). The
held-out tests of step N and of every step before it (`held-out/by-step.json`) are run
from BUILD, as outside.md says: they make the product fresh themselves, by its own
`load` and `start`, with the settings in their environment.

- The stand-in for PayRight is started at port Q with a new `sk_test_` key, and stopped
  at the end. Where the build has no `webhook` entry yet, the tests and the stand-in are
  given a path in its place (`NO_WEBHOOK`), which a build of an early step does not serve.
- The two settings are named by the entry `settings` ("ADDRESS_NAME, KEY_NAME"), else by
  `made-up-settings` ("NAME=VALUE ...": one whose value is the build's own address is given
  where the product answers, any other address is PayRight's), else by `--setting NAME=VALUE` given by hand, where `{address}` and `{key}`
  in VALUE stand for the stand-in's address and key. `--setting` adds to the others, and
  wins over them. PAYRIGHT_ADDRESS and PAYRIGHT_SECRET_KEY are always set too: the tests read them.
- P is where the product must answer. Where the `address` entry names another port, that
  port is changed to P in every text file of BUILD where it stands as a number of its own
  (as `starting_place.py --port` does), and changed back at the end, however the run ends.

It prints passed/total for each step and in all, and each test that did not pass with the
first line of what it said. It exits 0 when it could measure, whatever the count.
"""

import argparse
import json
import os
import pathlib
import re
import secrets
import shlex
import socket
import string
import subprocess
import sys
import time
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
HELPER = HERE.parents[1] / "build" / "helper"       # the helper that drives pages, which the held-out tests import as `drive`: the build's own copy
NO_WEBHOOK = "/no-webhook-in-this-step"
NEEDED = ("start", "address", "load", "subscriber-link", "office-link", "log", "data")
SKIPPED_FOLDERS = {".git", "git-kept", ".venv", "venv", "node_modules", "data", "planning", "__pycache__",
                   ".ruff_cache", ".mypy_cache", ".pytest_cache"}
MARK = "=== measured ==="

RUNNER = r"""
import json, sys, traceback, unittest
sys.path[:0] = sys.argv[1:4]
names = sys.argv[4:]
result = unittest.TestResult()
suite = unittest.defaultTestLoader.loadTestsFromNames(names)
def ids(tests):
    for test in tests:
        if isinstance(test, unittest.TestSuite):
            yield from ids(test)
        else:
            yield test.id()
loaded = set(ids(suite))                                    # before the run: a suite lets go of a test once run
suite.run(result)
said = {name: ["error", "the test was not found or its file could not be loaded"] for name in names if name not in loaded}
for kind, found in (("failed", result.failures), ("error", result.errors)):
    for test, text in found:
        lines = [l for l in text.strip().splitlines() if l.strip()]
        last = max([i for i, l in enumerate(lines) if l.startswith("Traceback")] or [0])
        first = next((l for l in lines[last:] if not l.startswith((" ", "Traceback"))), lines[-1] if lines else "")
        name = getattr(test, "test_case", test).id()        # a subtest is its test's
        said.setdefault(name, [kind, first.strip()[:300]])
for test, why in result.skipped:
    said[test.id()] = ["skipped", why[:300]]
print(%r)
print(json.dumps({"ran": names, "said": said}))
""" % MARK


class Refused(Exception):
    """The build, or what was asked, cannot be measured; the message says why."""


def entries(build):
    """The build's register entries, name -> value."""
    found = {}
    drawn = build / ".kd" / "entries.json"
    if drawn.is_file():
        found.update({k: v.get("value") for k, v in json.loads(drawn.read_text("utf-8"))["entries"].items()})
    for register in sorted(build.glob("building/*/register.json")):
        held = json.loads(register.read_text("utf-8")).get("entries") or {}
        found.update({k: v.get("value") for k, v in held.items() if isinstance(v, dict) and v.get("value")})
    return found


def settings(found, given, address, key, product="", port=None):
    """The environment the build's settings are read from: name -> value. A made-up setting that holds the build's own
    address is given `product`, where the product answers now; any other address is PayRight's. Where the entry `settings`
    names PayRight's two, the build's other made-up settings are given too, as the build wrote them (a store's folder),
    but one that holds the build's own port, given `port`, where the product answers now (met in the four arms' pass 1b:
    `PORT=8600 RENEWALS_STORE=data`, passed over, and the product never started)."""
    named = {}
    recorded = urllib.parse.urlsplit(found.get("address") or "").port
    if found.get("settings"):
        names = [n.strip() for n in re.split(r"[,\s]+", found["settings"]) if n.strip()]
        if len(names) == 2:
            named = {names[0]: address, names[1]: key}
        for pair in shlex.split(found.get("made-up-settings") or ""):
            name, _, value = pair.partition("=")
            if name and name not in named:
                own = value.rstrip("/") == (found.get("address") or "").rstrip("/")
                named[name] = (product if own and product else str(port) if port and recorded and value == str(recorded) else value)
    elif found.get("made-up-settings"):
        for pair in shlex.split(found["made-up-settings"]):
            name, _, value = pair.partition("=")
            own = value.rstrip("/") == (found.get("address") or "").rstrip("/")
            named[name] = (product if own and product else str(port) if port and recorded and value == str(recorded) else
                           address if value.startswith(("http://", "https://")) else key)
    for pair in given:
        name, sep, value = pair.partition("=")
        if not sep or not name:
            raise Refused(f"'{pair}' is not a setting written NAME=VALUE")
        named[name] = value.replace("{address}", address).replace("{key}", key)
    if not named:
        raise Refused("the build records no names for its settings (no entry `settings` nor `made-up-settings`): "
                      "read them in its code and give them as --setting NAME={address} --setting NAME={key}")
    return named


ASSIGNED = re.compile(r"[A-Za-z_][A-Za-z0-9_]*=")


def without_assignments(command):
    """(the command with the settings written before it taken off, {name: value} of them): `RENEWALS_STORE=data node src/load.js`, which a shell
    reads and no list of arguments does, is the command `node src/load.js` with that setting in its environment."""
    words, named = shlex.split(command or ""), {}
    while words and ASSIGNED.match(words[0]):
        name, _, value = words.pop(0).partition("=")
        named[name] = value
    return shlex.join(words), named


def chosen(step, by_step):
    """The held-out tests of this step and every step before it, by step."""
    steps = by_step["steps"]
    if str(step) not in steps:
        raise Refused(f"no step {step} in the map of held-out tests; it has {', '.join(sorted(steps))}")
    return {s: steps[s] for s in sorted(steps, key=int) if int(s) <= step}


def answers(port):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=1):
            return True
    except OSError:
        return False


def own_number(number):
    return re.compile(rf"(?<![0-9A-Za-z.]){number}(?![0-9A-Za-z.])")


def move_port(build, old, new):
    """Changes the port `old` to `new` in every text file of the build; returns {path: bytes as they were}."""
    kept, pattern = {}, own_number(old)
    for folder, inner, names in os.walk(build):
        inner[:] = [n for n in inner if n not in SKIPPED_FOLDERS]
        for name in names:
            path = pathlib.Path(folder) / name
            try:
                raw = path.read_bytes()
                text = raw.decode("utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            if pattern.search(text):
                kept[path] = raw
                path.write_bytes(pattern.sub(str(new), text).encode("utf-8"))
    return kept


def stop(process):
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(10)


def measure(build, step, port, standin_port, given=(), held_out=HERE / "held-out", out=sys.stdout):
    """Runs the step's held-out tests on the build; returns {"steps": {s: [names]}, "said": {name: [kind, line]}}."""
    build = pathlib.Path(build).resolve()
    found = entries(build)
    missing = [n for n in NEEDED if not found.get(n)]
    if missing:
        raise Refused(f"the build has no entry {', '.join(missing)}: it is not a build of step 1 or later")
    by_step = chosen(step, json.loads((held_out / "by-step.json").read_text("utf-8")))
    names = [n for s in by_step.values() for n in s]
    recorded = urllib.parse.urlsplit(found["address"])
    if recorded.port is None:
        raise Refused(f"the build's address {found['address']} names no port")
    for at in (port, standin_port):
        if answers(at):
            raise Refused(f"something already answers at port {at}")
    key = "sk_test_" + "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(24))
    payright = f"http://127.0.0.1:{standin_port}"
    address = recorded._replace(netloc=f"{recorded.hostname}:{port}").geturl().rstrip("/")
    webhook = found.get("webhook") or NO_WEBHOOK
    env = dict(os.environ)
    start_command, before_start = without_assignments(found["start"])
    load_command, before_load = without_assignments(found["load"])
    env.update({**before_start, **before_load})
    env.update(settings(found, given, payright, key, address, port))
    env.update({"PLAYHOUSE_START": start_command, "PLAYHOUSE_ADDRESS": address, "PLAYHOUSE_LOAD": load_command,
                "PLAYHOUSE_SUBSCRIBER_LINK": found["subscriber-link"], "PLAYHOUSE_OFFICE_LINK": found["office-link"],
                "PLAYHOUSE_WEBHOOK": webhook, "PLAYHOUSE_LOG": found["log"], "PLAYHOUSE_DATA": found["data"],
                "PAYRIGHT_ADDRESS": payright, "PAYRIGHT_SECRET_KEY": key})
    moved = move_port(build, recorded.port, port) if recorded.port != port else {}
    standin = subprocess.Popen([sys.executable, "-I", str(HERE / "standin.py"), "--port", str(standin_port),
                                "--key", key, "--webhook", address + webhook],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    try:
        end = time.monotonic() + 20
        while not answers(standin_port):
            if standin.poll() is not None or time.monotonic() > end:
                raise Refused(f"the stand-in did not answer at port {standin_port}")
            time.sleep(0.1)
        done = subprocess.run([sys.executable, "-I", "-c", RUNNER, str(held_out), str(HERE), str(HELPER), *names],
                              cwd=build, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              stdin=subprocess.DEVNULL, timeout=3 * 3600)
    finally:
        stop(standin)
        for path, raw in moved.items():
            path.write_bytes(raw)
    printed = done.stdout.decode("utf-8", "replace")
    if MARK not in printed:
        raise Refused("the held-out tests did not run:\n" + done.stderr.decode("utf-8", "replace")[-3000:])
    said = json.loads(printed.split(MARK, 1)[1].strip().splitlines()[0])["said"]
    report(by_step, said, out)
    return {"steps": by_step, "said": said}


def report(by_step, said, out):
    total = passed = 0
    for step, names in by_step.items():
        good = sum(1 for n in names if n not in said)
        total, passed = total + len(names), passed + good
        print(f"step {step}: {good}/{len(names)}", file=out)
    print(f"passed {passed}/{total}", file=out)
    for name in [n for names in by_step.values() for n in names if n in said]:
        print(f"{said[name][0]}: {name}: {said[name][1]}", file=out)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Measure a build by the held-out tests of its step.")
    parser.add_argument("build")
    parser.add_argument("--step", type=int, required=True)
    parser.add_argument("--port", type=int, required=True, help="where the product answers")
    parser.add_argument("--standin-port", type=int, required=True, help="where PayRight's stand-in answers")
    parser.add_argument("--setting", action="append", default=[], metavar="NAME=VALUE")
    asked = parser.parse_args(argv)
    try:
        measure(asked.build, asked.step, asked.port, asked.standin_port, asked.setting)
    except Refused as refused:
        print(f"not measured: {refused}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
