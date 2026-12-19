#!/usr/bin/env python3
"""A finding and its fix (stage 22): a lead tried once, where each confirmed finding goes, a grave defect held against the plan's kept pages, the
fix's record, the small lane after a merge, and what is kept of a slice.

    python3 -I fix.py leads TRIED FINDINGS...      a file of leads tried, one line of JSON a lead: {"lead": "READER:LINE", "result": "reproduced" |
                                                   "not reproduced", "command": "the command run", "gave": "what it gave"}, no other key, the command
                                                   and what it gave never empty. FINDINGS are the readers' files (a walk's among them), each finding
                                                   named as the matching names it (`read.py match`). Refused where a line is not so, names no finding
                                                   of FINDINGS or one already listed, or where a finding to try is left unlisted: every finding of an
                                                   angle reader (its file's name holds tests, code, structure, security, reliability or accessibility
                                                   as a word between dashes) and every finding not run by its reader (`ran` false). A cold reader's
                                                   finding it ran and a walk's line that does not hold are confirmed by their own run, and may be
                                                   tried all the same. Printed: the counts, the findings confirmed (for the sorting), and each one not
                                                   reproduced with its command and what it gave (listed, and shown in the pull request)
    python3 -I fix.py sort SORTED FINDINGS... [--leads TRIED]
                                                   the sorting of the confirmed findings, one line of JSON a finding: {"finding": "READER:LINE",
                                                   "goes": WAY, "stage": "the planning stage whose it is" where WAY is `planning`, else ""}. WAY is
                                                   one of `the fix` (the plan decided it and the build missed it, or a fault under no rule of the
                                                   plan), `planning` (the plan is silent, or two parts of it disagree), `research` (the plan is wrong
                                                   about the outside world: never fixed on a guess), `the owner` (a risk to accept, a cost, shipping
                                                   with something known), `a line` (true, small and not grave: a line in the pull request). The
                                                   findings sorted are the confirmed: with --leads, as `leads` names them; without, every finding of
                                                   FINDINGS is taken as handed confirmed. Refused where a line is not so, names a finding not
                                                   confirmed or one already sorted, or a confirmed one is left unsorted. Printed: the count each way,
                                                   and each planning stage named
    python3 -I fix.py grave FILE [GIVEN]           the grave defects held against the plan's pages, one line of JSON a defect: {"defect": "the name of
                                                   its first finding, as listed", "harm": "reaches" | "stopped" | "not said", "page": "a path of
                                                   the plan's, from the project's folder, or empty", "quote": "words copied from that page, or
                                                   empty", "why": "one sentence"}, no other key. GIVEN (`grave-given.json` beside FILE where it is
                                                   left out, as the script that conducts writes it) holds the defects listed, the plan's pages
                                                   (each research document, and the kept pages' folder) and the project's folder. Refused where a
                                                   defect listed has no line or one that is not listed has one, a line is not so, `stopped` names
                                                   no page or no quote, a page and a quote are not given together, a page is none of the plan's,
                                                   or its words are not on it word for word (only a run of white space is taken as one space).
                                                   Whatever the verdict, the script that conducts puts each grave defect to the owner: the
                                                   verdict is advice shown beside it, never a reason to keep it from them
    python3 -I fix.py fixed SLICE N               the record of fix step N (`builder.py step SLICE N --fix`), read from the register and from git:
                                                   each finding's reproduction (its `kd-fixes` test), its red with the code files changed between the
                                                   step's base and that red (none: it was seen red on the build before the fix), and its green after;
                                                   a finding held by the stack's check itself (`builder.py red SLICE --check FINDING`): the check seen
                                                   red, the code changed before it, and green after;
                                                   each criterion's test the step corrected, with its red and green; the gate's commit; and, read by
                                                   the gate's own functions between the step's base and the project as it stands, the test files
                                                   deleted, the tests that assert less than at the base, and every mark, ignore line or tool's setting
                                                   that loosens a check; and what the audit of its lines left (`builder.py audit SLICE N`, run after
                                                   its gate by the script that conducts), or not recorded where it was not run. Written as
                                                   building/SLICE-NAME/fix-N.json, and said in a few lines
    python3 -I fix.py lane SLICE NAME FINDING...   the small lane, for a fault found after the merge: inside the VM, with the slice merged (every
                                                   step committed, and the last step's commit held by the default branch's history, or, after a
                                                   squash merge, every file the slice's commits changed, the build's records aside, at the default's
                                                   head as the last step's commit left it; which of the two is said) and nothing in no commit,
                                                   a branch `fix/NAME` made from the default branch and a fix step opened on it for the FINDINGs
                                                   (`builder.py step SLICE N --fix FINDING...`, N the next step's number); kept as
                                                   building/SLICE-NAME/lane.json. Then the failing test, the fix and the gate, by the builder's script
    python3 -I fix.py request SLICE                what the lane's small pull request would hold, once the lane's fix step is committed by its gate and
                                                   is the branch's one commit on the default branch: its title (the commit's message), the branch and
                                                   the default it goes into, each finding with its reproduction's red and green, the files changed,
                                                   the gate's commit. Written as building/SLICE-NAME/lane-request.md, and printed. Nothing is opened:
                                                   `request.py write SLICE` checks the lane and draws its text from these lines (stage 23)
    python3 -I fix.py kept SLICE                   what is kept of the slice, from the build's records: the sessions' cost and time, lines of test to
                                                   lines of code, what the audit left, the defects found and the estimate of those no reader found,
                                                   each reader's yield, the share of fixes that broke something, how often the owner was stopped.
                                                   A figure no record holds is said as not recorded, with why, and never as 0. Written as
                                                   building/SLICE-NAME/kept.json, and said in a few lines

SLICE is the slice's folder, for example planning/slice-001. A finding's name is its reader's file's name without its ending, a colon, and its line
from 1, as the matching names it.

Where the end of a slice keeps its readers' files, for `kept`: building/SLICE-NAME/read/, each reader's file as NAME.jsonl (a walk's among them),
the matching's `groups.json`, the leads tried as `leads.jsonl` (and tried again after the fixes as `leads-again.jsonl`), the sorting as `sorted.jsonl`;
the cold read of the delivered head (`cold-head.jsonl`, with its matching's `groups-head.json`) and the grave defects held against the plan's pages
(`grave.jsonl`), both made after the matching and no reader's of it. The sessions' cost and time are read from
`conducted.json` (the builders' and the fixers') and `end-conducted.json` (the end's other sessions), both kept by `conduct.py`. What is not there
is said as not recorded.

The exit is 0 where the file or the record read holds (whatever it says), 1 where it is refused, 2 for a command not written as above. `lane` runs
git and the builder's script inside the VM; every other command reads files and git, and runs nothing a build wrote. No model, no cost.
"""
import importlib.util
import json
import pathlib
import re
import sys

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


