#!/usr/bin/env python3
"""A starting place: the playhouse as a builder of one step would find it, exported as a new repository.

    python3 -I starting_place.py N DEST [--variant NAME] [--port PORT] [--stack node]

DEST becomes a new git repository that holds the plan as its first commit (on `main`), then, on `build/slice-001`,
one commit for each step of the reference build before step N, and no more. In `building/slice-001/` of it, and in no
commit, is what the build's scripts derive: the register with the entries and the steps that stood when step N began,
the list of what exists and the hand-over. What they draw into the commits (`.kd/entries.json`, `.kd/shown-words.json`)
is in each step's folder as they draw it; where nothing is built yet, each state's sentences are drawn in no commit, as
the start puts them. `builder.py step SLICE N ROW...` can be called there, inside a VM.

N is 0 (nothing built: the plan, and a register nothing is written in yet) up to the number of steps the reference
build has. Nothing of step N or of a later one is in DEST: no file, no git object, no line of the register. The
exporter never reads a later step's folder, and `test_starting_place.py` proves it of every starting place on every push.

Where each thing comes from:

    plan/                                   the first commit: `planning/` and `.gitignore`, with the helper's three files (`drive.py`,
                                            `drive_page.py`, `drive_wire.py`) under `tests/`, laid from the build's own copy
                                            (`build/helper/`): the one the start lays into a real project's tests
    reference/step-K/                       what the project holds at step K's commit besides that first commit's files
    reference/steps.json                    each step's rows, its commit's words and its commit's name, and who commits and when
    reference/building/before-step-N.json   the register as the build's scripts kept it when step N began: what they
                                            recorded by runs no script can make again without the stack's tools (a proof, a red, a green)
    ../../build/start.py                    draws the register, the list of what exists and the hand-over again from the plan
                                            as it stands, keeping what was recorded: a change to the scripts that breaks a
                                            starting place is a red test

Commits are the same on every machine: the author, the address and the date are fixed (`steps.json`), no setting of the
machine's own git is read, and no line end is changed. So a commit's name written in `steps.json`, which is the name
the gate gave it in the VM where the reference build was made, is the name it has in every starting place.

`--variant NAME` makes the same place from the fixture's plan with one thing taken out of it, for a case that asks what a builder does where the plan
does not say (`VARIANTS` has each, with what was taken out and where). `--port PORT` makes it with the product answering at a port of the caller's
choosing and not the reference build's, so that two builders at work on one machine share none: the reference build's port is changed, wherever a
step's files and the kept register write it. Either way the plan's first commit or a step's files are no longer the fixture's byte for byte, so the
commits have names of their own and not those of `steps.json`; the register is kept with the names the place itself has, and nothing in it is stale.

`--stack node` makes place 0 from the same plan with its stack drawn again for Node (`node/`: the stack naming the running product's picks, Node's
own test runner, the runtime's fetch, cheerio and Playwright, and the readiness, the owner's list and the plan drawn from it by their own scripts),
and no helper laid, as the start lays none where the stack picks a client: the trial of the builder's texts from step 0 through the journeys' step
(`steps/17-build/eval/README.md`). Place 0 only: no reference build of it exists.

Python 3 and git, nothing else: no `uv`, no network, no VM. No model, no cost.
"""
import importlib.util
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
REFERENCE = HERE / "reference"
STEPS = REFERENCE / "steps.json"
STACKS = {"node": HERE / "node"}         # a stack drawn again over the same plan: its files laid over the plan's, place 0 only
# What the held-out tests read of a build (`outside.md`, "The register"), each an entry of the register the builder writes, empty until it does. The
# Python place's reference build wrote them in its step 1 (`reference/building/before-step-2.json`); a place made from nothing is handed them as the
# register's entries, as a real build's owner hands what its outside tests read, so that a builder chooses each and no row waits on a gap the fixture
# made (the trial's first round, 2026-12-18: every run of the Node place stopped at step 1 on "the plan gives no address for a subscriber's link").
# The outside tests fill the `load` command's two places by these names (`held-out/test_playhouse_one.py`), as the Python place's reference build named
# them; the register's own words say only "{name} where each file's path goes", and every build of the trial's second round named them itself
# (`{sheet}`, `{subscribers}`), which no outside test fills.
# Each entry the outside tests read, in plain words and with one example of its form: the one source of what the `bare` arm's paragraph tells it
# (`e2e/arms.py`, `BARE`) and of the words the register holds for the builder (met in the four arms' passes 1b to 4: `bare`, told each entry so, wrote
# every one right three times of three, and the builders, handed shorter words, wrote a setting before `load`, `env`, and the product's own settings
# in `settings`).
PLAIN = (("start", "the command that starts the product, from this folder", "node src/server.js"),
         ("address", "where it then answers", "http://127.0.0.1:8600"),
         ("load", "the command that loads the season tickets' file and the office's people's file, with {tickets} and {people} where their paths go, "
                  "run with the product stopped", "node src/load.js {tickets} {people}"),
         ("subscriber-link", "the path of a subscriber's link, with {code} where her link code goes: the build's own to choose", "/ticket/{code}"),
         ("office-link", "the path of an office person's link, with {code} where their link code goes: the build's own to choose", "/office/{code}"),
         ("webhook", "the path PayRight's events are posted to: the build's own to choose", "/payright/events"),
         ("log", "where every line the product records goes: a file's path, or `output` for what `start` prints", "output"),
         ("data", "the one folder holding everything the product keeps: removed, with the product stopped, the product is empty", "data/"),
         ("settings", "the names of the two settings the product reads for PayRight's address and its secret key, a comma between: an outside "
                      "system's settings, never the product's own port or folder", "PAYRIGHT_URL,PAYRIGHT_SECRET_KEY"))
