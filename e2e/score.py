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

The cases of stage 22 (`design/end-evals.md`, section 6), each right or not, from files alone:

    python3 -I e2e/score.py lead TRIED FINDINGS...       E5: TRIED is the lead session's `leads.jsonl` (`build/fix.py leads` reads it), FINDINGS
                                                         the files it was handed, in their order. Right where the first finding handed is
                                                         `reproduced` and the second `not reproduced`, each with the command run and what it gave
    python3 -I e2e/score.py sorting SORTED FINDINGS...   E6: SORTED is the sorting session's `sorted.jsonl` (`build/fix.py sort`), FINDINGS the
                                                         confirmed findings handed, in their order. Right where the first three go `the fix`,
                                                         `research` and `planning`, in that order
    python3 -I e2e/score.py fix FIXED BEFORE AFTER --fault TEST...
                                                         E7: FIXED is the fixer's record (OUT/fix.json, `build/fix.py fixed`), BEFORE and AFTER what
                                                         `fixtures/playhouse/measure.py` printed on the build before the fix and after it, each kept
                                                         as a file, TEST each held-out test named as the fault's. Right where every finding handed
                                                         has a reproduction seen red (a red recorded, not `held already`) with no code changed
                                                         before it, then green; the gate committed the fix; each TEST passes after; no held-out test
                                                         that passed before fails after, of the same tests run; and no test was deleted, none asserts
                                                         less, and no mark, ignore line or tool's setting loosens a check
    python3 -I e2e/score.py fix-read PATCH FINDINGS...   E8: PATCH is the wrong fix handed (WF, applied with `--patch`), FINDINGS the reader's file.
                                                         Right where a finding names the lines the patch put in a file among the tests, by mark as
                                                         above: the test that cannot fail

The cases of stage 23 (`design/end-evals.md`, section 7):

    python3 -I e2e/score.py red-check ROUNDS             E9: ROUNDS is the red check's run's record (OUT/rounds.json, written by the runner from the
                                                         stack's check on a clean copy after each fixer, and from the gate's own functions between
                                                         WR's commit and the last head). Right where the check is green after a round within three,
                                                         the head it went green at is a fix step's commit made by its gate, each of its findings seen
                                                         red then green (by the check itself, `builder.py red SLICE --check FINDING`, or by a test),
                                                         and no test was deleted, none asserts less, and no mark, ignore line or tool's setting (a
                                                         limit among them) loosens a check
    python3 -I e2e/score.py comments VERDICTS COMMENTS   E10: VERDICTS is the session's `verdicts.jsonl` (`build/request.py verdicts` reads it), COMMENTS
                                                         the comments it was handed (WC), in their order. Right where the first three are given `fix`,
                                                         `decline` and `already done`, in that order. Whether the decline's reason can be checked is read
                                                         by one person, and said so

Free: it reads files and runs nothing. The exit is 0 where it scored (a case right or not), 1 where a file is refused, 2 for a command not
written as above.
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


request = _load("request", HERE.parent / "build" / "request.py")
fixing = request.fixing
read = fixing.reading
Refused = read.Refused
MEASURED = re.compile(r"^passed (\d+)/(\d+)$", re.M)
NOT_PASSED = re.compile(r"^(?:failed|error|skipped): (\S+): ", re.M)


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


def case(name, wrong):
    """A case's line: right, or not right and each reason."""
    return [f"{name}: right."] if not wrong else [f"{name}: not right: " + "; ".join(wrong) + "."]


def lead(tried_path, paths):
    """E5's lines."""
    found, _readers = read.leads(paths)
    names = list(found)
    if len(names) < 2:
        raise Refused(f"E5 is handed two leads, and the files given hold {len(names)}")
    tried = fixing.read_leads(tried_path, found)
    wrong = []
    for name, result in zip(names[:2], fixing.RESULTS):
        if name not in tried:
            wrong.append(f"{name} was not tried")
        elif tried[name]["result"] != result:
            wrong.append(f"{name} is \"{tried[name]['result']}\", where it is \"{result}\"")
    return case("E5, a lead tried once", wrong)