reading = _load("read", _HERE / "read.py")
builder, start, end = reading.builder, reading.start, reading.end
register = start.register

LEAD = {"lead": str, "result": str, "command": str, "gave": str}
RESULTS = ("reproduced", "not reproduced")
SORTED = {"finding": str, "goes": str, "stage": str, "breaks": str}     # `breaks`: the requirement of the plan a finding that goes to the fix breaks, or ""; a file sorted before it was asked has none
WAYS = ("the fix", "planning", "research", "the owner", "a line")
ANGLES = ("tests", "code", "structure", "security", "reliability", "accessibility")
GRAVE = {"defect": str, "harm": str, "page": str, "quote": str, "why": str}
HARMS = ("reaches", "stopped", "not said")
GRAVE_GIVEN = "grave-given.json"         # what a grave defects' file is held against, written beside it in the session's folder
RESEARCH_FOLDER = re.compile(r"(?:\d+_)?research")
HEAD_READ = "cold-head"                  # the cold read of the delivered head, kept as read/cold-head.jsonl
NOT_READERS = ("leads", "leads-again", "sorted", "owner", "grave", HEAD_READ)       # the files of read/ that are no reader's of the matching
LANE, REQUEST, KEPT, READ = "lane.json", "lane-request.md", "kept.json", "read"
END_CONDUCTED = "end-conducted.json"         # the end's sessions, as `conduct.py end` keeps them: each reader's, the matching's, the leads', the sorting's, the fix's reader's
NOT_RECORDED = "not recorded"
Refused = reading.Refused


# --- a lead tried once -------------------------------------------------------------------------------------------------------

def angle(reader):
    """The angle of a reader by its file's name (`p-security`, `security-2`), or '' for a cold reader, the walk or any other."""
    return next((each for each in ANGLES if each in reader.split("-")), "")


def to_try(name, finding):
    """Whether a finding must be tried before it is fixed: every angle reader's, and every one its reader did not run. A walk's line that does not hold
    and a cold reader's finding it ran are confirmed by their own run."""
    return bool(angle(name.rsplit(":", 1)[0])) or ("item" not in finding and not finding["ran"])


def read_leads(path, found):
    """{a lead: its line} of a file of leads tried, against the findings `found` ({name: finding}); Refused where a line is not as asked, or a finding
    to try is left unlisted."""
    seen = {}

    def wrong(held, at):
        if held["result"] not in RESULTS:
            return f"\"result\" is \"{held['result']}\", and it is \"reproduced\" or \"not reproduced\""
        if held["lead"] not in found:
            return f"\"{held['lead']}\" names no finding of the files given (READER is a file's name without its ending, LINE its line, from 1)"
        if held["lead"] in seen:
            return f"\"{held['lead']}\" was listed already, at line {seen[held['lead']]}: a lead is tried once"
        if not held["command"].strip() or not held["gave"].strip():
            return "\"command\" or \"gave\" is empty: a lead is tried by running something, and what it gave is said, reproduced or not"
        seen[held["lead"]] = at
        return ""

    tried = {held["lead"]: held for _at, held in reading.lines_of(path, LEAD, wrong)}
    left = [name for name, finding in found.items() if to_try(name, finding) and name not in tried]
    if left:
        raise Refused(f"{path} leaves {len(left)} findings to try unlisted (an angle reader's, or one its reader did not run): " + "; ".join(left[:20])
                      + ": each is tried once, and listed reproduced or not")
    return tried


def confirmed(found, tried):
    """The findings confirmed, in their order: a lead reproduced, or a finding confirmed by its own run and not tried since."""
    return [name for name, finding in found.items()
            if (tried[name]["result"] == "reproduced" if name in tried else not to_try(name, finding))]


def said_leads(found, tried):
    sure = confirmed(found, tried)
    lines = [f"{len(tried)} leads tried: {sum(1 for each in tried.values() if each['result'] == 'reproduced')} reproduced, "
             f"{sum(1 for each in tried.values() if each['result'] == 'not reproduced')} not reproduced.",
             f"Confirmed, for the sorting ({len(sure)}): {', '.join(sure) or 'none'}."]
    shown = [f"- {name} ({found[name].get('place') or found[name].get('item')}): `{each['command']}` gave: {each['gave'][:300]}"
             for name, each in tried.items() if each["result"] == "not reproduced"]
    return lines + (["Not reproduced, listed and shown:", *shown] if shown else [])