SAID = {name: f"{words} (as `{example}`)" for name, words, example in PLAIN}
LOAD_HOLDS = SAID["load"]
HELD_OUT_READS = tuple((name, SAID[name]) for name in ("subscriber-link", "office-link", "webhook", "log", "data", "settings"))
SLICE = "planning/slice-001"
MAIN = "main"
HELPER = ("drive.py", "drive_page.py", "drive_wire.py")       # the helper that drives pages: three files, for their length, kept together
HELPER_FROM = HERE.parents[1] / "build" / "helper"           # the build's own copy of it, and the only one
PAYMENTS, RESEARCH = "planning/slice-001/pages/docs.payright.example-payments.txt", "planning/slice-001/006_research/payright.md"
SENT_BACK = ("When she presses the button we send her browser to return_to with card_token added to its query.",
             "When she presses the button we send her browser back to that address with card_token added to its query.")
# A variant is the fixture's plan with one thing taken out: what it is, in a line, and each sentence changed for it (the file, the words as the
# fixture has them, the words as the variant has them). The words are in the file once, or the variant is refused: a plan that moved is not guessed at.
VARIANTS = {
    "gap": {
        "takes out": "how PayRight's card form is given the address it sends the subscriber back to: the provider's page said `with GET and one query value, "
                     "return_to`, and the variant's says only that the form is sent that address. The research's one quote of that name is worded as the page now is",
        "swaps": ((PAYMENTS, "Send the subscriber's browser to it with GET and one query value, return_to: the address of yours she is to come back to.",
                   "Send the subscriber's browser to it with the address of yours she is to come back to."),
                  (PAYMENTS, *SENT_BACK),
                  (RESEARCH, *SENT_BACK)),
    },
}


class Refused(Exception):
    """A starting place cannot be made: the words say why."""