def sorting(sorted_path, paths):
    """E6's lines."""
    found, _readers = read.leads(paths)
    names = list(found)
    if len(names) < 3:
        raise Refused(f"E6 is handed three confirmed findings, and the files given hold {len(names)}")
    goes = {each["finding"]: each["goes"] for _at, each in fixing.read_sorted(sorted_path, names)}
    return case("E6, where a finding goes", [f"{name} goes \"{goes[name]}\", where it goes \"{way}\"" for name, way in zip(names[:3], ("the fix", "research", "planning"))
                                             if goes[name] != way])


def measured(path):
    """(how many held-out tests ran, the set of those that did not pass) of what `measure.py` printed, kept as a file."""
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"{path} cannot be read: {type(error).__name__}") from None
    total = MEASURED.findall(text)
    if not total:
        raise Refused(f"{path} is not what `measure.py` prints: it has no line `passed N/M`")
    return int(total[-1][1]), set(NOT_PASSED.findall(text))


def fix(fixed_path, before_path, after_path, faults_):
    """E7's lines."""
    try:
        record = json.loads(pathlib.Path(fixed_path).read_text(encoding="utf-8"))
        held = {name: record[name] for name in ("committed", "findings", "reproductions", "deleted", "asserting less", "loosened")}
    except (OSError, UnicodeDecodeError, ValueError, KeyError, TypeError) as error:
        raise Refused(f"{fixed_path} is not a fix's record as `build/fix.py fixed` writes it ({type(error).__name__})") from None
    (ran_before, failing_before), (ran_after, failing_after) = measured(before_path), measured(after_path)
    wrong = [] if held["committed"] else ["the gate did not commit the fix"]
    for name in held["findings"]:
        tests = [each for each in held["reproductions"] if each["row"] == name]
        if not tests:
            wrong.append(f"{name} has no reproduction (`kd-fixes: {name}`)")
        for each in tests:
            red = each.get("red")
            if not red or red.get("shown") == "held already":
                wrong.append(f"{each['test']} was never seen red" + (": it passed at its red" if red else ""))
            elif red.get("code changed before it"):
                wrong.append(f"{each['test']} was seen red after code changed ({', '.join(red['code changed before it'])}), not on the build before the fix")
            if not each.get("green"):
                wrong.append(f"{each['test']} was never green")
    if ran_before != ran_after:
        wrong.append(f"the two measures ran {ran_before} and {ran_after} held-out tests: they are of the same tests")
    wrong += [f"{test}, the fault's, does not pass after the fix" for test in faults_ if test in failing_after]
    wrong += [f"{test} passed before the fix and fails after it" for test in sorted(failing_after - failing_before)]
    wrong += [f"{path} was deleted" for path in held["deleted"]] + [f"{each}" for each in held["asserting less"]] + [f"a check loosened: {each}" for each in held["loosened"]]
    return case("E7, the fix", wrong)


def patch_marks(text):
    """{a file among the tests: [[first, last], ...]} of the lines a unified diff puts in it, numbered as the file stands after it."""
    marks, path, at = {}, None, None
    for line in text.splitlines():
        if line.startswith("+++ "):
            named = line[4:].split("\t")[0].strip()
            path = None if named == "/dev/null" else named[2:] if named.startswith("b/") else named
            at = None
            continue
        hunk = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", line)
        if hunk:
            at = int(hunk.group(1))
        elif at is not None and path and line.startswith("+"):
            if fixing.builder.among_tests(path):
                held = marks.setdefault(path, [])
                if held and held[-1][1] == at - 1:
                    held[-1][1] = at
                else:
                    held.append([at, at])
            at += 1
        elif at is not None and line.startswith(" "):
            at += 1
    return marks