# --- where a confirmed finding goes ----------------------------------------------------------------------------------------------

def read_sorted(path, sure):
    """[(line, the sorting)] of a file of the sorting, against the confirmed findings `sure`."""
    seen = {}

    def wrong(held, at):
        if held["finding"] not in sure:
            return f"\"{held['finding']}\" is no confirmed finding of those given: only a confirmed finding is sorted (a lead not reproduced is listed, not sorted)"
        if held["finding"] in seen:
            return f"\"{held['finding']}\" was sorted already, at line {seen[held['finding']]}: a finding goes one way"
        if held["goes"] not in WAYS:
            return f"\"goes\" is \"{held['goes']}\", and it is one of " + ", ".join(f'"{each}"' for each in WAYS)
        stage = held["stage"].strip().lower()
        if held["goes"] == "planning" and stage not in builder.STAGES:
            return f"\"stage\" is \"{held['stage']}\": a finding that goes back to planning names the stage whose it is, one of: {', '.join(builder.STAGES)}"
        if held["goes"] != "planning" and stage:
            return "\"stage\" is named only where a finding goes back to planning: it is \"\" here"
        if held.get("breaks", "").strip() and held["goes"] != "the fix":
            return "\"breaks\" names a requirement only where a finding goes to the fix: it is \"\" here"
        seen[held["finding"]] = at
        return ""

    found = reading.lines_of(path, SORTED, wrong, optional=("breaks",))
    left = [name for name in sure if name not in seen]
    if left:
        raise Refused(f"{path} leaves {len(left)} confirmed findings unsorted: " + "; ".join(left[:20]) + ": each goes one of the five ways")
    return found


def said_sorted(found):
    counts = {way: sum(1 for _at, each in found if each["goes"] == way) for way in WAYS}
    stages = {}
    for _at, each in found:
        if each["goes"] == "planning":
            stages[each["stage"].strip().lower()] = stages.get(each["stage"].strip().lower(), 0) + 1
    return ([f"{len(found)} confirmed findings sorted: " + ", ".join(f"{way} {count}" for way, count in counts.items()) + "."]
            + ([f"Back to planning: " + ", ".join(f"the {stage} stage {count}" for stage, count in stages.items()) + "."] if stages else [])
            + [f"- {each['finding']}: {each['goes']}" + (f" ({each['stage'].strip().lower()})" if each["goes"] == "planning" else "") for _at, each in found])


# --- a grave defect held against the plan's kept pages ----------------------------------------------------------------------------

def research_pages(read):
    """[each file of the plan that holds what research found of an outside system, a path from the project's folder]: the files of the slice's research
    folder (`research/`, or `NNN_research/` as the stages number it) and its kept pages' folder (`pages/`, named as a folder, with its ending `/`).
    [] where the plan keeps none."""
    folder, found = read["folder"], []
    for each in sorted(folder.iterdir()) if folder.is_dir() else []:
        if each.is_dir() and RESEARCH_FOLDER.fullmatch(each.name):
            found += [start.relative(read, path) for path in sorted(each.rglob("*")) if path.is_file()]
    if (folder / "pages").is_dir():
        found.append(start.relative(read, folder / "pages") + "/")
    return found


def pages_said(pages):
    """`[[pages]]`: a path a line, or a plain line that the plan keeps none."""
    return "\n".join(pages) or "(none: the plan keeps no research document and no kept page of an outside system)"


def defects_listed(defects, found, tried):
    """`[[defects]]`: each grave defect handed, by the name of its first finding, then its title, then its findings as the owner's list shows them, each
    with what its reader wrote whole, the command its reader ran, and the reproduction where a lead tried it."""
    lines = []
    for number, defect in enumerate(defects, 1):
        lines.append(f"{number}. `{defect['key']}`: {defect['defect']}")
        for each in defect["findings"]:
            held, lead = found.get(each["finding"]) or {}, tried.get(each["finding"]) or {}
            lines.append(f"   - `{each['finding']}`{' (grave)' if each['grave'] else ''}, at {each['place']}: {' '.join(str(each['meets']).split())}")
            if held.get("ran") and str(held.get("command", "")).strip():
                lines.append(f"     its reader ran `{held['command']}`")
            if lead.get("result") == "reproduced":
                lines.append(f"     a lead tried it: `{lead['command']}` gave: {' '.join(lead['gave'].split())}")
    return "\n".join(lines)


def among(page, pages):
    """Whether a page is one of `pages`, or a file under a folder of them (a path ending in `/`)."""
    return any(page == each or (each.endswith("/") and page.startswith(each)) for each in pages)


def squeezed(words):
    """Words with each run of white space made one space: all a quote is forgiven."""
    return " ".join(str(words).split())


def page_wrong(page, quote, pages, project):
    """Why a page and the words quoted from it do not hold, or '': the page one of the plan's handed, there, and holding the words word for word."""
    path = pathlib.PurePosixPath(page.replace("\\", "/"))
    if path.is_absolute() or ".." in path.parts:
        return f"\"page\" is \"{page}\": a path from the project's folder, as the pages handed are written"
    name = path.as_posix()
    if not among(name, pages):
        return f"\"page\" is \"{page}\", which is none of the plan's pages handed (" + (", ".join(pages) or "none") + ")"
    where = pathlib.Path(project) / name
    if not where.is_file():
        return f"\"page\" is \"{page}\", and there is no such file in the project"
    if squeezed(quote) not in squeezed(where.read_text(encoding="utf-8", errors="replace")):
        return f"the words of \"quote\" are not on {name} word for word (only a run of white space is taken as one space): they are copied from the page"
    return ""


