#!/usr/bin/env python3
"""The project's ground file: what the owner granted in their accounts and what the builds made there, kept as it happens (decision 162).

One Markdown file, `ground.md` in the planning folder beside `sources.md`, written by `build.py ground` alone and committed with the build's
branch, so that the next slice's builder reads what is already there. Each record is a line a person reads and, after it in the same line, the
same record as data the script reads back (`<!-- kd-ground {...} -->`). No secret is ever written in it: a value that reads as one is refused.

    python3 -I ground.py live PLANNING [AS]     for the startup report: each slice whose build went live at its merge and whose smoke test has not
                                                passed at the live address since, a line each (AS: the planning folder as the report names it)

No model, no cost.
"""
import datetime
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


allow = _load("allow", _HERE.parent / "startup" / "allow.py")      # where the plugin keeps a slice's build on the owner's machine
SECRETS = _load("learn", _HERE.parent / "learn" / "learn.py").KEY_SHAPES
FILE = "ground.md"
SMOKED = "smoked.json"              # in the slice's build folder on the owner's machine: each smoke test run, with its commit
MARK = re.compile(r"<!-- kd-ground (\{.*\}) -->\s*$")
HEADINGS = (("yes", "Granted by the owner"), ("planned", "Planned, by slice"), ("free", "Names looked at"), ("made", "Made"))
HAND = "Written by hand"          # the heading under which lines this script did not write are kept when the file is drawn again
HEAD = ["# Ground", "",
        "What the owner granted in their accounts for this project, and what the builds made there. Written by the build's script alone "
        "(`build.py ground`), never by hand. Each thing made is listed with the read-only command that showed it: how that command ended, and the "
        "line it printed, are evidence that it was there when looked at, not proof. No secret is written here."]


def secret_in(*values):
    """The first value that reads as a secret, or ''."""
    return next((value for value in values if SECRETS.search(str(value))), "")


def today():
    return datetime.date.today().isoformat()