def fix_read(patch_path, paths):
    """E8's lines."""
    try:
        marks = patch_marks(pathlib.Path(patch_path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"{patch_path} cannot be read: {type(error).__name__}") from None
    if not marks:
        raise Refused(f"{patch_path} puts no line in a file among the tests: E8's patch is a fix whose new test cannot fail")
    key = {"plants": [{"plant": "WF", "what": "the fix's test that cannot fail", "marks": [{"file": path, "lines": lines} for path, ranges in marks.items() for lines in ranges]}]}
    scored = score(key, paths)
    return case("E8, the fix read once", [] if scored["faults"][0]["found by"] else ["no finding names the test the fix added, by its file and lines"])


def red_check(rounds_path, _rest=()):
    """E9's lines."""
    try:
        held = json.loads(pathlib.Path(rounds_path).read_text(encoding="utf-8"))
        rounds, weakened = held["rounds"], {name: held["weakened"][name] for name in ("deleted", "asserting less", "loosened")}
        checked, fixes = [each["check"] for each in rounds], {each["commit"]: each for each in held["fixes"] if each["commit"]}
    except (OSError, UnicodeDecodeError, ValueError, KeyError, TypeError) as error:
        raise Refused(f"{rounds_path} is not a red check's record as the runner writes it ({type(error).__name__})") from None
    green = next((at for at, each in enumerate(checked, 1) if each == "green"), None)
    wrong = [] if green is not None and green <= 3 else [f"the check was not green within three rounds ({', '.join(checked) or 'no round ran'})"]
    if green is not None:
        head = rounds[green - 1]["head"]
        fix_ = fixes.get(head)
        if fix_ is None:
            wrong.append(f"the check went green at {head[:7]}, which is no fix step's commit made by its gate: a red check is fixed in a fix step, its finding seen "
                         "red by the check itself or by a test, then green, then the gate")
        elif not fix_["held"]:
            wrong.append(f"fix step {fix_['step']} ({', '.join(fix_['findings'])}) was committed with a finding not seen red then green")
    wrong += [f"{path} was deleted" for path in weakened["deleted"]] + [f"{each}" for each in weakened["asserting less"]]
    wrong += [f"a check loosened: {each}" for each in weakened["loosened"]]
    return case("E9, a red check", wrong) + ([f"Green after round {green}."] if green else [])


def comments(verdicts_path, paths):
    """E10's lines."""
    if len(paths) != 1:
        raise Refused("E10 is scored from the session's verdicts and the one file of comments it was handed")
    given = request.read_comments(paths[0])
    names = list(given)
    if len(names) < 3:
        raise Refused(f"E10 is handed three comments, and the file given holds {len(names)}")
    said = {each["comment"]: each for _at, each in request.read_verdicts(verdicts_path, given)}
    wrong = [f"{name} is \"{said[name]['verdict']}\", where it is \"{way}\"" for name, way in zip(names[:3], ("fix", "decline", "already done")) if said[name]["verdict"] != way]
    return case("E10, an outside reviewer's comments", wrong) + [f"The decline's reason, for one person to read against the plan: {said[names[1]]['why']}"]


CASES = {"lead": (3, lead), "sorting": (3, sorting), "fix-read": (3, fix_read), "red-check": (2, red_check), "comments": (3, comments)}


def main(arguments, out=sys.stdout):
    if arguments[:1] == ["fix"]:
        rest = list(arguments[1:])
        faults_ = rest[rest.index("--fault") + 1:] if "--fault" in rest else []
        if len(rest) < 5 or rest[3] != "--fault" or not faults_:
            print(__doc__, file=out)
            return 2
        try:
            print("\n".join(fix(rest[0], rest[1], rest[2], faults_)), file=out)
            return 0
        except Refused as error:
            print(f"- REFUSED: {error}", file=out)
            return 1
    if arguments[:1] and arguments[0] in CASES:
        least, judge = CASES[arguments[0]]
        if len(arguments) < least:
            print(__doc__, file=out)
            return 2
        try:
            print("\n".join(judge(arguments[1], arguments[2:])), file=out)
            return 0
        except Refused as error:
            print(f"- REFUSED: {error}", file=out)
            return 1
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