def read_grave(path, given):
    """[(line, the verdict)] of a grave defects' file, against `given` ({defects: [the names listed], pages: [the plan's pages], project: its folder}):
    each listed defect once, nothing else; `stopped` with a page and its words; a page among those handed, there, and holding the words quoted."""
    defects, pages, project = list(given["defects"]), list(given["pages"]), given["project"]
    seen = {}

    def wrong(held, at):
        if held["defect"] not in defects:
            return f"\"{held['defect']}\" is no defect listed: each is named by the name of its first finding (" + ", ".join(defects) + ")"
        if held["defect"] in seen:
            return f"\"{held['defect']}\" was listed already, at line {seen[held['defect']]}: one line a defect"
        if held["harm"] not in HARMS:
            return f"\"harm\" is \"{held['harm']}\", and it is one of " + ", ".join(f'"{each}"' for each in HARMS)
        if not held["why"].strip():
            return "\"why\" is empty: one sentence of why"
        page, quote = held["page"].strip(), held["quote"]
        if held["harm"] == "stopped" and (not page or not quote.strip()):
            return "\"stopped\" names the page that shows the harm stopped and copies its words (\"page\" and \"quote\")"
        if bool(page) != bool(quote.strip()):
            return "\"page\" and \"quote\" go together: a page is named with the words copied from it, or neither is"
        why = page_wrong(page, quote, pages, project) if page else ""
        if why:
            return why
        seen[held["defect"]] = at
        return ""

    found = reading.lines_of(path, GRAVE, wrong)
    left = [name for name in defects if name not in seen]
    if left:
        raise Refused(f"{path} leaves {len(left)} defects listed without a line: " + "; ".join(left) + ": each is held against the plan's pages once")
    return found


def said_grave(found):
    return ([f"{len(found)} grave defects held against the plan's pages: " + ", ".join(f"{harm} {sum(1 for _at, each in found if each['harm'] == harm)}"
                                                                                       for harm in HARMS) + "."]
            + [f"- {each['defect']}: {each['harm']}" + (f" ({each['page']})" if each["page"] else "") for _at, each in found])


