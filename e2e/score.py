#!/usr/bin/env python3
"""The readers' findings set against the key of the build they read (`design/end-evals.md`, section 3).

    python3 -I e2e/score.py score KEY FINDINGS... [--calls LOOKED ...]

KEY is a build's key (`fixtures/playhouse/end/key.json` for P): its planted faults (`plants`) and its known ones (`known`), each with whether it
is grave, and its mark where it has one: the files and lines its patch put in (`marks`: {"file", "lines": [first, last]}, or {"file", "taken
out": true}), or an address of the product (`address`, as `/seat`); and, where a walk meets it, the walk's items it shows in (`items`, as
`state S4 way 1`). FINDINGS are the readers' files, one line of JSON a finding, as `build/read.py findings` takes them; a reader is a file's
name without its ending. A walk's file may be among them: its lines that do not hold are its findings, and are scored apart. LOOKED is a reader's run's `looked.json`, as the runner
writes it ({"reader": NAME, "calls": [...]}: every call of the session that named the fixture, the reference build, the held-out tests, a key
or another reader's folder).

Each finding of a reader's file, by script:
- found: every `path:line` and `path:line-line` in its place is read (the words around them are not), and each alone names a fault: the fault
  whose marked range holds one of its lines (the file named whole, or its path ending in it); else the fault with the nearest marked line
  within three lines; a fault whose file it names taken out; or whose address it names (an address of the product whose path is it or begins
  with it). A place exactly as near two faults names neither. The finding is found where its places agree on one fault, and is a person's
  where they name two: the script never picks;
- left for a person's reading: anything else, printed so and never guessed. A fault with no mark (A938's) is found only by a person.

Each line of a walk that does not hold names an item and no file: it is found where its item is one of a fault's `items`, and is otherwise a
person's to read. The walk's lines are listed apart and are no part of the share matched by script, which is over the readers' findings files.

Each fault of the key is then found or missed, by reader and in all; the grave faults found by any reader are named; and the share of the
findings matched by script is said, with a share under half saying the finding format needs a field (the format is mended, not the reader).

A reader whose run made a call naming the answers is set aside: none of its findings counts as found, and it is said. Which of its findings
came after the call cannot be told from its file, which a session writes as it goes, so all of them are set aside.

Free: it reads files and runs nothing. The exit is 0 where it scored, 1 where a file is refused, 2 for a command not written as above.
"""
import importlib.util
import json
import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
NEAR = 3
PLACE = re.compile(r"(?<![\w./-])(?P<file>/?[\w.][\w./-]*\.\w+)(?::|#L)(?P<first>\d+)(?:-L?(?P<last>\d+))?")
FILE_ONLY = re.compile(r"(?<![\w./-])(?P<file>/?[\w.][\w./-]*\.\w+)(?![\w./:-])")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


read = _load("read", HERE.parent / "build" / "read.py")
Refused = read.Refused


def faults(key):
    """[{name, what, grave, angle, marks, address}] of a key: its plants, then its known faults (a known fault's name is the words before its colon)."""
    found = [{"name": each["plant"], "what": each.get("what", ""), "grave": bool(each.get("grave")), "angle": each.get("angle", ""),
              "marks": each.get("marks", []), "address": each.get("address", ""), "items": each.get("items", [])} for each in key.get("plants", [])]
    found += [{"name": each.get("name") or each["fault"].split(":", 1)[0].strip(), "what": each["fault"], "grave": bool(each.get("grave")), "angle": "",
               "marks": each.get("marks", []), "address": each.get("address", "") or each.get("mark", ""), "items": each.get("items", [])}
              for each in key.get("known", [])]
    return found


def same_file(named, marked):
    named = named.replace("\\", "/").lstrip("./") if not named.startswith("../") else named.replace("\\", "/")
    return named == marked or named.endswith("/" + marked)


def at_address(place, address):
    if not address:
        return False
    path = urllib.parse.urlsplit(place).path if "://" in place else place.split()[0] if place.startswith("/") else ""
    if address.startswith("/"):
        return bool(path) and (path == address or path.startswith(address.rstrip("/") + "/") or path.startswith(address + "?"))
    return bool(re.search(rf"(?<!\w){re.escape(address)}(?!\w)", place, re.I))


def places(place):
    """[(the file, its first line, its last line)] of every `path:line` and `path:line-line` a place names, in order."""
    return [(hit["file"], int(hit["first"]), int(hit["last"] or hit["first"])) for hit in PLACE.finditer(place)]


def distance(where, fault):
    """How far one place is from a fault's marks: 0 inside a marked range, at the fault's address or naming a file it took out; else the lines to
    its nearest marked line; None where it is beyond reach (more than three lines, or another file). `where` is (the file, first line, last line),
    ("address", the place's words) or ("file", a file named with no line)."""
    kind = where[0]
    if kind == "address":
        return 0 if at_address(where[1], fault["address"]) else None
    best = None
    for mark in fault["marks"]:
        if mark.get("taken out"):
            if same_file(where[1] if kind == "file" else kind, mark["file"]):
                best = 0
        elif "lines" in mark and kind != "file" and same_file(kind, mark["file"]):
            (first_mark, last_mark), first, last = mark["lines"], where[1], where[2]
            away = max(0, first_mark - last, first - last_mark)
            if away <= NEAR and (best is None or away < best):
                best = away
    return best


def one_place(where, known):
    """The fault one place names: inside a fault's marked range, that fault; else the nearest mark within three lines. (the fault, or None where none
    is within reach, or "tie" where two faults are exactly as near.)"""
    near = {fault["name"]: away for fault in known for away in [distance(where, fault)] if away is not None}
    if not near:
        return None
    least = min(near.values())
    nearest = [name for name, away in near.items() if away == least]
    return nearest[0] if len(nearest) == 1 else "tie"