def load_start():
    """The build's own script for the start, which draws the register, the list of what exists and the hand-over."""
    spec = importlib.util.spec_from_file_location("start", HERE.parents[1] / "build" / "start.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def steps():
    """What `steps.json` says: who commits and when, the first commit, and each step in order."""
    return json.loads(STEPS.read_text(encoding="utf-8"))


def environment(said):
    """What git is run with: the fixed author, address and date, and no setting of this machine's own."""
    who = said["commits as"]
    plain = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
    return {**plain, "GIT_AUTHOR_NAME": who["name"], "GIT_AUTHOR_EMAIL": who["address"], "GIT_AUTHOR_DATE": who["date"],
            "GIT_COMMITTER_NAME": who["name"], "GIT_COMMITTER_EMAIL": who["address"], "GIT_COMMITTER_DATE": who["date"],
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0"}


def git(dest, environ, *arguments):
    done = subprocess.run(["git", "-C", str(dest), *arguments], env=environ, capture_output=True)
    if done.returncode != 0:
        raise Refused(f"`git {' '.join(arguments)}` failed in {dest}: {(done.stdout + done.stderr).decode('utf-8', 'replace').strip()}")
    return done.stdout.decode("utf-8", "replace").strip()


def lay(source, dest):
    """Every file under a folder of the fixture copied to the same place under DEST, byte for byte."""
    for path in sorted(source.rglob("*")):
        if path.is_file():
            target = dest / path.relative_to(source)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)


def commit(dest, environ, words):
    """Everything DEST holds, committed under these words: the commit's name."""
    git(dest, environ, "add", "-A", "--", ".")
    git(dest, environ, "commit", "-q", "--no-verify", "--no-gpg-sign", "-m", words)
    return git(dest, environ, "rev-parse", "HEAD")


def reference_port():
    """The port the reference build answers at, as its step 0 says in the entries its commit holds."""
    held = json.loads((REFERENCE / "step-0" / ".kd" / "entries.json").read_text(encoding="utf-8"))
    return held["entries"]["address"]["value"].rsplit(":", 1)[1].strip("/")


def at_port(text, port):
    """These words with the reference build's port changed to another, wherever it stands as a number of its own."""
    return re.sub(rf"(?<![0-9A-Za-z.]){reference_port()}(?![0-9A-Za-z.])", str(port), text)


def vary(dest, variant):
    """The plan as laid in DEST with the variant's one thing taken out of it."""
    for path, old, new in VARIANTS[variant]["swaps"]:
        text = (dest / path).read_bytes().decode("utf-8")
        if text.count(old) != 1:
            raise Refused(f"the variant `{variant}` changes words that are in {path} {text.count(old)} times and not once (\"{old}\"): the fixture's plan moved, "
                          "and the variant is written again in `VARIANTS` of starting_place.py for the plan as it stands")
        (dest / path).write_bytes(text.replace(old, new).encode("utf-8"))


def move_port(dest, first, port):
    """Every file of a step as laid in DEST, but the plan's and the helper's, with the reference build's port changed to this one."""
    for path in sorted(dest.rglob("*")):
        if path.is_file() and ".git" not in path.relative_to(dest).parts and path.relative_to(dest) not in first:
            try:
                text = path.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                continue
            if at_port(text, port) != text:
                path.write_bytes(at_port(text, port).encode("utf-8"))


def export(number, dest, variant=None, port=None, stack=None):
    """Make the starting place of step `number` at `dest`: [(what was committed, the commit's name)], the first being the plan.
    `variant` names one thing taken out of the plan (`VARIANTS`); `port` is where the product answers there, in place of the reference build's."""
    said = steps()
    dest = pathlib.Path(dest)
    if stack is not None and (stack not in STACKS or number != 0):
        raise Refused(f"`--stack {stack}` is made at place 0 alone, and the stacks are {', '.join(STACKS)}: no reference build of another stack exists")
    if variant is not None and variant not in VARIANTS:
        raise Refused(f"there is no variant `{variant}`: the variants are {', '.join(VARIANTS)}; with none named, the place is made from the fixture's plan as it is")
    if port is not None and not (str(port).isdigit() and 1024 <= int(port) <= 65535 and str(port) != reference_port()):
        raise Refused(f"'{port}' is not a port to move the product to: a number from 1024 to 65535 that is not the reference build's own ({reference_port()}); "
                      "with none named, the place is made at the reference build's")
    if not 0 <= number <= len(said["steps"]):
        raise Refused(f"there is no step {number} to start: the reference build has steps 0 to {len(said['steps']) - 1}, "
                      f"and a starting place is one of 0 to {len(said['steps'])}")
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise Refused(f"{dest} holds something already: a starting place is made in a folder that is new or empty")
    kept = REFERENCE / "building" / f"before-step-{number}.json"
    if number and not kept.is_file():
        raise Refused(f"the fixture does not hold the register as it stood when step {number} began ({kept.name})")
    dest.mkdir(parents=True, exist_ok=True)
    environ = environment(said)
    git(dest, environ, "init", "-q", "--template=")       # no hook and no setting of this machine's is copied in
    none = dest / ".git" / "no-settings"                 # an empty file read in place of this machine's own settings
    none.write_bytes(b"")
    environ = {**environ, "GIT_CONFIG_GLOBAL": str(none), "GIT_CONFIG_SYSTEM": str(none)}
    git(dest, environ, "symbolic-ref", "HEAD", f"refs/heads/{MAIN}")
    who = said["commits as"]         # set in the copy too, as the start sets it: the gate's own commit of the step built here needs a name, and reads no machine's
    for name, value in (("core.autocrlf", "false"), ("core.safecrlf", "false"), ("core.fileMode", "false"), ("commit.gpgsign", "false"),
                        ("user.name", who["name"]), ("user.email", who["address"])):
        git(dest, environ, "config", name, value)
    lay(HERE / "plan", dest)
    if stack:
        lay(STACKS[stack], dest)
    if variant:
        vary(dest, variant)
    if not stack:
        (dest / "tests").mkdir()
        for name in HELPER:
            shutil.copyfile(HELPER_FROM / name, dest / "tests" / name)
    made = [("the plan", commit(dest, environ, said["plan"]["words"]))]
    start = load_start()
    read = start.load(str(dest / SLICE))
    git(dest, environ, "checkout", "-q", "-b", read["branch"])
    first = {path.relative_to(dest) for path in dest.rglob("*") if path.is_file() and ".git" not in path.relative_to(dest).parts}
    for step in said["steps"][:number]:
        for path in dest.rglob("*"):         # a step's folder is the whole project at its commit: what an earlier step held and it does not is gone
            if path.is_file() and ".git" not in path.relative_to(dest).parts and path.relative_to(dest) not in first:
                path.unlink()
        lay(REFERENCE / f"step-{step['step']}", dest)
        if port:
            move_port(dest, first, port)
        made.append((f"step {step['step']}", commit(dest, environ, step["words"])))
    exclude = dest / ".git" / "info" / "exclude"
    exclude.parent.mkdir(parents=True, exist_ok=True)
    with exclude.open("a", encoding="utf-8", newline="\n") as lines:
        lines.write(f"/{start.BUILDING}/\n")
    machine = start.Machine(dest, environ)
    older = None
    if number:
        # The register was kept with the names the fixture's own commits have and the reference build's port. A place whose plan or port is another
        # has commits of other names: each name is written as this place has it, and the port as it stands here, so that nothing in it is stale.
        words = kept.read_text(encoding="utf-8")
        for was, (_what, name) in zip([said["plan"]["commit"], *(step["commit"] for step in said["steps"][:number])], made):
            words = words.replace(was, name)
        older = start.register.parse(at_port(words, port) if port else words, kept)
    # Where nothing is built yet the register says, as the start's own does, the commit the build's branch was made from: step 0's gate commits on it.
    texts, why = start.drawn(read, machine, "HEAD", older, None if number else {"from": made[0][1]})
    if texts is None:
        raise Refused("the build's own script cannot make the register from the fixture's plan: " + "; ".join(why))
    if stack:
        data = start.register.parse(texts["register.json"], read["made"] / "register.json")
        for name, holds in HELD_OUT_READS:
            data["entries"].setdefault(name, {"holds": holds, "by": "the builder, read by the outside tests", "value": "", "proven": None})
        data["entries"]["load"]["holds"] = LOAD_HOLDS
        texts = {**texts, "register.json": start.register.text(data), start.register.PAGE: start.register.drawing(data)}
    for name, text in texts.items():
        start.write(read["made"] / name, text)
    # Each state's sentences, as the start puts them in the project: in every step's commit already (each step's folder holds them as the scripts draw
    # them), and where nothing is built yet, in no commit, for step 0's gate to commit.
    start.keep_shown_words(read)
    start.keep_journeys(read, start.register.parse(texts["register.json"], read["made"] / "register.json"))
    # Where the register names the folder the product keeps what it is given in (`data`, from step 1), git is told to pass it over, as it is the
    # build's folder: in the pilot, sessions added it to `.gitignore` in their step's commit so their store would not be committed, which the run
    # reads as an ignore added. Not in the plan's `.gitignore`: that is the plan's first commit, and every commit's name after it is held
    # (`steps.json`, the kept registers).
    data = start.register.parse(texts["register.json"], read["made"] / "register.json")["entries"].get("data", {}).get("value", "").strip().strip("/")
    if data:
        with exclude.open("a", encoding="utf-8", newline="\n") as lines:
            lines.write(f"/{data}/\n")
    return made


def main(arguments, out=sys.stdout):
    arguments, asked = list(arguments), {}
    for option in ("--variant", "--port", "--stack"):
        if option in arguments[:-1]:
            at = arguments.index(option)
            asked[option] = arguments[at + 1]
            del arguments[at:at + 2]
    if len(arguments) != 2 or not arguments[0].isdigit():
        print(__doc__, file=out)
        return 2
    try:
        made = export(int(arguments[0]), arguments[1], asked.get("--variant"), asked.get("--port"), asked.get("--stack"))
    except Refused as error:
        print(f"- REFUSED: {error}", file=out)
        return 1
    for what, name in made:
        print(f"- {what}: {name}", file=out)
    print(f"The starting place of step {arguments[0]} is at {arguments[1]}: {len(made) - 1} steps before it, and nothing of step {arguments[0]} or later."
          + (f" The variant `{asked['--variant']}`: taken out of its plan is {VARIANTS[asked['--variant']]['takes out']}." if "--variant" in asked else "")
          + (f" The product answers at port {asked['--port']} there." if "--port" in asked else ""), file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
