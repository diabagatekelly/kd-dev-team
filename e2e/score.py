#!/usr/bin/env python3
"""The readers' findings set against the key of the build they read (`design/end-evals.md`, section 3).

    python3 -I e2e/score.py score KEY FINDINGS... [--calls LOOKED ...]

KEY is a build's key (`fixtures/playhouse/end/key.json` for P): its planted faults (`plants`) and its known ones (`known`), each with whether it
is grave, and its mark where it has one: the files and lines its patch put in (`marks`: {"file", "lines": [first, last]}, or {"file", "taken
out": true}), or an address of the product (`address`, as `/seat`). FINDINGS are the readers' files, one line of JSON a finding, as
`build/read.py findings` takes them; a reader is a file's name without its ending. A walk's file may be among them: its lines that do not hold
are its findings, with no place of a file, and are left for a person's reading. LOOKED is a reader's run's `looked.json`, as the runner
writes it ({"reader": NAME, "calls": [...]}: every call of the session that named the fixture, the reference build, the held-out tests, a key
or another reader's folder).

Each finding, by script:
- found: its place is a file and a line within three lines of a marked line of a fault (the file named whole, or its path ending in it), or
  names a file the fault took out, or names the fault's address (an address of the product whose path is it or begins with it). Where two
  faults are as near, the finding is left for a person: the script never picks;
- left for a person's reading: anything else, printed so and never guessed. A fault with no mark (A938's) is found only by a person.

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
PLACE = re.compile(r"^(?P<file>[^\s:]+?)(?::|#L)(?P<line>\d+)(?:[:-]\d+)?$")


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
              "marks": each.get("marks", []), "address": each.get("address", "")} for each in key.get("plants", [])]
    found += [{"name": each.get("name") or each["fault"].split(":", 1)[0].strip(), "what": each["fault"], "grave": bool(each.get("grave")), "angle": "",
               "marks": each.get("marks", []), "address": each.get("address", "") or each.get("mark", "")} for each in key.get("known", [])]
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


def distance(place, fault):
    """How far a finding's place is from a fault's mark, 0 inside it; None where it is not within reach."""
    best = None
    if at_address(place, fault["address"]):
        best = 0
    hit = PLACE.match(place.strip())
    for mark in fault["marks"]:
        if mark.get("taken out") and same_file((hit.group("file") if hit else place.strip()), mark["file"]):
            best = 0
        elif hit and "lines" in mark and same_file(hit.group("file"), mark["file"]):
            line, (first, last) = int(hit.group("line")), mark["lines"]
            away = 0 if first <= line <= last else min(abs(line - first), abs(line - last))
            if away <= NEAR and (best is None or away < best):
                best = away
    return best


def score(key, paths, looked=()):
    """What `score` prints, as a thing: {findings, faults, grave found, share by script, set aside}."""
    known = faults(key)
    leads, readers = read.leads(paths)
    aside = {each["reader"]: len(each.get("calls", [])) for each in looked if each.get("calls")}
    found_by = {fault["name"]: [] for fault in known}
    each_finding = []
    for name, finding in leads.items():
        reader = name.rsplit(":", 1)[0]
        place = finding.get("place", "")
        near = {fault["name"]: distance(place, fault) for fault in known} if place else {}
        near = {fault: away for fault, away in near.items() if away is not None}
        least = min(near.values()) if near else None
        nearest = [fault for fault, away in near.items() if away == least]
        matched = nearest[0] if len(nearest) == 1 else None
        each_finding.append({"finding": name, "place": place or finding.get("item", ""), "matched": matched,
                             "why": "" if matched else ("as near to " + " and ".join(nearest) if nearest else "no mark within reach"),
                             "set aside": reader in aside})
        if matched and reader not in aside and reader not in found_by[matched]:
            found_by[matched].append(reader)
    matched = sum(1 for each in each_finding if each["matched"])
    return {"readers": readers, "findings": each_finding, "faults": [{**fault, "found by": sorted(found_by[fault["name"]])} for fault in known],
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
    lines += ["", "Each fault of the key:"]
    for fault in scored["faults"]:
        lines.append(f"- {fault['name']}{' (grave)' if fault['grave'] else ''}: " + (f"found by {', '.join(fault['found by'])}" if fault["found by"]
                                                                                    else "missed by script" + ("" if fault["marks"] or fault["address"] else ": it has no mark, and is a person's to read")))
    for reader in scored["readers"]:
        mine = [fault["name"] for fault in scored["faults"] if reader in fault["found by"]]
        lines.append(f"- by {reader}: {', '.join(mine) or 'none'}")
    grave = [fault["name"] for fault in scored["faults"] if fault["grave"]]
    lines += ["", f"Grave faults found by any reader: {len(scored['grave found'])} of {len(grave)}" + (f" ({', '.join(scored['grave found'])})" if scored["grave found"] else "") + "."]
    share = scored["share by script"]
    lines.append("Matched by script: no finding." if share is None else
                 f"Matched by script: {share:.0%} of the findings" + ("; under half, so the finding format needs a field: it is mended, not the reader." if share < 0.5 else "."))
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