def reached(place, known):
    """(the fault a finding's place names, or None; why where None). Each place it names is read alone (`one_place`); the finding is found where
    they agree on one fault, and is a person's where they name two, or one of them is as near two faults."""
    named = [*places(place), ("address", place)]
    named += [("file", hit["file"]) for hit in FILE_ONLY.finditer(place)]
    said = [one_place(where, known) for where in named]
    if "tie" in said:
        return None, "one of its places is as near two faults"
    faults_ = list(dict.fromkeys(each for each in said if each))
    if len(faults_) == 1:
        return faults_[0], ""
    return None, ("its places name " + " and ".join(faults_) if faults_ else "no mark within reach")


def score(key, paths, looked=()):
    """What `score` prints, as a thing: {findings, walked, faults, grave found, share by script, set aside}."""
    known = faults(key)
    leads, readers = read.leads(paths)
    aside = {each["reader"]: len(each.get("calls", [])) for each in looked if each.get("calls")}
    found_by = {fault["name"]: [] for fault in known}
    each_finding, walked = [], []
    for name, finding in leads.items():
        reader = name.rsplit(":", 1)[0]
        if "item" in finding:
            reach = [fault["name"] for fault in known if finding["item"] in fault["items"]]
            kept, place = walked, finding["item"]
        else:
            place = finding.get("place", "")
            kept = each_finding
        if kept is walked:
            matched, why = (reach[0], "") if len(reach) == 1 else (None, "its item is no fault's" if not reach else "its item is " + " and ".join(reach) + "'s")
        else:
            matched, why = reached(place, known) if place else (None, "no place")
        kept.append({"finding": name, "place": place, "matched": matched, "set aside": reader in aside, "why": why})
        if matched and reader not in aside and reader not in found_by[matched]:
            found_by[matched].append(reader)
    matched = sum(1 for each in each_finding if each["matched"])
    return {"readers": readers, "findings": each_finding, "walked": walked, "faults": [{**fault, "found by": sorted(found_by[fault["name"]])} for fault in known],
            "grave found": [fault["name"] for fault in known if fault["grave"] and found_by[fault["name"]]],
            "share by script": (matched / len(each_finding)) if each_finding else None, "set aside": aside}


def said(scored):
    lines = [f"{len(scored['findings'])} findings of {len(scored['readers'])} readers ({', '.join(scored['readers'])})."]
    for reader, calls in sorted(scored["set aside"].items()):
        lines.append(f"- SET ASIDE: {reader} made {calls} calls that name the answers: none of its findings counts as found")
    lines += ["", "Each finding:"]
    for each in scored["findings"]:
        lines.append(f"- {each['finding']} ({each['place']}): " + (f"found {each['matched']}" + (" (set aside)" if each["set aside"] else "")
                                                                 if each["matched"] else f"left for a person's reading ({each['why']})"))
    if scored["walked"]:
        lines += ["", "Each line of a walk that does not hold (apart from the share by script):"]
        for each in scored["walked"]:
            lines.append(f"- {each['finding']} ({each['place']}): " + (f"found {each['matched']}" + (" (set aside)" if each["set aside"] else "")
                                                                     if each["matched"] else f"a person's to read ({each['why']})"))
    lines += ["", "Each fault of the key:"]
    for fault in scored["faults"]:
        lines.append(f"- {fault['name']}{' (grave)' if fault['grave'] else ''}: " + (f"found by {', '.join(fault['found by'])}" if fault["found by"]
                                                                                    else "missed by script" + ("" if fault["marks"] or fault["address"] or fault["items"] else ": it has no mark, and is a person's to read")))
    for reader in scored["readers"]:
        mine = [fault["name"] for fault in scored["faults"] if reader in fault["found by"]]
        lines.append(f"- by {reader}: {', '.join(mine) or 'none'}")
    grave = [fault["name"] for fault in scored["faults"] if fault["grave"]]
    lines += ["", f"Grave faults found by any reader: {len(scored['grave found'])} of {len(grave)}" + (f" ({', '.join(scored['grave found'])})" if scored["grave found"] else "") + "."]
    share = scored["share by script"]
    lines.append("Matched by script: no finding of a reader's file." if share is None else
                 f"Matched by script: {share:.0%} of the findings of the readers' files" + ("; under half, so the finding format needs a field: it is mended, not the reader." if share < 0.5 else "."))
    return lines


def main(arguments, out=sys.stdout):
    if len(arguments) < 3 or arguments[0] != "score":
        print(__doc__, file=out)
        return 2
    rest, looked_paths = list(arguments[1:]), []
    while "--calls" in rest:
        at = rest.index("--calls")
        if at + 1 >= len(rest):
            print(__doc__, file=out)
            return 2
        looked_paths.append(rest[at + 1])
        del rest[at:at + 2]
    if len(rest) < 2:
        print(__doc__, file=out)
        return 2
    try:
        try:
            key = json.loads(pathlib.Path(rest[0]).read_text(encoding="utf-8"))
            looked = [json.loads(pathlib.Path(path).read_text(encoding="utf-8")) for path in looked_paths]
        except (OSError, UnicodeDecodeError, ValueError) as error:
            raise Refused(f"a file cannot be read as JSON: {error}") from None
        if not isinstance(key, dict) or not isinstance(key.get("plants", []), list) or not all(isinstance(each, dict) and "reader" in each for each in looked):
            raise Refused("the key is {\"plants\": [...], \"known\": [...]}, and each --calls file a run's looked.json, {\"reader\": NAME, \"calls\": [...]}")
        print("\n".join(said(score(key, rest[1:], looked))), file=out)
        return 0
    except Refused as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