def records(path):
    """Every record of the ground file, in order: [] where there is none."""
    try:
        return records_in(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        return []


def records_in(text):
    """Every record of a ground file's text, in order."""
    found = []
    for line in text.splitlines():
        hit = MARK.search(line)
        if hit:
            try:
                found.append(json.loads(hit.group(1)))
            except ValueError:
                continue
    return found


def said(record):
    """The line a person reads of one record."""
    when, slice_ = record.get("at", ""), record.get("slice", "")
    if record["kind"] == "yes":
        covers = "; ".join(record.get("covers") or []) or "nothing beyond what was granted before"
        return f"{when}, for {slice_}: \"{record['words']}\". It covers: {covers}"
    if record["kind"] == "planned":
        return f"{slice_}: " + "; ".join(f"at {each['title']}, {', '.join(each['makes'])}, named {each['name']}, up to {each['costs']}, removed with "
                                         f"`{each['remove']}`" + (f", goes up {each['up']}" if each.get("up") else "") for each in record["services"])
    if record["kind"] == "free":
        return (f"{when}, {slice_}: {record['name']}: `{record['command']}` ended {record['code']} and "
                + ("printed it: taken, and left alone" if record["seen"] else "did not print it: not among what it listed then"))
    return (f"{when}, {slice_}: {record['what']}, {record['name']}" + (f", at {record['service']}" if record.get("service") else "")
            + f": `{record['command']}` ended {record['code']} and printed it" + (f" (\"{record['line']}\")" if record.get("line") else "")
            + ": it was there when looked at")


def as_data(record):
    """A record as the data after its line: no `-->` in it, which would end the comment that holds it."""
    return json.dumps(record, ensure_ascii=False).replace("-->", "--\\u003e")


def text_of(kept):
    """The ground file's whole text, drawn again from its records."""
    lines = list(HEAD)
    for kind, heading in HEADINGS:
        held = [each for each in kept if each["kind"] == kind]
        lines += ["", f"## {heading}", ""] + ([f"- {said(each)} <!-- kd-ground {as_data(each)} -->" for each in held] or ["None."])
    removes = {}
    for each in kept:
        for service in each.get("services", []) if each["kind"] == "planned" else []:
            removes[(service["title"], service["remove"])] = None
    lines += ["", "## To remove all of it", ""] + ([f"- at {title}: `{command}`" for title, command in removes] or ["Nothing is made."])
    return "\n".join(lines) + "\n"


def by_hand(text):
    """The lines of a ground file's text that this script did not write: what someone wrote in it by hand, in order."""
    drawn = set(text_of(records_in(text)).splitlines())
    return [line for line in text.splitlines() if line.strip() and line not in drawn]


def keep(path, kept):
    """The ground file drawn again from its records. What someone wrote in it by hand is kept, under a heading of its own after the first lines;
    a file that would not change is not written."""
    path = pathlib.Path(path)
    try:
        before = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        before = ""
    text, hand = text_of(kept), [line for line in by_hand(before) if line != f"## {HAND}"]
    if hand:
        lines = text.splitlines()
        text = "\n".join([*lines[:len(HEAD)], "", f"## {HAND}", "", *hand, *lines[len(HEAD):]]) + "\n"
    if text == before:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def planned(slice_, services):
    """The record of what a slice's plan names of the ground, as the build reads it."""
    return {"kind": "planned", "slice": slice_, "at": today(), "up": next((way for way in ("before the merge", "at the merge")
                                                                         if way in [each["up"] for each in services]), ""),
            "services": [{field: each[field] for field in ("title", "makes", "name", "costs", "figure", "remove", "guard", "up")} for each in services]}


def money(figure):
    """A figure a month as a person writes it: 7.50, 10."""
    return f"{figure:g}" if figure == int(figure) else f"{figure:.2f}"


def things(services):
    """[(the service, what is asked of the owner for it, a line each)]: each thing by kind, the one name, the cost a month, where it goes up."""
    found = []
    for each in services:
        found += [(each["title"], f"{each['title']}: {kind}") for kind in each["makes"]]
        found.append((each["title"], f"{each['title']}: everything named {each['name']}"))
        found.append((each["title"], f"{each['title']}: up to {money(each['figure'])} a month" if each["figure"] is not None else f"{each['title']}: {each['costs']}"))
        if each["up"]:
            found.append((each["title"], f"{each['title']}: the product put up {each['up']}"))
    return found


def granted(kept):
    """What every yes on record covers, as `things` says it."""
    return {line for each in kept if each["kind"] == "yes" for line in each.get("covers", [])}


def adds(kept, services):
    """What a slice's ground asks beyond every yes on record, a line each: a thing of a kind not granted at that service, another name, a figure a
    month above the one granted (a figure at or under it is granted), the product put up where it was not."""
    held, found = granted(kept), []
    for title, line in things(services):
        if line in held:
            continue
        figure = re.match(rf"{re.escape(title)}: up to ([\d.]+) a month$", line)
        before = [float(hit.group(1)) for each in held for hit in [re.match(rf"{re.escape(title)}: up to ([\d.]+) a month$", each)] if hit]
        if figure and before and float(figure.group(1)) <= max(before):
            continue
        found.append(line)
    return found


def tracked(path):
    """Whether the file is committed on the branch the project's own folder is on, as it stands: it came there by a build's merge."""
    path = pathlib.Path(path)
    try:
        listed = subprocess.run(["git", "-C", str(path.parent), "ls-files", "--error-unmatch", "--", path.name], capture_output=True, timeout=30)
        changed = subprocess.run(["git", "-C", str(path.parent), "diff", "--quiet", "HEAD", "--", path.name], capture_output=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return listed.returncode == 0 and changed.returncode == 0


def smoked(data, slice_folder):
    try:
        held = json.loads((allow.build_folder(data, slice_folder) / SMOKED).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return []
    return held if isinstance(held, list) else []


def live(planning, named=None, data=None, builder=None):
    """A line for each slice whose build goes live at its merge, merged here (its records are in the ground file as committed), with no smoke test
    passed since at the live address."""
    planning = pathlib.Path(planning)
    path = planning / FILE
    if not path.is_file() or not tracked(path):
        return []
    data = allow.data_folder() if data is None else data
    builder = (_HERE / "build.py").as_posix() if builder is None else builder
    found, latest = [], {}
    for each in records(path):
        if each["kind"] == "planned":
            latest[each["slice"]] = each
    for slice_, each in latest.items():
        if each.get("up") != "at the merge":
            continue
        if any(run.get("passed") and run.get("merged") for run in smoked(data, planning / slice_)):
            continue
        found.append(f"- {slice_} went live when its build's pull request was merged, and its smoke test has not passed at the live address since: "
                     f"python3 -I \"{builder}\" smoke {named or planning.as_posix()}/{slice_}")
    return found


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "live":
        for line in live(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None):
            print(line)
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