def given_of(path, named=None):
    """What a grave defects' file is held against: the file beside it, `grave-given.json`, as the script that conducts writes it in the session's folder."""
    where = pathlib.Path(named) if named else pathlib.Path(path).parent / GRAVE_GIVEN
    try:
        given = json.loads(where.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise Refused(f"{where} cannot be read: it is written beside the file by the script that conducts, with the defects listed and the plan's pages") from None
    if not isinstance(given, dict) or not all(isinstance(given.get(key), want) for key, want in (("defects", list), ("pages", list), ("project", str))):
        raise Refused(f"{where} is not {{\"defects\": [...], \"pages\": [...], \"project\": \"...\"}}")
    return given


# --- the fix's record ---------------------------------------------------------------------------------------------------------------

def fix_step(kept, number):
    held = (kept.get("steps") or {}).get(number)
    if not held:
        raise Refused(f"there is no step {number} in the register: a fix is opened with `builder.py step SLICE N --fix FINDING ...`")
    if builder.way_of(held) != "fix":
        raise Refused(f"step {number} is no fix (it holds {', '.join(held['rows'])}): `fixed` reads a step opened with `--fix`")
    return held


def deleted(read, machine, kept, base, moved):
    """The test files the step took out: each among the tests whose name says test, or that carried a mark at the step's base."""
    names = [row["name"] for row in kept["rows"]]
    return [path for path, how in sorted(moved.items()) if how == "D" and builder.among_tests(path)
            and (builder.named_test(path) or builder.marks("\n".join(builder.text_at(machine, base, path)), names))]


def fixed(read, machine, kept, number):
    """The record of a fix step, as `fixed` writes it."""
    held = fix_step(kept, number)
    base, commit = held["base"], held.get("commit", "")
    now = commit or builder.tree(read, machine)
    moved = builder.changed(machine, base, now)
    stamps = [{**each, "row": row["name"]} for row in kept["rows"] for each in row["stamps"] if each.get("step") == number and each.get("test")]

    def code_before(tree_):
        return sorted(path for path in builder.changed(machine, base, tree_) if not builder.among_tests(path) and not builder.no_code(read, path))

    tests = {}
    for each in sorted(stamps, key=lambda each: each.get("n", 0)):
        one = tests.setdefault(each["test"], {"test": each["test"], "row": each["row"], "kind": each.get("kind", ""), "red": None, "green": False})
        if each["what"] == "red" and one["red"] is None:
            one["kind"] = each.get("kind", "")
            one["red"] = {"shown": each.get("shown", ""), "at": each.get("at", ""), "code changed before it": code_before(each["tree"]) if each.get("tree") else None}
        elif each["what"] == "green" and one["red"] is not None:
            one["green"] = True
    checks = []
    for row in held["rows"]:
        seen = sorted((each for each in register.row(kept, row)["stamps"] if each.get("kind") == builder.BY_CHECK and each.get("step") == number), key=lambda each: each.get("n", 0))
        reds = [each for each in seen if each["what"] == "red"]
        if reds:
            red = reds[0]
            checks.append({"row": row, "check": red.get("check", ""), "red": {"said": red.get("said", ""), "at": red.get("at", ""),
                                                                              "code changed before it": code_before(red["tree"]) if red.get("tree") else None},
                           "green": any(each["what"] == "green" and each.get("n", 0) > red.get("n", 0) for each in seen)})
    found = {"step": number, "findings": held["rows"], "base": base, "commit": commit, "committed": bool(commit),
             "reproductions": [each for each in tests.values() if each["kind"] == "fixes"],
             "checks": checks,
             "corrected": [each for each in tests.values() if each["kind"] != "fixes"],
             "deleted": deleted(read, machine, kept, base, moved),
             "asserting less": builder.asserting_less(read, machine, kept, held, moved),
             "loosened": builder.said_loosened(kept, builder.excused(builder.loosened(read, machine, kept, base, now, moved), held))}
    found["unheld"] = [name for name in held["rows"] if not any(each["row"] == name for each in found["reproductions"] + checks)]
    found["audit"] = audit_left(read, number, commit)
    found["broke on the way"] = held.get(builder.BROKE, []) if builder.BROKE in held or not commit else not_recorded("committed before its gate recorded what a fix broke")
    return found


def audit_left(read, number, commit):
    """What the audit of a committed step's lines left (`builder.py audit SLICE N`, the conductor's after its gate): its changes and those no test
    noticed, or not recorded with why."""
    try:
        record = json.loads(builder.audit_file(read, number).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        record = None
    if not commit or not record or record.get("commit") != commit:
        return not_recorded(f"its lines were not audited at its commit (`builder.py audit SLICE {number}`, run by the script that conducts after the gate)")
    there = [each for each in record.get("changes", {}).values() if each.get("there")]
    return {"changes": len(there), "noticed": sum(1 for each in there if each.get("noticed")), "no test noticed": record.get("findings", []),
            "no unit test runs it": len(record.get(builder.NO_UNIT) or {})}


def said_red(red):
    """A red of the fix's record, in words: what it showed, and whether code changed before it."""
    changed_ = red["code changed before it"]
    return (f" after code changed ({', '.join(changed_)})" if changed_ else " on the build before the fix" if changed_ is not None else "")


def said_fixed(found):
    lines = [f"Fix step {found['step']} ({', '.join(found['findings'])}): " + (f"committed by its gate at {found['commit'][:7]}" if found["committed"] else "not committed")]
    for each in found["reproductions"] + found["corrected"]:
        red = each["red"]
        lines.append(f"- {each['test']} ({'the reproduction of' if each['kind'] == 'fixes' else 'corrected, of'} {each['row']}): "
                     + ("no red" if red is None else f"red ({red['shown']})" + said_red(red))
                     + (", then green" if each["green"] else ", never green"))
    for each in found.get("checks", []):
        lines.append(f"- the stack's check, `{each['check']}` ({each['row']}, held by the check itself): red ({each['red']['said'][:160]})" + said_red(each["red"])
                     + (", then green" if each["green"] else ", never green"))
    lines += [f"- no reproduction: {name}" for name in found["unheld"]]
    lines += [f"- a test deleted: {path}" for path in found["deleted"]]
    lines += [f"- asserting less: {each}" for each in found["asserting less"]]
    lines += [f"- a check loosened: {each}" for each in found["loosened"]]
    broke = found.get("broke on the way")
    if isinstance(broke, list):
        lines += [f"- broke on the way, and mended before its commit: {builder.said_broken(each['tests'])}" for each in broke]
    audit = found.get("audit") or {}
    if NOT_RECORDED in audit:
        lines.append(f"- the audit: not recorded: {audit[NOT_RECORDED]}")
    elif audit:
        lines.append(f"- the audit of its lines: {audit['changes']} small changes, {audit['noticed']} noticed; {len(audit['no test noticed'])} no test noticed, each a finding"
                     + (f"; {audit['no unit test runs it']} more not tried, on lines no unit test runs" if audit.get("no unit test runs it") else "")
                     + "".join(f"\n  - {each['file']}:{each['line']} {each['change']}" for each in audit["no test noticed"]))
    return lines


# --- the small lane -----------------------------------------------------------------------------------------------------------------

HISTORY, SQUASHED = "its history", "a squash merge"


def squash_merged(machine, kept, last, default):
    """(how many paths the slice's commits changed, the first of them that differs at the default's head): every path changed between the commit the
    build's branch was made from and the last step's commit, the build's records aside, compared with the default's head. (0, why) where it cannot be told."""
    base = kept.get("from", "")
    if not base:
        return 0, "the register does not say which commit the build's branch was made from"
    if machine.git("cat-file", "-e", f"{last}^{{commit}}")[0] != 0:
        return 0, (f"the slice's last commit ({last[:7]}) is not in this copy, as after a squash merge: the build's records copied out hold it in `commits.bundle`, "
                   "which `request.py back SLICE FROM` lays in")
    code, said = machine.git("diff", "--name-only", "--no-renames", "-z", base, last)
    paths = [path for path in said.split("\0") if path.strip() and path.split("/")[0] != start.BUILDING] if code == 0 else []
    if not paths:
        return 0, f"git could not say what the slice's commits changed ({start.last(said)})" if code else "the slice's commits changed nothing"
    code, said = machine.git("diff", "--name-only", "--no-renames", "-z", last, default)
    if code != 0:
        return 0, f"git could not compare {default} with the slice's last commit ({start.last(said)})"
    differ = set(filter(None, said.split("\0")))
    return len(paths), next((path for path in paths if path in differ), "")


def merged_at(read, machine, kept):
    """(the default branch, the last step's commit, how it is merged: `its history` or `a squash merge`, said in words), where the slice is merged: every step
    committed, and the default's history holding the last, or every file the slice's commits changed byte-equal at the default's head as the last left it
    (a squash merge, which never holds the slice's commits). Refused otherwise."""
    default = start.default_branch(read, machine)
    if default is None:
        raise Refused("no default branch is known here (the remote's, the stack's, `main` or `master`): the lane starts from the merged default branch, fetched first")
    steps = kept.get("steps") or {}
    open_ = [number for number, held in steps.items() if not held.get("commit")]
    if open_ or not steps:
        raise Refused((f"step {open_[0]} is open" if open_ else "no step is committed") + ": the slice is not merged, and a fault met before the merge is a finding of "
                      "the slice's own, fixed on its branch (`builder.py step SLICE N --fix FINDING ...`)")
    last = steps[max(steps, key=int)]["commit"]
    if machine.git("merge-base", "--is-ancestor", last, default)[0] == 0:
        return default, last, HISTORY, f"{default}'s history holds the slice's last commit ({last[:7]})"
    count, differs = squash_merged(machine, kept, last, default)
    if count and not differs:
        return default, last, SQUASHED, f"a squash merge: each of the {count} files the slice's commits changed is at {default}'s head as the last step's commit left it ({last[:7]})"
    raise Refused(f"{default} does not hold the slice's last commit ({last[:7]}), nor every file the slice changed as that commit left it ("
                  + (f"the first that differs: {differs}" if count else differs) + "): the slice is not merged yet, and a fault met before the merge is fixed on the "
                  "slice's branch (`builder.py step SLICE N --fix FINDING ...`); where it was merged and the default changed since, the fault is fixed in a slice of its own")


def lane(read, machine, kept, name, findings, out, folder):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", name):
        raise Refused(f"'{name}' is not a lane's name: a few words of the fault in small letters and dashes, as `lapsed-ticket-paid` (the branch is fix/NAME)")
    if machine.where() != "inside":
        raise Refused(start.INSIDE_ONLY)
    loose = builder.not_committed(read, machine, kept)
    if loose:
        raise Refused(f"{len(loose)} files are changed and in no commit (the first: {loose[0][3:]}): the lane starts from the merged default branch as it is. "
                      "They are committed where they belong, or removed")
    default, _last, way, how = merged_at(read, machine, kept)
    branch = f"fix/{name}"
    if machine.git("rev-parse", "-q", "--verify", f"refs/heads/{branch}")[0] == 0:
        raise Refused(f"the branch {branch} is there already: a lane is named again, or its pull request (`fix.py request SLICE`) is made from it")
    was = machine.git("rev-parse", "--abbrev-ref", "HEAD")[1].strip()
    code, said = machine.git("checkout", "-q", "-b", branch, default)
    if code != 0:
        raise Refused(f"the branch {branch} could not be made from {default} ({start.last(said)}): it is put right in the VM's copy, and the lane opened again")
    base = machine.git("rev-parse", "HEAD")[1].strip()
    number = str(max(map(int, kept.get("steps") or {"0": None})) + 1)
    if builder.main(["step", folder, number, builder.FIX, *findings], out, machine) != 0:
        machine.git("checkout", "-q", was)
        machine.git("branch", "-q", "-D", branch)
        print(f"The lane is not opened: the fix step was refused as said above, and {branch} is taken away again.", file=out)
        return 1
    start.write(read["made"] / LANE, json.dumps({"lane": name, "branch": branch, "from": default, "base": base, "merged": way, "step": number, "findings": list(findings),
                                                  "opened": start.now()}, indent=2) + "\n")
    print(f"The lane is open: {branch}, from {default} at {base[:7]}, and fix step {number} on it. The slice is merged: {how}. Next, by the builder's script: each finding's failing test "
          "(`kd-fixes: FINDING`) and its `red`, the fix, `green`, the `gate`; then `fix.py request SLICE` says what its pull request holds.", file=out)
    return 0


def request(read, machine, kept):
    """The lines of the lane's pull request, as `request` writes them."""
    try:
        held = json.loads((read["made"] / LANE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise Refused(f"no lane is open for this slice ({start.made_in(read)}/{LANE}): it is opened with `fix.py lane SLICE NAME FINDING ...`") from None
    step = fix_step(kept, held["step"])
    if not step.get("commit"):
        raise Refused(f"fix step {held['step']} is not committed: its failing test, the fix and its `gate` come first")
    here = machine.git("rev-parse", "--abbrev-ref", "HEAD")[1].strip()
    if here != held["branch"]:
        raise Refused(f"the VM's copy is on {here}, and the lane is {held['branch']}: git checkout {held['branch']}")
    head = machine.git("rev-parse", "HEAD")[1].strip()
    commits = machine.git("rev-list", f"{held['base']}..HEAD")[1].split()
    if head != step["commit"] or commits != [step["commit"]]:
        raise Refused(f"{held['branch']} holds {len(commits)} commits on {held['from']}, and the lane's pull request is one: the fix step's commit ({step['commit'][:7]}), "
                      "made by its gate. What came after it is taken back (git reset --soft " + step["commit"][:7] + "), or goes in a lane of its own")
    loose = builder.not_committed(read, machine, kept)
    if loose:
        raise Refused(f"{len(loose)} files are changed and in no commit (the first: {loose[0][3:]}): what the pull request holds is its commit alone")
    record = fixed(read, machine, kept, held["step"])
    title = machine.git("log", "-1", "--format=%s", head)[1].strip()
    stat = machine.git("diff", "--numstat", "--no-renames", held["base"], head)[1].splitlines()
    lines = [f"# {title}", "", f"From `{held['branch']}` into `{held['from']}`: one commit, {head[:7]}, made by the build's gate on {held['base'][:7]}.",
             "", "## The fault, and its test", ""]
    for name in held["findings"]:
        tests = [each for each in record["reproductions"] + record["checks"] if each["row"] == name]
        lines.append(f"- {name}: " + ("; ".join((f"`{each['test']}`, " if "test" in each else f"the stack's check (`{each['check']}`), ")
                                               + ("seen red on the merged build, before the fix" if each["red"] and not each["red"]["code changed before it"]
                                                  else "seen red after code changed" if each["red"] else "never seen red")
                                               + (", and green after it" if each["green"] else ", never green") for each in tests) or "no test holds it"))
    lines += [f"- corrected, and keeping what it asserted: `{each['test']}` ({each['row']})" for each in record["corrected"]]
    lines += ["", "## What it changes", ""]
    for each in stat:
        parts = each.split("\t")
        if len(parts) == 3:
            lines.append(f"- `{parts[2]}`: {parts[0]} lines added, {parts[1]} taken out")
    lines += ["", "## The gate", "", f"Fix step {held['step']} was committed by the build's gate, every step's gate with nothing left out: the tests, the stack's check "
              "on the commit alone in a new folder, the product started."]
    return lines


# --- what is kept of a slice --------------------------------------------------------------------------------------------------------

def not_recorded(why):
    return {NOT_RECORDED: why}


def figure(said, pattern):
    found = re.search(pattern, said or "")
    return int(found.group(1)) if found else None


def kept_of(read, kept):
    """What is kept of a slice, as `kept` writes it: each figure, or {"not recorded": why}."""
    made = read["made"]
    load = lambda name: json.loads((made / name).read_text(encoding="utf-8")) if (made / name).is_file() else None    # noqa: E731
    conducted = load("conducted.json")
    builders = [each.get("session") or {} for each in ((conducted or {}).get("steps") or {}).values()]
    ended = (load(END_CONDUCTED) or {}).get("sessions") or []           # the end's sessions but its fixers, which are steps of `conducted.json`
    sessions = builders + ended
    found = {"slice": read["folder"].name}
    costs = [each["cost usd"] for each in sessions if isinstance(each.get("cost usd"), (int, float))]
    found["cost"] = ({"usd": round(sum(costs), 2), "of": f"{len(costs)} of {len(sessions)} sessions"
                      + ("" if len(costs) == len(sessions) else f"; the other {len(sessions) - len(costs)} said no cost (ended before the tool said it, or by a "
                                                                "command whose record holds no result line), so this is less than what was spent")}
                     if costs else
                     not_recorded("no record of the build holds what a session cost: the conductor keeps each session's seconds, and a cost only where the "
                                  "session's own record ends in the tool's result line"))
    seconds = [each["seconds"] for each in sessions if isinstance(each.get("seconds"), (int, float))]
    found["time"] = ({"minutes": round(sum(seconds) / 60, 1), "of": f"{len(seconds)} sessions: {len(builders)} builders' and fixers' (`conducted.json`), "
                      f"{len(ended)} of the end's (`{END_CONDUCTED}`)"}
                     if seconds else not_recorded("no builder session's time is recorded (`conducted.json`, written by the conductor, is not there)"))
    gated = [held for held in (kept.get("steps") or {}).values() if held.get("commit") and held.get("said")]
    test_lines = [figure(held["said"], r"(\d+) lines of test to") for held in gated]
    code_lines = [figure(held["said"], r"lines of test to (\d+) of code") for held in gated]
    found["tests to code"] = ({"lines of test": sum(test_lines), "lines of code": sum(code_lines),
                               "to one": round(sum(test_lines) / sum(code_lines), 2) if sum(code_lines) else None, "of": f"{len(gated)} steps committed by their gate"}
                              if gated and None not in test_lines + code_lines else not_recorded("no step committed by its gate recorded its lines of test and of code"))
    audits = [load(path.name) for path in sorted(made.glob(builder.AUDITS.format(number="*")))]
    fixes = [each for each in audits if each and builder.way_of((kept.get("steps") or {}).get(each.get("step"), {})) == "fix"]
    found["the audit"] = ({"steps audited": len(audits), "changes no test noticed": sum(len(each.get("findings", [])) for each in audits if each),
                           "fix steps audited": len(fixes), "changes no test noticed in fix steps": sum(len(each.get("findings", [])) for each in fixes)}
                          if audits else not_recorded("no step was audited (no `audit-N.json` in the build's folder)"))
    folder = made / READ
    files = sorted(path for path in folder.glob("*.jsonl") if path.stem not in NOT_READERS
                   and not reading.LATE_WALK.fullmatch(path.stem)) if folder.is_dir() else []      # a late walk and the head's cold read were made after the matching
    groups = folder / "groups.json"
    try:
        _lines, defects = reading.match(groups, files) if files and groups.is_file() else (None, None)
    except Refused as error:
        defects, why_not = None, f"the matching's groups kept are not as `read.py match` takes them: {error}"
    else:
        why_not = f"the readers' files and the matching's groups are not kept in {start.made_in(read)}/{READ}/"
    if defects is not None:
        estimate, why = reading.unfound([len(each["readers"]) for each in defects], len(files))
        found["defects"] = {"found": len(defects), "readers": len(files)}
        found["unfound, estimated"] = {"about": round(estimate, 1), "how": why} if estimate is not None else not_recorded(why)
        leads_, _names = reading.leads(files)
        found["each reader's yield"] = {path.stem: {"findings": sum(1 for name in leads_ if name.rsplit(":", 1)[0] == path.stem),
                                                    "defects": sum(1 for each in defects if path.stem in each["readers"]),
                                                    "defects no other reader found": sum(1 for each in defects if each["readers"] == [path.stem]),
                                                    **({"angle": angle(path.stem)} if angle(path.stem) else {})} for path in files}
    else:
        found["defects"], found["unfound, estimated"], found["each reader's yield"] = not_recorded(why_not), not_recorded(why_not), not_recorded(why_not)
    fixes = [held for held in (kept.get("steps") or {}).values() if builder.way_of(held) == "fix" and held.get("commit")]
    before = sum(1 for held in fixes if builder.BROKE not in held)
    broke = sum(1 for held in fixes if held.get(builder.BROKE))
    found["fixes that broke something"] = (
        not_recorded("no fix step was committed by its gate") if not fixes else
        not_recorded(f"{before} of the {len(fixes)} fix steps were committed before their gate recorded what a fix broke") if before else
        {"fix steps": len(fixes), "broke something": broke, "share": round(broke / len(fixes), 2),
         "how": "a refusal of the fix step's gate that named a test which passed when the step began"})
    sorted_ = folder / "sorted.jsonl"
    gaps = sum(1 for row in kept["rows"] for each in row["stamps"] if each.get("what") == "gap")
    try:
        owner = sum(1 for _at, each in reading.lines_of(sorted_, SORTED, optional=("breaks",)) if each["goes"] == "the owner") if sorted_.is_file() else \
            not_recorded(f"no sorting is kept ({start.made_in(read)}/{READ}/sorted.jsonl)")
    except Refused as error:
        owner = not_recorded(f"the sorting kept is not as `fix.py sort` takes it: {error}")
    found["the owner stopped"] = {"findings that went to the owner": owner, "gaps that stopped the build for a planning stage": gaps}
    return found


def said_kept(found):
    def one(value):
        if isinstance(value, dict) and NOT_RECORDED in value:
            return f"not recorded: {value[NOT_RECORDED]}"
        if isinstance(value, dict):
            return "; ".join(f"{name} {one(each)}" for name, each in value.items())
        return str(value)
    return [f"What is kept of {found['slice']}:"] + [f"- {name}: {one(value)}" for name, value in found.items() if name != "slice"]


# --- the commands ---------------------------------------------------------------------------------------------------------------

def main(arguments, out=sys.stdout, machine=None):
    shapes = {"fixed": 3, "request": 2, "kept": 2}
    least = {"leads": 3, "sort": 3, "lane": 4}
    if not arguments or (arguments[0] in shapes and len(arguments) != shapes[arguments[0]]) or (arguments[0] in least and len(arguments) < least[arguments[0]]) \
            or (arguments[0] == "grave" and len(arguments) not in (2, 3)) or arguments[0] not in (*shapes, *least, "grave"):
        print(__doc__, file=out)
        return 2
    command = arguments[0]
    try:
        if command == "grave":
            print("\n".join(said_grave(read_grave(arguments[1], given_of(arguments[1], arguments[2] if len(arguments) == 3 else None)))), file=out)
            return 0
        if command == "leads":
            found, _readers = reading.leads(arguments[2:])
            print("\n".join(said_leads(found, read_leads(arguments[1], found))), file=out)
            return 0
        if command == "sort":
            rest = list(arguments[2:])
            tried_path = None
            if "--leads" in rest:
                at = rest.index("--leads")
                if at + 1 >= len(rest):
                    print(__doc__, file=out)
                    return 2
                tried_path = rest[at + 1]
                del rest[at:at + 2]
            found, _readers = reading.leads(rest)
            sure = confirmed(found, read_leads(tried_path, found)) if tried_path else list(found)
            print("\n".join(said_sorted(read_sorted(arguments[1], sure))), file=out)
            return 0
        read = reading.loaded(arguments[1])
        kept = reading.register_of(read)
        machine = machine or start.Machine(read["project"])
        if command == "fixed":
            found = fixed(read, machine, kept, arguments[2])
            start.write(read["made"] / f"fix-{arguments[2]}.json", json.dumps(found, indent=2, ensure_ascii=False) + "\n")
            print("\n".join(said_fixed(found)), file=out)
            return 0
        if command == "lane":
            return lane(read, machine, kept, arguments[2], arguments[3:], out, arguments[1])
        if command == "request":
            lines = request(read, machine, kept)
            start.write(read["made"] / REQUEST, "\n".join(lines) + "\n")
            print("\n".join(lines), file=out)
            print(f"\nNot opened here: `request.py write {arguments[1]}` checks the lane and writes what is to be opened, with these lines as its text.", file=out)
            return 0
        found = kept_of(read, kept)
        start.write(read["made"] / KEPT, json.dumps(found, indent=2, ensure_ascii=False) + "\n")
        print("\n".join(said_kept(found)), file=out)
        return 0
    except (Refused, start.Refused, builder.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
