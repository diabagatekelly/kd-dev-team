#!/usr/bin/env python3
"""The pull request (stage 23): the checks before it is opened, what it holds and its text, and what follows it, from the VM to the owner's machine
and back.

Inside the project's VM, in its copy of the project (what a builder wrote is run nowhere else):

    python3 -I request.py ready SLICE              each check before a pull request is opened, a yes or a no and its line, then the measures:
                                                   the tree clean and not the default branch; the stack's install, check and every test (the
                                                   integration tests among them, which the audit runs on no change) on a clean copy of the
                                                   commit, with the register's made-up settings; the register complete; the end's scripts (stages 18 and 19) run on the slice as it
                                                   stands; the screens shown before and after; the readers (stages 20 and 21); the findings
                                                   tried, sorted and fixed (stage 22), no grave defect standing without the owner's word; the plan
                                                   as the default branch holds it where the branch last took it in; what it
                                                   holds. For the small lane (a branch `fix/NAME` with its `lane.json`),
                                                   the lane's one commit in place of the stages. Then the sessions' cost and time,
                                                   as their records hold them, or not recorded. What it said is kept as
                                                   building/SLICE-NAME/ready.json, each no with whether a builder mends it
                                                   (`mendable`), which `conduct.py end` reads to start the mend
    python3 -I request.py write SLICE              refused on any no; else what is to be opened, in building/SLICE-NAME/: its text, drawn from
                                                   the scripts' lines (`request.md`), what it is (`request.json`: the branch, the branch it goes
                                                   into, its head, its title), the follow-up issues (`issues.json`: one for each defect that still
                                                   stands and is more than a line, [{"key", "title", "body"}]) and the branch's commits as one
                                                   file (`commits.bundle`), for the owner's machine to fetch. Nothing is sent from the VM
    python3 -I request.py owner SLICE FINDING WORDS
                                                   the owner's word on a grave defect that still stands, given by one of its findings (the word on
                                                   one finding is the word on its defect: hold the slice and go back, or ship with it as an issue),
                                                   kept as one line of building/SLICE-NAME/read/owner.jsonl. Nothing else needs their word: `conduct.py
                                                   end` puts only these to them. What a fix's reader ran and no later fix step holds
                                                   (`fix-read-N.jsonl`, kept by `conduct.py end`) stands too
    python3 -I request.py back SLICE FROM          in a new VM after the merge: the build's folder copied out at the merge (FROM, as `out` wrote
                                                   it) laid back as building/SLICE-NAME in a copy of the merged default branch, kept out of its
                                                   commits, so that `fix.py lane` can open the small lane there. After a squash merge the slice's
                                                   commits are in no branch of the copy: they are laid in from the records' `commits.bundle`, and
                                                   the default taken as merged where it holds every file the slice changed as they left it

Where the code host is reached. Inside the project's VM where its own `gh` is signed in there (`gh auth status` says so: the VM tool passes the
owner's sign-in through for that VM alone, `steer.py`), `open`, `watch` and `comments` are run there, given no DEST: they keep what they write in
the build's own folder, building/SLICE-NAME, the branch is sent from the VM's copy, and nothing is copied out or fetched first. Where the VM does not
reach the code host (an owner who does not pass their sign-in through), they are run on the owner's machine as below, given DEST, as before. `merged`
is always the owner's machine's: it asks the VM's `gh` where the VM reaches the code host, and the commits are then held on the code host.

    inside the VM, where it reaches the code host:
    python3 -I request.py open SLICE               the branch sent from the VM's copy, each follow-up issue opened once, the pull request opened
    python3 -I request.py watch SLICE [--minutes N]                                as below, a red round's lines kept as building/SLICE-NAME/red-R.txt
    python3 -I request.py comments SLICE

On the owner's own machine, in the project's folder:

    python3 -I request.py out SLICE DEST           the VM's building/SLICE-NAME copied out to DEST, a new folder, through the VM tool, and every
                                                   file found there as the VM holds it (`out.json`: each file by git's hash of it)
    python3 -I request.py open SLICE DEST          the commits fetched from DEST's bundle into the branch of the same name here, that branch sent to
                                                   the remote, each follow-up issue of `issues.json` opened (one the code host holds open already,
                                                   by the marker line `kd-defect: SLICE/KEY` its body ends with, is taken as it is), and the pull
                                                   request opened with its text, each issue's link in it (or its text brought up to date where one
                                                   is open): the text names where the build's records are kept (DEST). Kept as `opened.json`, each
                                                   issue's link as soon as it is opened, so that `open` run again opens nothing twice
    python3 -I request.py watch SLICE DEST [--minutes N]
                                                   the pull request's checks, waited on to a settled result (N minutes at most, 30 where none
                                                   is given): green where every check ran and passed. No check, or one still running, is never
                                                   green. A failed or cancelled check none of whose steps ran (the code host's
                                                   job says so) is no red round: it is run again once (`gh run rerun RUN --failed`)
                                                   and watched again; never run twice, it is the owner's, with no fixer and no round.
                                                   A red check's failing lines are kept for the fixer as DEST/red-R.txt, R being the round
                                                   (copied into the VM, where `conduct.py red SLICE FILE --command COMMAND` starts its fixer);
                                                   three rounds red, and it is the owner's. Where no lines can be fetched, the file says
                                                   so plainly, and whether the log's site refused the machine or no log is kept. Each
                                                   look kept as a line of `watched.jsonl`
    python3 -I request.py comments SLICE DEST      an outside reviewer's comments on the pull request, kept as DEST/comments.jsonl, one line of
                                                   JSON a comment: {"comment": "its name", "by": "who", "place": "path:line, or empty", "says": "..."}.
                                                   The pull request's own author's are left out
    python3 -I request.py merged SLICE DEST        once the owner has merged it: what planning's coming-back is due to mark built, and the VM
                                                   destroyed, only where every commit of its copy is held here (where the VM reaches the code host:
                                                   on the code host) and every file of its build's folder is in DEST as the VM holds it. Where the
                                                   VM reaches the code host and DEST is not there yet, the records are copied out into it first

Anywhere:

    python3 -I request.py verdicts VERDICTS COMMENTS
                                                   the verdict given each comment of COMMENTS, one line of JSON a comment: {"comment": "its name",
                                                   "verdict": "fix" | "decline" | "later" | "already done", "why": "what in the code or the plan shows it"},
                                                   no other key, `why` never empty (a decline's reason is one that can be checked). Refused where a
                                                   line is not so, names no comment or one already given a verdict, or a comment is left without one

SLICE is the slice's folder, for example planning/slice-001.

Where the stack picks an integration client, the text says, a row each under `## Each row, where to see it`, where to see it: the journey, its
step's name and the moment in its video (`building/SLICE-NAME/journeys/J1/video.webm`, in the owner's project folder, carried there by `steer.py`
and ignored by git), or, for a row no screen shows, the tests that hold it, its own through the product first. The checks before it is opened hold
the journeys (`check_journeys`): run by the end on the head, every one passed, every row a state shows with its frame; where the stack picks no
journey tool, a yes with its reason.

What a pull request holds is the branch's commits: code, tests, the workflow, the README and `assumed.md`, and never the build's records
(`building/`), which are copied out and named in its text. Its text says what was built (each row of the register), names the criteria it
completes on a line `Completes: slice N: ...` (the line planning's coming-back reads from a merged pull request: `startup/tracker.sh`), the
follow-up issues (each defect that still stands, a finding at a time grouped by the matching, gravest first, each linked once opened), what was
gone since the fixes (a finding the leads tried again on the product as it stands did not meet), the findings not reproduced and those that went
to a line, the screens shown before and after, each check's line and the measures, the slice's tests as built among them (`end.py tests`, in a
line). A reader of the end that ended on every try with nothing kept is said by name at the top of the text, how each try ended beside it, and in
the readers' check before it is opened: what it was to read was read by no one. The readers' check names the cold read of the delivered head
(`read/cold-head.jsonl`, made where a commit after the head the readers read changed the product's code or its tests), or says it was not made
and why; what it found stands as a follow-up issue labelled so, one it did not run marked a lead, not tried, and its findings are one defect with
those already standing where its matching put them together (`read/groups-head.json`). Each grave defect is held against the plan's kept pages
before it reaches the owner (the end's record, `end-conducted.json`, keeps each verdict), and the verdict is advice, never a reason to keep it
from them (the owner, 2026-12-16): every grave defect standing without their word is theirs, the verdict's line beside it in their list, and in
the follow-up issue and the pull request's list once they ship with it. Nothing stands in the text that is not in an issue or a line, and no finding is in two issues. The small lane's text is `fix.py`'s (`request`): there is one drawing of each.

The code host is asked through its own tool, `gh`, on the owner's machine only; the unit tests hand a made-up one. The VM is destroyed by its own
tool (`sbx rm`); the command that destroys it is handed to `merged`, so that a test destroys nothing.

The exit is 0 where every check holds or the command did what it says, 1 where a check says no or it is refused (`watch`: anything but green),
2 for a command not written as above. No model, no cost.
"""
import hashlib
import importlib.util
import json
import pathlib
import re
import shlex
import shutil
import sys
import time

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fixing = _load("fix", _HERE / "fix.py")
planner = _load("planner", _HERE / "planner.py")
reading, builder, start, end = fixing.reading, fixing.builder, fixing.start, fixing.end
register = start.register

YES, NO = start.YES, start.NO
TEXT, WHAT, BUNDLE, OUT, OPENED, WATCHED, MERGED, OWNER = ("request.md", "request.json", "commits.bundle", "out.json", "opened.json", "watched.jsonl",
                                                          "merged.json", "owner.jsonl")
MARKER = "kd-defect:"
ISSUES, AGAIN = "issues.json", "leads-again.jsonl"          # what is opened as issues with the pull request; the leads tried again after the fixes
HEAD_READ, GROUPS_HEAD = fixing.HEAD_READ, "groups-head.json"  # the cold read of the delivered head, and its findings matched with those still standing
COMMENTS, VERDICTS_FILE = "comments.jsonl", "verdicts.jsonl"
VERDICTS = ("fix", "decline", "later", "already done")
VERDICT = {"comment": str, "verdict": str, "why": str}
COMMENT = {"comment": str, "by": str, "place": str, "says": str}
OWNER_SAID = {"finding": str, "said": str, "at": str}
ROUNDS = 3                      # a red check goes to a fresh fixer three times at most; then it is the owner's
MINUTES = 30                    # how long `watch` waits for the checks to settle, where no other figure is given
PAUSE = 30                      # seconds between two looks at the checks
SETTLED = {"pass": "passed", "fail": "failed", "cancel": "cancelled", "skipping": "skipped"}       # `gh pr checks`'s buckets that are a result
NOT_LINKED = "The build's records: not copied out of the VM yet. `request.py open` names where they are kept."
RECORDS = "The build's records are kept outside the repository, copied out of the VM at the merge's side: `{dest}` (`out.json` lists each file)."
IN_THE_VM = "The build's records are kept outside the repository, in the VM's `{folder}`, and copied out to the owner's machine before the VM is retired."
VM_GH = ("gh",)                 # the code host's own tool inside the VM, asked from the owner's machine through the VM tool
SIGNED = "Logged in to"         # what `gh auth status` says of a sign-in it holds
GH = ("gh",)
Refused = reading.Refused


def now():
    return start.now()


def sleep(seconds):
    """The one wait between two looks at the checks; the unit tests put none in its place."""
    time.sleep(seconds)


# --- what the build's records hold -------------------------------------------------------------------------------------------

def load_json(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None


def readers_files(read, late=False):
    """The readers' files kept in the build's folder (`read/`), the walk's among them: every `.jsonl` but the leads (tried once, and again after the
    fixes), the sorting and the owner's words. A late walk's (`walk-2.jsonl`, walked after the fix rounds) only where `late` is asked: the matching,
    the leads and the sorting were made of the others, and what a late walk finds stands as a fix's reader's does (`late_found`)."""
    folder = read["made"] / fixing.READ
    return sorted(path for path in folder.glob("*.jsonl") if path.stem not in fixing.NOT_READERS
                  and (late or not reading.LATE_WALK.fullmatch(path.stem))) if folder.is_dir() else []


def late_walks(read):
    """The late walks' files (`read/walk-N.jsonl`), in their order."""
    return sorted((path for path in readers_files(read, late=True) if reading.LATE_WALK.fullmatch(path.stem)), key=lambda path: int(path.stem.split("-")[1]))


def late_found(read):
    """{"walk-N:LINE": the line} of each late walk's lines that do not hold: found after the matching, the leads and the sorting were made, each stands as
    a finding a fix's reader found does, and is carried as one (an issue, unless the leads tried again do not meet it)."""
    found = {}
    for path in late_walks(read):
        found.update(reading.leads([path])[0])
    return found


def head_found(read):
    """{"cold-head:LINE": the finding} of the cold read of the delivered head (`read/cold-head.jsonl`, kept by `conduct.py end` after the fix rounds):
    read after the matching, the leads and the sorting were made, each stands as a fix's reader's finding does: tried no further (a finding its reader
    ran is confirmed by its run; one it did not is a lead, not tried), and carried as an issue, or put to the owner where grave."""
    path = read["made"] / fixing.READ / f"{HEAD_READ}.jsonl"
    return {f"{HEAD_READ}:{at}": each for at, each in reading.read_findings(path)} if path.is_file() else {}


def the_end_record(read):
    """The end's record (`end-conducted.json`), or {}."""
    held = load_json(read["made"] / fixing.END_CONDUCTED)
    return held if isinstance(held, dict) else {}


def grave_held(read):
    """(the verdicts kept of grave defects held against the plan's pages, [the findings whose holding failed, with the head]) from the end's record."""
    held = the_end_record(read).get("grave") or {}
    return [each for each in held.get("verdicts") or [] if isinstance(each, dict)], [each for each in held.get("failed") or [] if isinstance(each, dict)]


def owner_words(read):
    """{a finding: the owner's words} kept with `owner`."""
    path = read["made"] / fixing.READ / OWNER
    return {each["finding"]: each["said"] for _at, each in reading.lines_of(path, OWNER_SAID)} if path.is_file() else {}


def fixed_findings(kept):
    """The findings a fix step its gate committed holds, but one that waited on a gap in it: that one was not mended there (met on 2026-12-14: a
    finding the end left for the owner was counted fixed, and so was in no list of the pull request). One that waited in a first fix step and was
    mended in a later one is fixed (met the same day: 27 such findings were tried again and three of them put to the owner as standing)."""
    fixes = [held for held in (kept.get("steps") or {}).values() if held.get("commit") and held.get("way") == "fix"]
    done = {name for held in fixes for name in held.get("rows", []) if name not in (held.get("waits") or [])}
    return {row["name"] for row in kept["rows"] if row.get("fix") and row["name"] in done}


def left_findings(kept):
    """{a finding the end left: the gap its fixer met, as the last `left` stamp keeps it (its stage and what is missing)} (`conduct.py`, `TheEnd.left`):
    at the end a fixer's gap is not sent back to planning. Each stands as any other finding does, an issue that names the stage of the plan that has
    to decide it, and no fix step is asked of it any more."""
    found = {}
    for row in kept["rows"]:
        lefts = [each for each in row["stamps"] if each.get("what") == "left"]
        if row.get("fix") and lefts:
            found[row["name"]] = lefts[-1]
    return found


def findings_of(read, kept):
    """What stage 22 left, read by its own scripts: {found, tried, confirmed, sorted, fixed, standing, gone, files} where each part is there, and
    Refused with what to do where a file is not as its script takes it. A finding the leads tried again after the fixes did not reproduce
    (`read/leads-again.jsonl`) stands no more: it is `gone`, mended by a later fix (met on 2026-12-14: one finding was carried to the owner that a
    later fix had mended)."""
    files = readers_files(read)
    found, _readers = reading.leads(files) if files else ({}, [])
    folder = read["made"] / fixing.READ
    tried_path, sorted_path = folder / "leads.jsonl", folder / "sorted.jsonl"
    to_try = [name for name, each in found.items() if fixing.to_try(name, each)]
    if not tried_path.is_file() and to_try:
        raise Refused(f"{len(to_try)} findings are to be tried (the first: {to_try[0]}) and no leads are kept ({start.made_in(read)}/{fixing.READ}/leads.jsonl): each is tried once "
                      "by a fresh session, and its file checked by `fix.py leads`")
    tried = fixing.read_leads(tried_path, found) if tried_path.is_file() else {}
    sure = fixing.confirmed(found, tried)
    if not sorted_path.is_file() and sure:
        raise Refused(f"{len(sure)} findings are confirmed (the first: {sure[0]}) and their sorting is not kept ({start.made_in(read)}/{fixing.READ}/sorted.jsonl): each goes one "
                      "of the five ways, and the file is checked by `fix.py sort`")
    sorted_ = {each["finding"]: each for _at, each in fixing.read_sorted(sorted_path, sure)} if sorted_path.is_file() else {}
    fixed = fixed_findings(kept)
    owners = owner_words(read)
    left = left_findings(kept)
    standing = []
    for name in sure:
        goes = sorted_[name]["goes"]
        grave = bool(found[name].get("grave"))
        if name in fixed:               # wherever the sorting sent it: a further round the owner asked for fixes what went to them or to planning
            continue
        standing.append({"finding": name, "goes": goes, "stage": sorted_[name]["stage"], "grave": grave, "place": found[name].get("place") or found[name].get("item", ""),
                         "meets": found[name].get("meets") or found[name].get("did", ""), "said": owners.get(name, ""), "left": name in left, "gap": left.get(name)})
    broke = fix_read(read)
    for name, each in broke.items():         # what a fix broke, as its reader ran it: it went to the fix, and stands until a fix step holds it
        if each["ran"] and name not in fixed:
            standing.append({"finding": name, "goes": "the fix", "stage": "", "grave": each["grave"], "place": each["place"], "meets": each["meets"],
                             "said": owners.get(name, ""), "left": name in left, "gap": left.get(name)})
    late = late_found(read)
    for name, each in late.items():          # what a late walk found: walked after the fix rounds, it went to no fix of this slice
        if name in fixed:
            continue
        standing.append({"finding": name, "goes": "the fix", "stage": "", "grave": False, "place": each["item"], "meets": each["did"],
                         "said": owners.get(name, ""), "left": False, "late": True})
    head = head_found(read)
    for name, each in head.items():          # what the cold read of the delivered head found: tried no further; one it did not run is a lead
        if name in fixed:
            continue
        standing.append({"finding": name, "goes": "the fix", "stage": "", "grave": each["grave"] and each["ran"], "place": each["place"], "meets": each["meets"],
                         "said": owners.get(name, ""), "left": name in left, "gap": left.get(name), "head": True, "lead": not each["ran"],
                         "said grave": each["grave"]})
    again = tried_again(read, {**found, **broke, **late, **head})
    gone = [each for each in standing if (again.get(each["finding"]) or {}).get("result") == "not reproduced"]
    standing = [each for each in standing if each not in gone]
    for each in standing:                    # a lead of the head's read that the leads tried again met is confirmed by that run
        if each.get("lead") and (again.get(each["finding"]) or {}).get("result") == "reproduced":
            each.update(lead=False, grave=head[each["finding"]]["grave"])
    return {"found": found, "tried": tried, "confirmed": sure, "sorted": sorted_, "fixed": fixed, "standing": standing, "gone": gone, "again": again, "files": files,
            "head": head}


def tried_again(read, known):
    """{a finding: its line} of the leads tried again on the product as it stands after the fixes (`read/leads-again.jsonl`, kept by `conduct.py end`),
    read as `fix.py leads` reads a file of leads, against the findings `known` the file names; {} where none is kept. The end checked it whole against
    the findings it handed; a finding fixed since is no longer standing, and its line says nothing more."""
    path = read["made"] / fixing.READ / AGAIN
    if not path.is_file():
        return {}
    named = {held["lead"] for _at, held in reading.lines_of(path, fixing.LEAD)}
    return fixing.read_leads(path, {name: each for name, each in known.items() if name in named})


def is_line(each):
    """Whether a standing finding stays a line in the pull request's text: the sorting sent it to a line, and it is not grave."""
    return each["goes"] == "a line" and not each["grave"]


def carried(held):
    """The standing findings that are more than a line: each becomes a follow-up issue, and the owner is asked of those whose defect is grave."""
    return [each for each in held["standing"] if not is_line(each)]


def labelled(each):
    """What a finding of the cold read of the delivered head is labelled with, beside its words: found by that read, and a lead not tried where its
    reader did not run it; '' for any other."""
    if not each.get("head"):
        return ""
    return (" (found by the cold read of the delivered head" + ("; a lead, not tried" if each.get("lead") else "")
            + ("; its reader said it grave, and it was not run, so it is not put to the owner" if each.get("lead") and each.get("said grave") else "") + ")")


def defects_of(read, standing):
    """The standing findings as defects, in the order they are first met: [{key, defect, findings, grave, said}], grouped by the matching's groups
    (`read/groups.json`), a finding in no group a defect of its own named by what it met: each finding in exactly one defect. A defect is grave where any of its findings is, and the
    owner's word on any one of its findings is their word on the defect (met on 2026-12-14: 24 findings were put to the owner one by one, and they
    were 9 defects)."""
    of = {}
    # The matching of the delivered head's cold read with the findings then standing first (`read/groups-head.json`): where it put a finding with
    # another, that is its defect, so that what the head's read found of a defect already standing is not a second issue.
    for which, name_ in (("the head's group", GROUPS_HEAD), ("a group", "groups.json")):
        groups = load_json(read["made"] / fixing.READ / name_)
        for number, group in enumerate(groups if isinstance(groups, list) else []):
            if isinstance(group, dict) and isinstance(group.get("findings"), list) and isinstance(group.get("defect"), str):
                for name in group["findings"]:
                    if isinstance(name, str):
                        # a finding named in two groups is the first one's: no finding is in two defects. A group whose words are its findings' names
                        # say nothing of the defect ("Alone: reliability:4", met on 2026-12-14 as an issue's title; "structure 1" to "structure 6", met
                        # in two real builds, 2026-12-22): what the first finding met names it
                        of.setdefault(name, ((which, number), "" if nameless(group["defect"], group["findings"]) else group["defect"]))
    defects = {}
    for each in standing:
        number, words = of.get(each["finding"], (None, ""))
        key = number if number is not None else ("alone", each["finding"])
        defect = defects.setdefault(key, {"key": each["finding"], "defect": named(words or each["meets"]), "findings": [], "grave": False, "said": ""})
        defect["findings"].append(each)
        defect["grave"] = defect["grave"] or each["grave"]
        defect["said"] = defect["said"] or each["said"]
    verdicts, failed = grave_held(read)
    for defect in defects.values():
        names = {each["finding"] for each in defect["findings"]}
        # A verdict holds for a defect whose findings it was given, every one: a finding joined since is held again.
        defect["verdict"] = next((each for each in reversed(verdicts) if names <= set(each.get("findings") or [])), None)
        defect["unheld"] = bool(defect["grave"] and defect["verdict"] is None and any(names <= set(each.get("findings") or []) for each in failed))
    return list(defects.values())


def nameless(words, findings):
    """Whether a matching's words for a group are only its findings' names (a reader's name and a number, in any spelling) and so name no defect."""
    readers = {str(name).split(":")[0].lower() for name in findings if isinstance(name, str)}
    left = str(words).lower()
    for reader in sorted(readers, key=len, reverse=True):
        left = left.replace(reader, " ")
    return not re.sub(r"\b(alone|findings?|and|of|by|line)\b|[\d\W_]", "", left)


def named(words, most=100):
    """An issue's title from what a person meets: the words whole where they fit, else their first sentence where it fits, else cut at a word's end
    (met in two real builds, 2026-12-22: a title was the opening words of a walk's note, cut mid-sentence)."""
    words = " ".join(str(words).split())
    if len(words) <= most:
        return words
    first = re.split(r"(?<=[.!?])\s+", words, maxsplit=1)[0]
    if len(first) <= most:
        return first
    return words[:most].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def page_said(defect):
    """What holding a grave defect against the plan's pages said of it, in sentences, or '': advice shown beside the defect, never a reason to keep it
    from the owner (the owner, 2026-12-16: the check's first trial said `stopped` for a truly grave defect in one run of three). The outside system
    stops the harm, by the page's words; the harm can happen as claimed; the pages do not say; or the check's session failed twice."""
    verdict = defect.get("verdict") or {}
    page, quote, why = verdict.get("page"), verdict.get("quote"), verdict.get("why")
    if verdict.get("harm") == "stopped":
        return (f"The check of the plan's pages: `{page}` says \"{quote}\", so the outside system stops this harm ({why}). "
                "Likely safe to ship with it as an issue.")
    if verdict.get("harm") == "reaches":
        return f"The check of the plan's pages: the harm can happen as claimed ({why})" + (f"; `{page}` says \"{quote}\"." if page else ".")
    if verdict.get("harm") == "not said":
        return f"The plan's pages do not say what the outside system does here" + (f"; `{page}` says \"{quote}\"" if page else "") + f" ({why})."
    if defect.get("unheld"):
        return "The plan's pages were not checked: its session failed twice."
    return ""


def owners_defects(read, held):
    """The defects that are the owner's before any pull request: a grave one still standing whose owner's word is not kept, whatever holding it against
    the plan's pages said (that is advice beside it). Nothing else is theirs: what can wait is an issue, and what belongs in the slice is fixed in it."""
    return [each for each in defects_of(read, carried(held)) if each["grave"] and not each["said"]]


def owners_said(read, held):
    """The owner's defects as `steer.py next` shows them: each with its findings, where holding it goes back to, and what holding it against the plan's
    pages said."""
    return [{"defect": each["defect"], "findings": [{"finding": one["finding"], "place": one["place"], "meets": short(one["meets"], 300), "way": way_back(one)}
                                                    for one in each["findings"]],
             "back to": " and to ".join(dict.fromkeys(way_back(one) for one in each["findings"])), **({"page": page_said(each)} if page_said(each) else {})}
            for each in owners_defects(read, held)]


def sent_to(each):
    """Where the sorting sent a finding, in words: the stage of the plan that has to decide it, research, the fix, or the owner. One whose fixer met a
    gap names the stage that has to decide it, in the fixer's words."""
    if each.get("gap"):
        return (f"a fix, whose fixer found the plan does not decide it: the {each['gap'].get('stage')} stage of the plan has to, and the fixer said what is "
                f"missing: \"{each['gap'].get('missing')}\"")
    if each["goes"] == "planning":
        return f"the {each['stage']} stage of the plan, which has to decide it"
    if each["goes"] == "research":
        return "research, which has to say what the outside system really does"
    if each["goes"] == "the owner":
        return "the owner: a risk to accept, a cost, or shipping with something known"
    if each.get("late"):
        return "a fix in a later pull request: it was walked after this slice's fix rounds, once the plan drawn again had added what it walks"
    if each.get("head"):
        return ("a lead, not tried: the cold read of the delivered head did not run it, and it is tried by whoever takes it" if each.get("lead") else
                "a fix in a later pull request, or a further round the owner asks for: the cold read of the delivered head found it after this slice's fix rounds")
    return "a fix" + (", which did not mend it" if each["goes"] == "the fix" else f" ({each['goes']})")


THE_FIX = "the fix"


def way_back(each):
    """Where holding the slice goes back to, for one finding of a defect: the stage of the plan that has to decide it (the sorting's, or the one its
    fixer's gap named), research, or the fix (`THE_FIX`)."""
    return (f"the {each['gap'].get('stage')} stage" if each.get("gap") else f"the {each['stage']} stage" if each["goes"] == "planning" else
            "research" if each["goes"] == "research" else THE_FIX)


def back_to(defect):
    """Where holding the slice goes back to, for a defect: the stage the sorting named, research, or the fix."""
    ways = []
    for each in defect["findings"]:
        way = way_back(each)
        if way == THE_FIX:
            way = "the fix, a further round (`conduct.py fix SLICE FINDING --command COMMAND --audit`)"
        if way not in ways:
            ways.append(way)
    return " and to ".join(ways)


def fix_read(read):
    """{"fix-read-N:LINE": the finding} of each fix's reader's file the script that conducts keeps in the build's folder (`fix-read-N.jsonl`, N the fix
    step read), beside the readers' files and never among them: the matching was made before any fix. And {"red-R:1": the finding} of each red round
    of the pull request's check `conduct.py red` keeps there (`red-R.jsonl`): found after the matching too, each stands until a fix step holds it."""
    found = {}
    for path in sorted([*read["made"].glob("fix-read-*.jsonl"), *(path for path in read["made"].glob("red-*.jsonl") if builder.RED_ROUND.fullmatch(path.stem))]):
        found.update({f"{path.stem}:{at}": each for at, each in reading.read_findings(path)})
    return found


READ_BY = {"tests": "the tests", "code": "the code", "structure": "the structure", "security": "what the security answers forbid",
           "reliability": "what happens when an outside system fails", "accessibility": "the screens by keyboard alone", "walk": "the criteria on the running product"}


def unread(read):
    """[the words for each read not done]: a reader of the end (a cold reader, the walk, an angle) whose every try ended with no file that holds, and
    nothing kept as `read/NAME.jsonl`, by name and how each try ended, from the end's record (`end-conducted.json`). Met on 2026-12-15: the tests
    reader was ended at its minutes' ceiling on both tries, the slice's tests were read by no one, and only the sessions' cost said it."""
    record = load_json(read["made"] / fixing.END_CONDUCTED) or {}
    tries = {}
    for each in record.get("sessions") or []:
        if isinstance(each, dict) and (each.get("kind") in READ_BY or each.get("kind") == "cold"):
            tries.setdefault(each["name"], []).append(each)
    said = []
    for name, held in tries.items():
        if (read["made"] / fixing.READ / f"{name}.jsonl").is_file() or any((each.get("file") or {}).get("held") for each in held):
            continue
        hows = list(dict.fromkeys(ended_by(each.get("how")) for each in held))
        times = {1: "", 2: " twice"}.get(len(held), f" {len(held)} times")
        what = ("the delivered head, read cold," if name == HEAD_READ else f"the cold reading {name.split('-', 1)[-1]}") if held[0]["kind"] == "cold" else READ_BY[held[0]["kind"]]
        last_said = (held[-1].get("file") or {}).get("said", "")
        said.append(f"{what} {'were' if what in ('the tests', 'the screens by keyboard alone', 'the criteria on the running product') else 'was'} read by no one: "
                    f"its reader ({name}) ended " + (hows[0] + times if len(hows) == 1 else ", then ".join(hows))
                    + (f", and left no file that holds ({short(last_said, 160)})" if last_said else ""))
    return said


def ended_by(how):
    """How a session ended (`sessions.ended`), as the words after "ended"."""
    how = str(how or "")
    return (f"at {how}" if how.endswith("ceiling") else "of itself" if how == "finished" else f"by {how}" if how.startswith("a fault") else how or "in a way not said")


def end_record(read):
    return load_json(read["made"] / end.RECORD)


def check_of(record, name):
    return next((each for each in (record or {}).get("checks", []) if each.get("check") == name), None)


def lane_of(read, machine):
    """The small lane's record where the copy is on its branch, else None."""
    held = load_json(read["made"] / fixing.LANE)
    if not held:
        return None
    here = machine.git("rev-parse", "--abbrev-ref", "HEAD")[1].strip()
    return held if here == held.get("branch") else None


# --- the checks before a pull request is opened, each (yes | no, its line) ------------------------------------------------------

def check_tree(read, machine, kept):
    default = start.default_branch(read, machine)
    if default is None:
        return NO, "no default branch is known here (the remote's, the stack's, `main` or `master`): the pull request goes into it, and it is fetched first"
    branch = machine.git("rev-parse", "--abbrev-ref", "HEAD")[1].strip()
    if branch in (default, "HEAD"):
        return NO, (f"the VM's copy is on {'no branch' if branch == 'HEAD' else default}: a pull request is opened from the build's own branch, never the default "
                    f"(git checkout {read['branch']})")
    loose = builder.not_committed(read, machine, kept)
    if loose:
        return NO, (f"{len(loose)} files are changed and in no commit (the first: {loose[0][3:]}): what a pull request holds is its commits. Each is committed with "
                    "the step it belongs to, through its gate, or removed")
    ahead = machine.git("rev-list", "--count", f"{default}..HEAD")[1].strip()
    if ahead in ("", "0"):
        return NO, f"{branch} holds no commit that {default} does not: there is nothing to open"
    return YES, f"the tree is clean, on {branch}, {ahead} commits on {default}"


def check_clone(read, machine, kept):
    """The stack's install, check and every test on a clean copy of the head, with the register's made-up settings: the integration tests, which the
    audit at each step's commit runs on no change, run here once the slice is done and its findings fixed, and must pass (the owner, 2026-12-17)."""
    unsteady = []

    def again(copy, said):
        unsteady[:] = run_alone(read, machine, kept, copy, said)
        return unsteady

    with builder.settings_given(machine, kept):
        code, said = start.clean_check(read, machine, "HEAD", tests=True, again=again)
    if code != 0:
        return NO, f"{said}: the branch is mended by a fix step, which its gate commits, and this is run again"
    keep_unsteady(read, unsteady)
    return YES, said


UNSTEADY = "unsteady.json"      # in the build's folder: the tests that failed on the clean clone's whole run and passed run again alone
FAILING_LINE = re.compile(r"(?i)\b(?:fail(?:ed|ure)?|error|not ok)\b|[✗×✖]")


def run_alone(read, machine, kept, copy, said):
    """Each test file the whole run says failed (a line of its output that says a failure and names the file, by its path or as a module), run again
    alone in the clean copy by the register's `test-one`, once: [each file] where every one passes alone; [] where one fails alone too, where the output
    names no test file (the stack's runner does not say which), or where `test-one` is not written (met in the owner's build on 0.1.27: two tests ran past
    their 5-second limit under load on the clean clone, and passed run again, three times of three)."""
    if not ((kept["entries"].get(start.TEST_ONE) or {}).get("value") or "").strip():
        return []
    code, listed = machine.git("ls-tree", "-r", "--name-only", "HEAD")
    files = [path for path in listed.splitlines() if builder.among_tests(path)] if code == 0 else []
    failing = [line for line in said.splitlines() if FAILING_LINE.search(line)]

    def named(path):
        forms = (path, str(pathlib.PurePosixPath(path).with_suffix("")).replace("/", "."))
        return any(re.search(r"(?<![\w./-])" + re.escape(form) + r"(?![\w/-])", line) for line in failing for form in forms)
    found = [path for path in files if named(path)]
    if not found:
        return []
    for path in found:
        try:
            command = builder.one_test(read, kept, path, proven=False)
        except (Refused, start.Refused):
            return []
        if machine.vm(command, at=copy)[0] != 0:
            return []
    return found


def keep_unsteady(read, unsteady):
    """The unsteady tests kept in the build's folder, and each named in the notes, once (`notes.md`)."""
    path = read["made"] / UNSTEADY
    if not unsteady:
        path.unlink(missing_ok=True)
        return
    start.write(path, json.dumps({"tests": unsteady, "at": now()}, indent=2) + "\n")
    notes = read["made"] / "notes.md"
    held = notes.read_text(encoding="utf-8") if notes.is_file() else "# Notes\n"
    more = [f"- unsteady test `{test}`: it failed in the clean clone's whole run and passed run again alone; filed as an issue" for test in unsteady
            if f"`{test}`" not in held]
    if more:
        start.write(notes, held.rstrip("\n") + "\n\n" + "\n".join(more) + "\n")


def acts_of(read):
    """How many acts of the conducting session's own its file holds (`steer.py did`), a line each."""
    path = read["made"] / "acts.md"
    return sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("- ")) if path.is_file() else 0


def unsteady_of(read):
    held = load_json(read["made"] / UNSTEADY) or {}
    return [each for each in held.get("tests") or [] if isinstance(each, str)]


def check_register(read, machine, kept):
    steps = kept.get("steps") or {}
    open_ = [number for number, held in steps.items() if not held.get("commit")]
    if not steps:
        return NO, "no step is in the register: nothing is built"
    if open_:
        return NO, f"step {open_[0]} is open and not committed: its gate comes first (`builder.py gate SLICE MESSAGE`)"
    gaps = builder.standing_gaps(kept)
    if gaps:
        row, each = gaps[0]
        return NO, f"{row} waits on a gap that went to the {each['stage']} stage ({each['missing']}): the slice is not whole until it is settled there and built"
    built = reading.built(kept)
    answered = (load_json(read["made"] / fixing.END_CONDUCTED) or {}).get("answer rows left") or {}       # the planner's answers to findings no fixer took
    left = [row["name"] for row in register.criteria(kept) if row["name"] not in built and row["name"] not in answered]
    if left:
        return NO, (f"{len(left)} rows of the register no committed step holds (the first: {left[0]}): each is built in a step of its own, or the register is "
                    "made again where the plan dropped it")
    fixes = sum(1 for held in steps.values() if builder.way_of(held) == "fix")
    return YES, (f"each of the register's {len(register.criteria(kept))} rows is held by a step its gate committed ({len(steps)} steps"
                 + (f", {fixes} of them fixes" if fixes else "") + "), and no gap stands"
                 + (f"; {len(answered)} answers the planner gave findings no fixer took are built by no step, each said in the notes" if answered else ""))


def check_scripts(read, machine, kept):
    record = end_record(read)
    if record is None:
        return NO, f"the end's checks have no record ({start.made_in(read)}/{end.RECORD}): `end.py all SLICE` is run inside the VM, with `--kept KEPT` from the second slice"
    head = machine.git("rev-parse", "HEAD")[1].strip()
    later, reviewed = record.get("after review") or {}, reviewed_at(read)
    if record.get("commit") != head and reviewed and record.get("commit") == reviewed:
        # The principles way's review is done at `reviewed`: a later commit is held by the scans on its head, and the rest is of the review's commit.
        if later.get("commit") != head:
            return NO, (f"the review was done at {reviewed[:7]}, and the scans were not run on the head {head[:7]}: `conduct.py end` runs them, and the "
                        "checks before the pull request, and nothing else")
        grave = [one for each in later.get("checks", []) for one in each.get("findings", []) if one.get("grave")]
        refused = [each["check"] for each in later.get("checks", []) if each.get("refused")]
        if grave or refused:
            return NO, (f"the scans on {head[:7]} refused" if refused else f"the scans on {head[:7]} found {len(grave)} grave ({grave[0]['place']}: {grave[0]['says'][:200]})"
                        ) + ": a secret in a commit is taken out of the branch's history before anything is pushed, and `conduct.py end` run again"
        return YES, (f"`end.py all` at {reviewed[:7]}, where the review was done; the scans again at {head[:7]}: "
                     f"{sum(len(each.get('findings', [])) for each in later.get('checks', []))} findings, none grave")
    if record.get("commit") != head:
        return NO, (f"the end's checks were run at {str(record.get('commit'))[:7]}, and the branch is at {head[:7]}: they are run again on the slice as it stands "
                    "(`end.py all SLICE`), since a fix may have changed what they find")
    ran = {each.get("check") for each in record.get("checks", [])}
    missing = [name for name in end.ORDER if name not in ran]
    refused = [each["check"] for each in record.get("checks", []) if each.get("refused")]
    if missing or refused:
        return NO, (f"the end's record lacks {', '.join(missing)}" if missing else f"the end's {', '.join(refused)} refused") + ": each is put right as it said, and `end.py all SLICE` run again"
    grave = [one for each in record["checks"] for one in each.get("findings", []) if one.get("grave")]
    if grave:
        return NO, (f"{len(grave)} grave findings of the end's scripts stand (the first: {grave[0]['check']}: {grave[0]['place']}: {grave[0]['says'][:200]}): "
                    "a secret or the owner's own data in a commit is taken out of the branch's history, and anything else grave is fixed, before anything is pushed")
    counts = ", ".join(f"{each['check']} {len(each.get('findings', []))}" for each in record["checks"])
    return YES, f"`end.py all` at {head[:7]}: {sum(len(each.get('findings', [])) for each in record['checks'])} findings, none grave ({counts})"


def reviewed_at(read):
    """The commit the principles way's review was done at (the end's record's `reviewed`), or '': after it, a later commit has the checks before the pull
    request alone, and the readers, the fixes, the mutation and the journeys are of that commit (the owner's word for 0.1.29)."""
    if builder.way_of_build(load_json(read["made"] / "conducted.json") or {}) != "principles":
        return ""
    return str((the_end_record(read).get("reviewed") or {}).get("commit") or "")


def journeys_record(read):
    return load_json(read["made"] / end.JOURNEYED)


def check_journeys(read, machine, kept):
    """The journeys run on the head by the end (`end.py journeys`): every one passed, and every row a state shows has its frame. Where the stack picks
    no journey tool, a yes with its reason."""
    if not start.journeys_of(read):
        why = start.not_picked_why(read, "journeys") or ("the slice has no screen" if not start.has_screens(read) else "the stack was drawn before the journeys were asked")
        return YES, f"not run: the stack picks no journey tool ({why})"
    record = journeys_record(read)
    head = machine.git("rev-parse", "HEAD")[1].strip()
    if isinstance(record, dict) and reviewed_at(read) and record.get("commit") == reviewed_at(read):
        head = record["commit"]         # the principles way's review is done at that commit: the journeys are of it, a later commit held by the checks alone
    if not isinstance(record, dict) or record.get("commit") != head:
        return NO, (f"the journeys were not run on the head {head[:7]} ({start.made_in(read)}/{end.JOURNEYED}" + (f" is of {str(record.get('commit'))[:7]}" if isinstance(record, dict) else " is not there")
                    + "): `end.py all SLICE` runs them")
    run = record.get("journeys run") or {}
    failed = [f"{name} ({held.get('file')})" for name, held in run.items() if not held.get("passed")]
    if failed:
        return NO, f"{len(failed)} journeys fail on the head: {', '.join(failed)}. Each is mended by a fix step, and `end.py all SLICE` run again"
    framed = {row for held in run.values() for row, each in (held.get("rows") or {}).items() if each.get("frame")}
    shown = [row["name"] for row in register_rows_shown(kept) if row["name"] not in framed]
    if shown:
        return NO, (f"{len(shown)} rows a state shows have no frame of a journey: " + "; ".join(f"{row}{end.unframed_why(record, row)}" for row in shown[:5])
                    + ". Each is a named step of a journey, its title opening with its row's name and a colon, and `end.py all SLICE` run again")
    return YES, f"{len(run)} journeys passed on {head[:7]}, each with its video and trace, and every row a state shows has its frame"


def register_rows_shown(kept):
    built = reading.built(kept)
    return [row for row in start.register.criteria(kept) if row["shown"] and row["name"] in built]


def left_to_the_whole(kept):
    """The pull request's lines of what each step left to the product whole (`builder.py whole`): the lines no unit test runs, by file, each with its
    why, counted out of the floor of the lines unit tests run (decision 141); [] where none was left."""
    found = [(number, each) for number, held in sorted((kept.get("steps") or {}).items(), key=lambda item: int(item[0]))
             for each in ((held.get("unit lines") or {}).get("whole") or [])]
    if not found:
        return []
    lines = ["", "## Lines left to the product whole", "",
             f"Lines no unit test runs, left out of the floor of the lines unit tests run, each file with why ({sum(each['lines'] for _n, each in found)} lines):", ""]
    return lines + [f"- step {number}: `{each['file']}`, {each['lines']} lines: {each['why']}" for number, each in found]


def where_to_see(read, kept):
    """The pull request's lines, a row each, where to see it: the journey, its step and the moment for a row a state shows; the tests that hold it
    for one no screen shows; then where the videos are. [] where the stack picks no integration client (a build planned before it)."""
    if not start.client_of(read):
        return []
    record = journeys_record(read) or {}
    run = record.get("journeys run") or {}
    seen = {row: (name, held, each) for name, held in run.items() for row, each in (held.get("rows") or {}).items()}
    tests = record.get("not shown") or {}
    lines = ["", "## Each row, where to see it", ""]
    for row in reading.built_rows(kept):
        name = row["name"]
        if name in seen:
            journey, held, each = seen[name]
            lines.append(f"- **{name}**: {journey}, step \"{each['title']}\"" + (f", at about {start.journeys.at_clock(each['at'])}" if each.get("at") is not None else "")
                         + (f" of `{held['video']}`" if held.get("video") else ""))
        elif row["shown"]:
            lines.append(f"- **{name}**: shown at {', '.join(state['state'] for state in row['shown'])}, and no journey kept a step of it")
        else:
            held = tests.get(name) or []
            lines.append(f"- **{name}**: no screen shows it: " + (f"held by {held[0]} (through the product)" + (f" and {', '.join(held[1:])}" if held[1:] else "")
                                                                   if held else "held by no test the end found"))
    if run:
        lines += ["", f"Each journey's video, trace and frames are in the owner's project folder, `{start.made_in(read)}/{end.JOURNEYS}/` (ignored by git, "
                      "never committed), carried out of the VM by the steer before this pull request was opened; the moment is the build's own run's. A "
                      "trace opens at trace.playwright.dev, its steps named as above."]
    elif not start.journeys_of(read):
        lines += ["", "No journey was recorded: the stack picks no journey tool, and each row is held by the tests named."]
    return lines


def check_screens(read, machine, kept):
    record = end_record(read)
    compared, shown = check_of(record, "compare"), check_of(record, "screens")
    if compared is None or shown is None:
        return NO, "the end's record holds no screens and no compare: `end.py all SLICE` is run first"
    if compared.get("refused"):
        return NO, f"the compare of the screens refused: {compared['refused']}. It is put right as it says, and `end.py all SLICE --kept KEPT` run again"
    failed = [one for one in shown.get("findings", []) if "failed to capture" in one.get("says", "")] + list(compared.get("findings", []))
    if failed:
        return NO, (f"{len(failed)} screens fail: " + "; ".join(f"{one['place']}: {one['says'][:200]}" for one in failed[:5])
                    + ". A screen this slice does not touch is put back as it was, and a state that failed to capture is captured, before it is opened")
    if compared.get("looked at") == "nothing":
        return YES, "a first slice: no screens were kept at an earlier merge, so none is shown before and after"
    listed = compared.get("shown to the owner", [])
    return YES, (f"{len(listed)} screens changed that this slice's rows name, shown before and after in the text"
                 + (f" ({', '.join(each['state'] for each in listed)})" if listed else "") + f"; {len(compared.get('new', []))} new")


def check_readers(read, machine, kept):
    files = readers_files(read)
    folder = f"{start.made_in(read)}/{fixing.READ}/"
    walks = [path for path in files if reading.is_walk(path)] + late_walks(read)
    lean = builder.way_of_build(load_json(read["made"] / "conducted.json") or {}) == "principles"      # the principles way's end: a walk among few
    if not files or (not walks and not lean):
        return NO, (f"the readers' files are not kept in {folder}" + ("" if files else "") + (": no walk among them" if files else "")
                    + ": each reader's file is kept there as NAME.jsonl, the walk's among them, with the matching's groups.json")
    groups = read["made"] / fixing.READ / "groups.json"
    if not groups.is_file():
        return NO, f"the matching's groups are not kept ({folder}groups.json): one session puts the readers' findings in groups, checked by `read.py match`"
    names = [name for name, _what in reading.items(read, kept)]
    walked = [step for _path, _at, step in reading.read_walks(walks, names)] if walks else []
    lines, defects = reading.match(groups, files)
    held = sum(1 for step in walked if step["result"] == "holds")
    return YES, (f"{len(files)} readers' files ({', '.join(path.stem for path in files)}); " + (f"the walk: {len(walked)} items, {held} hold" if walks else
                 "no walk, as the principles way's end asks none")
                 + (f" (walked late, after the plan was drawn again: {', '.join(path.stem for path in walks[1:])})" if len(walks) > 1 else "") + "; "
                 f"{len(defects)} defects; {lines[-1]}; {head_said(read, machine)}" + "".join(f"; {each}" for each in unread(read)))


def end_said(read, machine=None):
    """[a line each] of what the end's record says of the cold read of the delivered head and of the grave defects held against the plan's pages,
    for where the build stands (`conduct.py next`, which `steer.py next` prints)."""
    record, said = the_end_record(read), []
    if isinstance(record.get("head read"), dict):
        said.append(head_said(read, machine))
    verdicts, failed = grave_held(read)
    if verdicts:
        said.append(f"{len(verdicts)} grave defects held against the plan's pages: " + ", ".join(
            f"{sum(1 for each in verdicts if each.get('harm') == harm)} {words}" for harm, words in
            (("stopped", "stopped by the outside system, by the page"), ("reaches", "that can happen as claimed"), ("not said", "not said by the pages"))))
    if failed:
        said.append(f"the holding of grave defects against the plan's pages left no file that holds, twice ({len(failed)} times): those defects stay grave")
    return said


def head_said(read, machine=None):
    """The cold read of the delivered head, in words, from the end's record: read and what it found, or not made and why; and, where `machine` is
    given and the branch has moved since it was read or decided (a red round's fix, a further round), that the head as it stands was not."""
    held = the_end_record(read).get("head read")
    if not isinstance(held, dict):
        return "the delivered head was not read cold once more: the end's record says nothing of it (`conduct.py end` reads it after the fix rounds)"
    now = machine.git("rev-parse", "HEAD")[1].strip() if machine is not None else held.get("head")
    if reviewed_at(read) and now != held.get("head"):
        now = held.get("head")      # the principles way's review is done: a later commit is held by the checks before the pull request alone
    if not held.get("made"):
        if now != held.get("head"):
            return (f"the delivered head was not read cold once more: it was decided at {str(held.get('head'))[:7]} ({held.get('why')}), and the branch has "
                    f"moved since to {now[:7]}, which no cold reader read (`conduct.py end` run again decides it again)")
        return f"the delivered head was not read cold once more: {held.get('why')}"
    moved = f"; the branch has moved since to {now[:7]}, by commits no cold reader read" if now != held.get("head") else ""
    where = f"at {str(held.get('head'))[:7]}, after {held.get('changed')} files of the product's code or its tests changed since the cold readers read {str(held.get('readers at'))[:7]}"
    path = read["made"] / fixing.READ / f"{HEAD_READ}.jsonl"
    if not path.is_file():
        return f"the delivered head was to be read cold once more ({where}), and was read by no one (below){moved}"
    found = reading.read_findings(path)
    return (f"the delivered head read cold once more ({HEAD_READ}, {where}): {len(found)} findings, {sum(1 for _at, each in found if each['grave'])} grave, "
            f"{sum(1 for _at, each in found if each['ran'])} run{moved}")


GRAVE_STANDING = "grave-standing.md"        # in the build's folder: the principles way's grave findings still standing, for the pull request to point at


def check_findings(read, machine, kept):
    held = findings_of(read, kept)
    theirs = owners_defects(read, held)
    lean = builder.way_of_build(load_json(read["made"] / "conducted.json") or {}) == "principles"
    if theirs and lean:
        # No flow ends in the owner reading a list and deciding (the owner's rule; met in the 0.1.27 smoke run): each grave finding went to its planner
        # and one fixer; what still stands is counted, kept in a file, and the request is written.
        start.write(read["made"] / GRAVE_STANDING, "# Grave findings still standing\n\n" + "".join(
            f"- {one['finding']}, at {one['place']}: {short(one['meets'], 300)}\n" for each in theirs for one in each["findings"]))
        theirs_count = sum(len(each["findings"]) for each in theirs)
        held = {**held, "standing": [each for each in held["standing"] if not each.get("grave")]}
        prefix = f"{theirs_count} grave findings stand; see {start.made_in(read)}/{GRAVE_STANDING}. "
        theirs = []
    else:
        prefix = ""
    if theirs:
        return NO, (f"{len(theirs)} grave defects stand, each the owner's before any pull request, one at a time: " + "; ".join(
            f"{each['defect']} ({', '.join(one['finding'] + ' at ' + one['place'] for one in each['findings'][:3])})" for each in theirs[:5])
            + ". They say: hold the slice and go back, or ship with it as an issue to be taken next; their word is kept with "
              "`request.py owner SLICE FINDING WORDS`, and the slice goes back where they say so")
    left = {each["finding"] for each in held["standing"] if each.get("left")}
    left |= set((load_json(read["made"] / fixing.END_CONDUCTED) or {}).get("notes") or [])      # the principles way's notes: kept in notes.md, unfixed
    unfixed = [name for name, each in held["sorted"].items() if each["goes"] == "the fix" and name not in held["fixed"] and name not in left
               and name not in {one["finding"] for one in held["gone"]}]
    if unfixed:
        return NO, (f"{len(unfixed)} findings went to the fix and no fix step its gate committed holds them (the first: {unfixed[0]}): "
                    + ("the end is run again (`conduct.py end SLICE --command COMMAND`), which goes on with the fixers" if lean else
                       "`builder.py step SLICE N --fix FINDING ...`, its reproduction red, the fix, green, the gate"))
    ways = {way: sum(1 for each in held["sorted"].values() if each["goes"] == way) for way in fixing.WAYS}
    tried = held["tried"].values()
    return YES, prefix + (f"{len(held['tried'])} leads tried ({sum(1 for each in tried if each['result'] == 'reproduced')} reproduced, "
                 f"{sum(1 for each in tried if each['result'] == 'not reproduced')} not); {len(held['confirmed'])} confirmed: "
                 + ", ".join(f"{way} {count}" for way, count in ways.items()) + f"; {len(held['fixed'])} fixed by steps their gate committed; "
                 f"{len(held['gone'])} gone since the fixes; {len(held['standing'])} still stand, {len(defects_of(read, carried(held)))} defects of them follow-up "
                 "issues, none grave without the owner's word")


def check_plan(read, machine, kept):
    """The plan's documents on the branch exactly as the default branch holds them where the branch last took it in (their merge base), and nothing of
    them uncommitted. A plan drawn again during the build is merged into the default branch and the default branch into the build's, so the documents
    rightly differ from the commit the branch was first made from (met on 2026-12-14: an end that went back to planning was told the branch had
    changed the plan)."""
    if start.state(read, kept).startswith("stale"):
        return NO, "the plan changed after the register was made: a change to the plan is made at the stage whose it is, merged, and the register made again"
    base = merge_base(read, machine)
    if not base:
        return NO, "git could not say where the branch last took in the default branch, so the plan it holds cannot be compared: it is put right in the VM's copy, and this is run again"
    inside = start.relative(read, read["folder"])
    # The branch's plan is the default branch's plus the answers the plan's planner gave during the build (`planner.py`): the documents that differ are
    # those such an answer changes alone, every answer that stood stands as it was, and every new one says the gap it answers (met in the owner's build
    # on 0.1.27: the plan merged again was taken in, and the planner's answers made the check say no).
    gave = gap_answers_only(read, machine, base, inside)
    if gave is not None and not machine.git("status", "--porcelain", "--", inside)[1].strip():
        return YES, (f"the plan is main's plan, and {gave} answers the plan's planner gave during the build, where the branch last took it in "
                     f"({base[:7]})" if gave else f"the plan is as the default branch holds it where the branch last took it in ({base[:7]}): no commit of "
                     "the branch changed a document of it, and the register is drawn from it as it stands")
    if machine.git("diff", "--quiet", base, "HEAD", "--", inside)[0] != 0 or machine.git("status", "--porcelain", "--", inside)[1].strip():
        return NO, (f"the plan's documents on the branch are not as the default branch holds them where the branch last took it in ({base[:7]}), or one is changed and in no commit: a change to the plan "
                    "is made at the stage whose it is, drawn again and merged into the default branch, and the default branch merged into the build's, never "
                    "written in a build; the branch's own change to it is taken back")
    return YES, (f"the plan is as the default branch holds it where the branch last took it in ({base[:7]}): no commit of the branch changed a document of it, "
                 "and the register is drawn from it as it stands")


def merge_base(read, machine):
    """Where the branch last took in the default branch: its own, or the code host's as last fetched where that is newer (met in the owner's build on
    0.1.27: the plan merged again was taken in from `origin/main`, and the VM's own `main` was never moved)."""
    default = start.default_branch(read, machine)
    code, said = machine.git("merge-base", default or "HEAD", "HEAD")
    base = said.strip() if code == 0 else ""
    if default:
        code, there = machine.git("merge-base", f"origin/{default}", "HEAD")
        there = there.strip() if code == 0 else ""
        if there and (not base or machine.git("merge-base", "--is-ancestor", base, there)[0] == 0):
            base = there
    return base


def gap_answers_only(read, machine, base, inside):
    """How many answers the plan's planner gave on the branch since `base`, where the plan differs by those alone; None where it differs otherwise."""
    names = [name for name in machine.git("diff", "--name-only", base, "HEAD", "--", inside)[1].splitlines() if name.strip()]
    if any(not start.ANSWERED.search(name[len(inside) + 1:] if name.startswith(inside + "/") else name) for name in names):
        return None
    gave = 0
    for name in names:
        if not re.search(r"\d+_answers\.md$", name):
            continue
        before = {each["name"]: each["fields"] for each in start.answers.read(machine.git("show", f"{base}:{name}")[1])}
        after = start.answers.read((read["project"] / name).read_text(encoding="utf-8"))
        if any(each["name"] in before and each["fields"] != before[each["name"]] for each in after) or set(before) - {each["name"] for each in after}:
            return None
        new = [each for each in after if each["name"] not in before]
        if any(not each["fields"].get("Gap") for each in new):
            return None
        gave += len(new)
    return gave


def check_holds(read, machine, kept):
    base = merge_base(read, machine)
    if not base:
        return NO, "git could not say where the branch leaves the default branch: it is put right in the VM's copy, and this is run again"
    moved = start.changed(machine, base, "HEAD")
    records = [path for path in moved if path.split("/")[0] == start.BUILDING]
    if records:
        return NO, (f"the build's records are in the branch's commits ({records[0]}): they are copied out and named in the text, never sent with the code. "
                    "They are taken out of the commits")
    code, listed = machine.git("ls-tree", "-r", "--name-only", "HEAD")
    names = listed.splitlines() if code == 0 else []
    flows = [name for name in names if any(pathlib.PurePosixPath(name).match(pattern) for pattern in start.WORKFLOWS)]
    wanting = [what for what, there in (("a README", any("/" not in name and end.README.match(name) for name in names)), ("the workflow", flows),
                                       ("`assumed.md`", "assumed.md" in names)) if not there]
    if wanting:
        return NO, (f"the branch holds no {' and no '.join(wanting)}: a pull request holds the code, its tests, the workflow that runs the checks, the README a stranger "
                    "starts from and `assumed.md` (what each fake answers that no research holds, or that there is none). Each is written and committed in a step")
    tests = sum(1 for path in moved if builder.among_tests(path))
    return YES, (f"{len(moved)} files changed ({tests} among the tests); the README, the workflow ({flows[0]}) and `assumed.md` are there; nothing of {start.BUILDING}/ is in a commit")


def check_lane(read, machine, kept):
    try:
        lines = fixing.request(read, machine, kept)
    except (Refused, start.Refused, builder.Refused) as error:
        return NO, str(error)
    return YES, f"the lane's one commit: {lines[0][2:]}"


SLICE_CHECKS = (("the tree", check_tree), ("a clean clone", check_clone), ("the register", check_register), ("the end's scripts", check_scripts),
                ("the journeys", check_journeys), ("the screens", check_screens), ("the readers", check_readers), ("the findings", check_findings), ("the plan", check_plan), ("what it holds", check_holds))
LANE_CHECKS = (("the tree", check_tree), ("a clean clone", check_clone), ("the lane", check_lane), ("the plan", check_plan), ("what it holds", check_holds))


READY = "ready.json"     # in the build's folder: the checks before the pull request as `ready` last said them, each that says no with whether it is mended


def mendable(read, name, says):
    """Whether a check before the pull request that says no is a builder's to mend in a step of its own (`conduct.py end` starts the mend, its words the
    task): the product's install, check or tests failing on a clean clone; a journey that fails, or a row a state shows with no frame; a screen that
    fails to capture or changed where no row names it; a README, the workflow or `assumed.md` the branch lacks; a grave finding of the end's scripts
    but a secret or the owner's own data in a commit (taken out of history, the owner's). Not: what the scripts that conduct put right themselves (a
    record not of the head, the readers' files, the findings' rounds), the tree, the register and the plan (another stage's or the owner's), a check
    that could not be answered."""
    if says.startswith("cannot be answered"):
        return False
    if name == "a clean clone":
        return True
    if name == "the journeys":
        return not says.startswith("the journeys were not run on the head")
    if name == "the screens":
        return not says.startswith(("the compare of the screens refused", "the end's record holds no screens"))
    if name == "what it holds":
        return says.startswith("the branch holds no")
    if name == "the end's scripts":
        record = end_record(read) or {}
        every = [*record.get("checks", []), *(record.get("after review") or {}).get("checks", [])]
        grave = {each.get("check") for each in every for one in each.get("findings", []) if one.get("grave")}
        return " grave " in f" {says} " and bool(grave) and "scans" not in grave and not any(each.get("refused") for each in every)
    return False


def keep_ready(read, machine, found):
    """What `ready` said, kept in the build's folder (`READY`): the head, and each check with its yes or no, its line and, for a no, whether it is mended."""
    start.write(read["made"] / READY, json.dumps({"at": now(), "head": machine.git("rev-parse", "HEAD")[1].strip(), "checks": [
        {"check": name, "holds": answer != NO, "says": said, **({"mend": mendable(read, name, said)} if answer == NO else {})} for name, answer, said in found]},
        indent=2, ensure_ascii=False) + "\n")


def ready_failed(read):
    """[{check, says, mend}] of each check the last `ready` said no to, from what it kept; [] where it kept nothing."""
    held = load_json(read["made"] / READY) or {}
    return [each for each in held.get("checks") or [] if isinstance(each, dict) and not each.get("holds")]


def one_check(check, read, machine, kept):
    """(yes or no, its line) of one check; one that cannot be answered is a no, with why and what to do."""
    try:
        return check(read, machine, kept)
    except (Refused, start.Refused, builder.Refused) as error:
        return NO, f"cannot be answered: {error}"


def checks(read, machine, kept):
    """[(the check, yes or no, its line)], in order."""
    return [(name, *one_check(check, read, machine, kept)) for name, check in (LANE_CHECKS if lane_of(read, machine) else SLICE_CHECKS)
            if check is not check_journeys or start.journeys_of(read)]      # a build whose stack picks no journey tool is checked as before


def measures(read, kept):
    """The sessions' cost and time and the tests to code, as the build's records hold them (`fix.py kept`): a figure no record holds is not recorded."""
    kept_ = fixing.kept_of(read, kept)
    return {name: kept_[name] for name in ("cost", "time", "tests to code")}


def said_measure(value):
    if isinstance(value, dict) and fixing.NOT_RECORDED in value:
        return f"not recorded: {value[fixing.NOT_RECORDED]}"
    return "; ".join(f"{name} {each}" for name, each in value.items())


def over_two(value):
    """Whether the lines of test are over two to one of code."""
    return isinstance(value, dict) and isinstance(value.get("to one"), (int, float)) and value["to one"] > 2


# --- the text ---------------------------------------------------------------------------------------------------------------

def slice_number(read):
    found = re.search(r"(\d+)$", read["folder"].name)
    return int(found.group(1)) if found else None


def completes(read, kept):
    """The line planning's coming-back reads from a merged pull request: the slice's own criteria the register holds, built."""
    built = reading.built(kept)
    names = [row["name"] for row in register.criteria(kept) if row.get("from") == "the slice" and row["name"] in built]
    number = slice_number(read)
    return f"Completes: slice {number}: {', '.join(names)}" if names and number is not None else ""


def short(words, most=220):
    words = " ".join(str(words).split())
    return words if len(words) <= most else words[:most - 1].rstrip() + "…"


SHOWN = 3        # of one check's findings, in the pull request's text


def text_of_slice(read, machine, kept, found):
    """The pull request's text, drawn from the scripts' lines: a page read in five minutes."""
    title = kept.get("title") or start.plan_.title(read)
    built = reading.built_rows(kept)
    held = findings_of(read, kept)
    record = end_record(read) or {}
    lines = [f"# {title}", ""]
    if completes(read, kept):
        lines += [completes(read, kept), ""]
    lines += ["## What was built", "", f"The register's {len(built)} rows, each held by a test that passed alone on the slice as it stands (`end.py done`):", ""]
    lines += [f"- **{row['name']}**: {short(row['criterion'])}" for row in built]
    asked = planner.counted(kept)
    if any(asked.values()):           # the gaps the plan's planner answered during the build: a count and the file, no list to read
        lines += ["", f"The plan's planner was asked {sum(asked.values())} gaps during the build: {asked['answered'] + asked['decided for the owner']} answered in "
                  f"the plan ({asked['decided for the owner']} of them decided for the owner), {asked['the plan says']} it said already, {asked['unanswered']} unanswered; "
                  f"each answered one is in `{start.relative(read, read['folder'] / planner.RECORD)}`."]
    lines += where_to_see(read, kept)
    lines += left_to_the_whole(kept)
    not_read = unread(read)
    if not_read:
        lines += ["", "## Read by no one", "", "A reader of the end ended on every try with nothing kept, so no session of this build read what it was to read:", ""]
        lines += [f"- {each}" for each in not_read]
    small = [each for each in held["standing"] if is_line(each)]
    defects = sorted(defects_of(read, carried(held)), key=lambda each: not each["grave"])
    if builder.way_of_build(load_json(read["made"] / "conducted.json") or {}) == "principles":
        # The principles way's body holds no list for the owner to read and decide: the grave findings and the notes are counted, each kept in a file.
        grave = [one for each in defects if each["grave"] for one in each["findings"]]
        defects = [each for each in defects if not each["grave"]]
        notes = (load_json(read["made"] / fixing.END_CONDUCTED) or {}).get("notes") or []
        reviewed = reviewed_at(read)
        after = machine.git("rev-list", "--count", f"{reviewed}..HEAD")[1].strip() if reviewed else ""
        if after not in ("", "0"):
            lines += ["", f"The readers' findings, the fixes and the slice's mutation are of {reviewed[:7]}, where the review was done; the {after} commits "
                          "after it were held by the checks before this pull request alone."]
        lines += [""] + ([f"{len(grave)} grave findings stand; see `{start.made_in(read)}/{GRAVE_STANDING}`."] if grave else []) + (
            [f"{len(notes)} findings were not fixed in this slice; see `{start.made_in(read)}/notes.md`."] if notes else [])
    acts = acts_of(read)
    if acts:            # the conducting session's own acts, counted, each in its file (the owner's word for 0.1.31)
        lines += ["", f"The conducting session acted where the scripts had no answer {acts} time{'s' if acts > 1 else ''}, each a line in "
                      f"`{start.made_in(read)}/acts.md`."]
    unsteady = unsteady_of(read)
    if unsteady:
        lines += ["", f"{len(unsteady)} test{'s' if len(unsteady) > 1 else ''} unsteady on the clean clone ({', '.join(unsteady)}), filed as an issue: "
                      "each failed in the whole run and passed run again alone."]
    principled = builder.way_of_build(load_json(read["made"] / "conducted.json") or {}) == "principles"
    if principled:
        # The owner's word for 0.1.29: every defect no fixer took is an issue graded by severity, and the request counts them, with no list of them.
        lines += ["", "## Follow-up issues", "", f"Filed as issues with this pull request, by severity: {BY_GRADE}", ""]
        if planner.placed(read):
            lines += [f"Placed for a later slice by the planner, each an issue labelled with that slice: {LATER}", ""]
        defects = []
    else:
        lines += ["", "## Follow-up issues", "", "Each defect that still stands is an issue of its own, opened with this pull request, to be taken next:", ""]
    for each in defects:            # a grave defect the owner shipped with carries what the check of the plan's pages said of it
        lines.append(f"- {short(each['defect'], 160)}{' (grave)' if each['grave'] else ''}"
                     f"{''.join(dict.fromkeys(labelled(one) for one in each['findings']))}: {placeholder(each['key'])}")
        if each["grave"] and page_said(each):
            lines.append(f"  - {page_said(each)}")
    if not defects and not principled:
        lines.append("- None: each confirmed finding was fixed, each by a test seen failing first, or is a line below.")
    script_found = [(each["check"], one) for each in record.get("checks", []) for one in each.get("findings", [])]
    if script_found:
        # A check's first three, and how many more: the code host takes a text of 65,536 characters at most, and a page of 250 lines of the mutation
        # tool's is read by no one (met on 2026-12-14: the real build's text was refused as too long). Each is in the build's records, `end.json`.
        lines += ["", f"Found by the end's scripts on this commit, and standing ({len(script_found)}, none grave; each is in the build's records, `end.json`):", ""]
        for check in dict.fromkeys(check for check, _one in script_found):
            ones = [one for name, one in script_found if name == check]
            lines += [f"- {check}: {one['place']}: {short(one['says'])}" for one in ones[:SHOWN]]
            lines += [f"- {check}: and {len(ones) - SHOWN} more of the same check"] if len(ones) > SHOWN else []
    mutated = load_json(builder.audit_file(read, "slice")) or {}
    if mutated.get("findings"):         # the principles way's one mutation of the slice's unit tests: questions about the tests, no gate
        asked = mutated["findings"]
        lines += ["", "## Questions about the tests", "", f"The mutation of the slice's unit tests, at {str(mutated.get('commit'))[:7]}: {len(asked)} changes no unit test "
                  "noticed. Each asks whether a test is owed, or the code is right either way (`" + start.relative(read, builder.audit_file(read, "slice")) + "`):", ""]
        lines += [f"- {each['file']}:{each['line']}: {each['change']}, and no unit test noticed: is a test owed?" for each in asked[:SHOWN]]
        lines += [f"- and {len(asked) - SHOWN} more" ] if len(asked) > SHOWN else []
    shown = [name for name, each in held["tried"].items() if each["result"] == "not reproduced"]
    if principled:          # counted, the findings in the build's records (`read/`), never listed
        lines += ["", f"Gone since the fixes: {len(held['gone'])}; leads tried and not reproduced: {len(shown)}; the small ones are issues above."]
    else:
        lines += ["", "## Gone since the fixes", "", "Read before a fix was made, tried again on the product as it stands, and not met again:", ""]
        lines += [f"- {each['finding']}, at {each['place']}: {short(each['meets'])}" for each in held["gone"]] or ["- None."]
        lines += ["", "## True, small and not grave: a line each", ""]
        lines += [f"- {each['finding']}, at {each['place']}: {short(each['meets'])}" for each in small] or ["- None."]
        lines += ["", "## Leads tried and not reproduced", ""]
        lines += [f"- {name}, at {held['found'][name].get('place') or held['found'][name].get('item')}: `{held['tried'][name]['command']}` gave: {short(held['tried'][name]['gave'])}"
                  for name in shown] or ["- None."]
    lines += ["", "## What the fakes assumed", "", "Each reply of a fake that no research holds is listed in `assumed.md`, in this pull request; each is a question for research."]
    compared = check_of(record, "compare") or {}
    pairs, new, naming = compared.get("shown to the owner", []), compared.get("new", []), end.states_named(kept)
    lines += ["", "## Screens, before and after", ""]
    if compared.get("looked at", "nothing") == "nothing":
        lines.append("- A first slice: no screens were kept at an earlier merge.")
    else:
        lines += [f"- {each['state']} (named by {each['named by']}): before `{each['before']}`, after `{each['after']}`" for each in pairs]
        lines += [f"- {each['state']}, new (named by {', '.join(naming.get(each['state'], [])) or 'no row of this slice'}): after `{each['after']}`" for each in new]
        if not pairs and not new:
            lines.append("- None changed that an earlier slice's merge kept, and none is new.")
    lines += ["", "## The checks before it was opened", ""]
    lines += [f"- {answer}: {name}: {said}" for name, answer, said in found]
    measured = measures(read, kept)
    lines += ["", "## Measures", ""]
    lines += [f"- {name}: {said_measure(value)}" for name, value in measured.items()]
    if over_two(measured["tests to code"]):
        lines.append("- the lines of test are over two to one of the lines of code: said here, as the build's rules ask")
    tests = (check_of(record, "tests") or {}).get("measures")
    lines.append(f"- the tests as built (`end.py tests`, the whole in the build's records, `end.json`): {end.tests_short(tests)}" if tests else
                 "- the tests as built: not measured (the end's record holds no `tests` check)")
    states = sorted(end.states_named(kept))
    lines += ["", "## What only you can judge", "",
              f"How each screen looks, and what a screen reader says of it: {', '.join(states) or 'no state of a screen'}. No script reads either.", "", NOT_LINKED]
    return lines


def placeholder(key):
    """What stands in the pull request's text for an issue's link until `open` has opened it."""
    return "{issue:" + key + "}"


def marker(read, key):
    """The last line of an issue's body, by which `open` knows an issue the code host holds already: the slice and the defect's key."""
    return f"{MARKER} {read['folder'].name}/{key}"


def issues_of(read, kept):
    """[{key, title, body}]: one issue for each defect that still stands and is more than a line, the grave ones with the owner's word among them,
    written plainly for whoever takes it next (the owner, 2026-12-14: what can wait for a later pull request is an issue on the code host)."""
    held = findings_of(read, kept)
    title = kept.get("title") or start.plan_.title(read)
    issues = []
    principled = builder.way_of_build(load_json(read["made"] / "conducted.json") or {}) == "principles"
    hidden = {value: name for name, value in (start.made_up_settings(kept) or {}).items() if len(value) >= 8 and start.SECRET_NAME.search(name)}
    later = {each["row"]: each for each in planner.placed(read)}            # what the planner placed for a later slice (0.1.30)
    for defect in defects_of(read, held["standing"] if principled else carried(held)):     # on the principles way the small ones too: no fixer took them
        first = defect["findings"][0]
        page = page_said(defect) if defect["grave"] else ""
        grade = grade_of(defect)
        body = [f"What a person meets: {first['meets']}", "", f"Severity: {grade}." if principled else f"Grave: {'yes' if defect['grave'] else 'no'}.", ""]
        body += [page, ""] if page else []
        body += ["The findings, each where it was found:", ""]
        body += [f"- `{each['finding']}`, at {each['place']}: {short(each['meets'], 400)}" + (" (grave)" if each["grave"] else "") + labelled(each)
                 for each in defect["findings"]]
        body += ["", "Where it was sent: " + "; ".join(dict.fromkeys(sent_to(each) for each in defect["findings"])) + "."]
        if defect["said"]:
            body += ["", f"The owner's word: \"{defect['said']}\""]
        body += ["", f"Found at the end of {read['folder'].name} ({title}), on its branch, and left standing in its pull request.", "", marker(read, defect["key"])]
        text, heading = "\n".join(body) + "\n", named(defect["defect"])
        for value, name in hidden.items():          # a made-up secret setting's value is never filed, whatever a reader quoted
            text, heading = text.replace(value, f"({name}, a made-up value)"), heading.replace(value, f"({name})")
        placed = [later[each["finding"]] for each in defect["findings"] if each["finding"] in later]
        labels = ([LABEL % grade] if principled else []) + [for_slice(each) for each in placed]
        issues.append({"key": defect["key"], "title": heading, "body": text, **({"grade": grade, "label": LABEL % grade} if principled else {}),
                       **({"labels": list(dict.fromkeys(labels)), "later": True} if placed else {})})
    standing = {each["finding"] for each in held["standing"]}
    for row, each in later.items():
        if row in standing:
            continue                # its own defect's issue carries the slice it was placed for
        body = [f"Placed for {each['slice']} by the planner of {read['folder'].name}, during its build ({each.get('from') or 'a gap'}): {each['why']}", "",
                f"What was met: {each['question']}", "", f"Nothing of it is built in {read['folder'].name}: no row, no setting, no screen. It is placed in "
                "the set of slices, by this issue's number, when that slice is planned.", "", marker(read, f"later:{row}")]
        issues.append({"key": f"later:{row}", "title": short(f"For {each['slice']}: {each['question']}", 100), "body": "\n".join(body) + "\n",
                       "labels": [for_slice(each)], "later": True})
    for test in unsteady_of(read):
        body = [f"A test that is not steady: `{test}` failed in the whole run of the tests on a clean clone of the branch, and passed run again alone.", "",
                "Severity: not grave." if principled else "Grave: no.", "",
                "A test that fails under load and passes alone hides a real failure the day it is one: its time limit, its waits or what it shares with "
                "another test are looked at.", "", f"Found at the end of {read['folder'].name} ({title}), by the check of a clean clone before its pull request.",
                "", marker(read, f"unsteady:{test}")]
        issues.append({"key": f"unsteady:{test}", "title": short(f"An unsteady test: {test}", 100), "body": "\n".join(body) + "\n",
                       **({"grade": "not grave", "label": LABEL % "not grave"} if principled else {})})
    return issues


GRADES = ("grave", "not grave", "a line")           # the readers' `grave` and the sorting's `a line`: the grades a finding already has
LABEL = "severity: %s"
BY_GRADE = "{issues by severity}"                   # in the request's text until `open` has filed them


LATER = "{issues placed for later}"                  # in the request's text until `open` has filed them


def for_slice(placed):
    """The label of an issue placed for a later slice: the slice by its name, as the code host takes a label (50 characters at most)."""
    return ("for " + placed["slice"].strip())[:50]


def by_later(issues, made):
    numbers = [made[each["key"]].rstrip("/").rsplit("/", 1)[-1] for each in issues if each.get("later") and each["key"] in made]
    return f"{len(numbers)} (" + ", ".join(f"#{number}" for number in numbers) + ")." if numbers else "none."


def grade_of(defect):
    """A defect's severity, as its findings and their sorting say it: grave where any is, a line where every one went to a line, else not grave."""
    return "grave" if defect["grave"] else "a line" if all(is_line(each) for each in defect["findings"]) else "not grave"


def by_grade(issues, made):
    """The words the request's text holds for the issues filed, by severity: `grave 1 (#4); not grave 2 (#5, #6)`."""
    found = {grade: [made[each["key"]].rstrip("/").rsplit("/", 1)[-1] for each in issues if each.get("grade") == grade and each["key"] in made] for grade in GRADES}
    said = [f"{grade} {len(numbers)} (" + ", ".join(f"#{number}" for number in numbers) + ")" for grade, numbers in found.items() if numbers]
    return ("; ".join(said) + ".") if said else "none: every defect was fixed."


def text_of_lane(read, machine, kept, found):
    lines = fixing.request(read, machine, kept)
    return lines + ["", "## The checks before it was opened", "", *[f"- {answer}: {name}: {said}" for name, answer, said in found], "", NOT_LINKED]


def write_request(read, machine, kept, found):
    """What is to be opened, written in the build's folder: (the text, what it is)."""
    lane = lane_of(read, machine)
    lines = (text_of_lane if lane else text_of_slice)(read, machine, kept, found)
    branch = machine.git("rev-parse", "--abbrev-ref", "HEAD")[1].strip()
    head = machine.git("rev-parse", "HEAD")[1].strip()
    into = start.default_branch(read, machine)
    bundle = read["made"] / BUNDLE
    bundle.unlink(missing_ok=True)
    code, said = machine.git("bundle", "create", str(bundle), branch)
    if code != 0:
        raise Refused(f"the branch's commits could not be made one file (`git bundle create`: {start.last(said)}): it is put right in the VM's copy, and `write` run again")
    what = {"slice": read["folder"].name, "branch": branch, "into": into, "head": head, "title": lines[0][2:], "lane": bool(lane), "written": now(),
            "text": TEXT, "bundle": BUNDLE, "issues": ISSUES}
    start.write(read["made"] / TEXT, "\n".join(lines) + "\n")
    start.write(read["made"] / ISSUES, json.dumps([] if lane else issues_of(read, kept), indent=2, ensure_ascii=False) + "\n")
    start.write(read["made"] / WHAT, json.dumps(what, indent=2, ensure_ascii=False) + "\n")
    return lines, what


# --- the owner's word ------------------------------------------------------------------------------------------------------

def keep_owner(read, kept, finding, words):
    """The owner's word on a finding of a grave defect that stands, kept; it is their word on the whole defect. Nothing else needs it: what can wait is
    an issue, opened with the pull request."""
    held = findings_of(read, kept)
    theirs = {each["finding"]: each for defect in defects_of(read, carried(held)) if defect["grave"] for each in defect["findings"]}
    if finding not in theirs:
        raise Refused(f"{finding} is no finding of a grave defect that stands (" + (", ".join(theirs) or "none stands")
                      + "): the owner's word is kept only for a grave defect still standing, which the script that conducts the end puts to them; "
                        "everything else that stands is an issue, opened with the pull request")
    if not words.strip():
        raise Refused("the owner's words are empty: they are kept as the owner said them")
    path = read["made"] / fixing.READ / OWNER
    with open(path, "a", encoding="utf-8", newline="\n") as kept_:
        kept_.write(json.dumps({"finding": finding, "said": words.strip(), "at": now()}, ensure_ascii=False) + "\n")
    return theirs[finding]


# --- out of the VM, and back ----------------------------------------------------------------------------------------------------

def blob(data):
    """git's hash of a file's bytes, as `git hash-object` gives it."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def vm_listing(read, machine):
    """{a file of the VM's building/SLICE-NAME, by its path inside that folder: git's hash of it}, asked of the VM."""
    folder = start.made_in(read)
    code, names = machine.vm(f"git -c core.quotePath=false ls-files --others -- {folder}", timeout=120)
    code_, hashes = machine.vm(f"git -c core.quotePath=false ls-files --others -- {folder} | git hash-object --no-filters --stdin-paths", timeout=300)
    names, hashes = [line for line in names.splitlines() if line.strip()], [line for line in hashes.splitlines() if line.strip()]
    if code != 0 or code_ != 0 or len(names) != len(hashes) or not names:
        raise Refused(f"the VM could not list its {folder}/ (" + (start.last(names + hashes) if names or hashes else "it holds nothing there") + "): the VM is started, and this is run again")
    return {name[len(folder) + 1:]: each for name, each in zip(names, hashes)}


def held_here(dest, listing):
    """The files of the listing that DEST does not hold as listed: [their paths]."""
    return [name for name, each in listing.items() if not (dest / name).is_file() or blob((dest / name).read_bytes()) != each]


def copy_out(read, machine, dest):
    dest = pathlib.Path(dest).resolve()
    if machine.where() == "inside":
        raise Refused("the build's folder is copied out from the owner's machine, through the VM tool, and this is the VM: it is run there, in the project's folder")
    if dest.exists():
        raise Refused(f"{dest} is there already: the records are copied into a new folder")
    code, name = machine.named()
    if code != 0:
        raise Refused(f"the project's VM is not known here ({name}): it is made and started first")
    listing = vm_listing(read, machine)
    where = (read["project"] / start.made_in(read)).as_posix()
    code, said = machine.tool("cp", f"{name}:{where}", str(dest), timeout=1800)
    if code != 0:
        raise Refused(f"the VM tool could not copy {where} out ({start.last(said)}): the VM is started, and this is run again into a new folder")
    wrong = held_here(dest, listing)
    if wrong:
        raise Refused(f"{len(wrong)} files of the copy are not as the VM holds them (the first: {wrong[0]}): the copy is taken away and made again")
    start.write(dest / OUT, json.dumps({"vm": name, "from": where, "at": now(), "files": listing}, indent=2, ensure_ascii=False) + "\n")
    return listing


def copied(dest):
    """The listing `out` kept, every file found as it was copied; Refused where the folder is no copy of the build's or not whole."""
    dest = pathlib.Path(dest)
    held = load_json(dest / OUT)
    if not isinstance(held, dict) or not isinstance(held.get("files"), dict):
        raise Refused(f"{dest} holds no {OUT}: it is the folder `request.py out SLICE DEST` copied the build's records into")
    wrong = held_here(dest, held["files"])
    if wrong:
        raise Refused(f"{len(wrong)} files of {dest} are not as they were copied out (the first: {wrong[0]}): it is copied out again into a new folder")
    return held


def exclude_building(machine):
    """`building/` kept out of the copy's commits by its own list (never the project's `.gitignore`), as the start does."""
    code, path = machine.git("rev-parse", "--git-path", "info/exclude")
    if code != 0:
        raise Refused(f"git could not say where this copy keeps what it leaves out ({start.last(path)})")
    path = pathlib.Path(path.strip())
    path = path if path.is_absolute() else machine.project / path
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    line = f"/{start.BUILDING}/"
    if line not in text.splitlines():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + ("" if not text or text.endswith("\n") else "\n") + line + "\n", encoding="utf-8", newline="\n")


def lay_back(read, machine, source):
    """The build's folder copied out at the merge, laid back as building/SLICE-NAME in a copy of the merged default branch: (the files laid, the register)."""
    if machine.where() != "inside":
        raise Refused(start.INSIDE_ONLY)
    source = pathlib.Path(source)
    held = copied(source)
    if read["made"].exists():
        raise Refused(f"{start.made_in(read)} is there already: the records are laid back once, in a new copy of the merged default branch")
    try:
        kept = register.parse((source / register.NAME).read_text(encoding="utf-8"), source / register.NAME)
    except OSError:
        raise Refused(f"{source} holds no {register.NAME}: it is the folder `request.py out` copied the build's records into") from None
    last_step = (kept.get("steps") or {}).get(max(kept.get("steps") or {"0": None}, key=int)) or {}
    if last_step.get("commit") and machine.git("cat-file", "-e", f"{last_step['commit']}^{{commit}}")[0] != 0 and (source / BUNDLE).is_file():
        machine.git("bundle", "unbundle", str(source / BUNDLE))         # after a squash merge, the slice's commits are in no branch here: the bundle holds them
    default, last, _way, how = fixing.merged_at(read, machine, kept)
    if start.state(read, kept).startswith("stale"):
        raise Refused("the plan in this copy is not the plan the register was made from: the lane starts from the merged default branch, and a plan changed since is "
                      "built as a slice of its own")
    for name in held["files"]:
        target = read["made"] / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / name, target)
    exclude_building(machine)
    return sorted(held["files"]), kept, default, last, how


# --- on the owner's machine: the code host ------------------------------------------------------------------------------------

def host(machine, gh, *arguments, timeout=300):
    """The code host's own tool asked, on this machine: (how it ended, what it said)."""
    return machine.here([*gh, *arguments], timeout)


def as_json(said, what):
    try:
        return json.loads(said)
    except ValueError:
        raise Refused(f"the code host's answer to {what} could not be read ({start.last(said)}): its tool is signed in and answering, and this is run again") from None


def reaches(machine, gh):
    """Whether the code host is reached from here: its own tool is signed in here (`gh auth status`)."""
    code, said = host(machine, gh, "auth", "status", timeout=120)
    return code == 0 and SIGNED in said


def vm_reaches(machine):
    """Asked from the owner's machine: whether the project's VM reaches the code host, its own `gh` signed in there."""
    code, said = machine.vm(shlex.join([*VM_GH, "auth", "status"]), timeout=120)
    return code == 0 and SIGNED in said


def records_at(read, machine, gh, what, dest):
    """Where `what` keeps the pull request's records, and Refused where it is not run where it can be: the build's own folder inside the VM where the VM
    reaches the code host (no DEST), DEST on the owner's machine."""
    if machine.where() == "inside":
        if dest is not None:
            raise Refused(f"inside the VM, {what} keeps its records in the build's own folder, {start.made_in(read)}: it is given no DEST, which is the owner's machine's where the VM does not reach the code host")
        if not reaches(machine, gh):
            raise Refused(f"{what} needs the code host, and this VM does not reach it (`gh auth status` says no here): it is done from the owner's machine, "
                          "with DEST, the folder `request.py out SLICE DEST` copied the records into")
        return read["made"]
    if dest is None:
        raise Refused(f"on the owner's machine, {what} is given DEST, the folder `request.py out SLICE DEST` copied the build's records into")
    return pathlib.Path(dest).resolve()


def outside_only(machine, what):
    if machine.where() == "inside":
        raise Refused(f"{what} is done from the owner's machine, where the code host is signed in, and never in the VM: it is run there, in the project's folder")


def opened_of(dest):
    held = load_json(pathlib.Path(dest) / OPENED)
    if not held or not held.get("url"):
        raise Refused(f"{dest} holds no {OPENED}: the pull request is opened first, with `request.py open SLICE DEST`")
    return held


def open_request(read, machine, dest, gh):
    dest = records_at(read, machine, gh, "a pull request", dest)
    inside = machine.where() == "inside"
    if not inside:
        copied(dest)
    what = load_json(dest / WHAT)
    if not what or not (dest / TEXT).is_file() or not (inside or (dest / BUNDLE).is_file()):
        raise Refused(f"{dest} holds no {WHAT}, {TEXT} or {BUNDLE}: `request.py write SLICE` is run in the VM" + ("" if inside else ", and the folder copied out again"))
    branch, head = what["branch"], what["head"]
    for arguments, words in () if inside else ((("bundle", "verify", str(dest / BUNDLE)), "the bundle of the VM's commits does not hold"),
                             (("fetch", "-q", str(dest / BUNDLE), f"refs/heads/{branch}:refs/heads/{branch}"), "the VM's commits could not be fetched here")):
        code, said = machine.git(*arguments)
        if code != 0:
            raise Refused(f"{words} ({start.last(said)}): " + ("this folder's own branch of that name went another way, and is looked at before anything is sent"
                                                                  if arguments[0] == "fetch" else "it is written again in the VM and copied out again"))
    if machine.git("rev-parse", f"refs/heads/{branch}")[1].strip() != head:
        raise Refused(f"{branch} here is not at {head[:7]}, the head `write` named: `write` is run again in the VM, and the folder copied out again")
    code, said = machine.git("push", "-q", "origin", f"refs/heads/{branch}:refs/heads/{branch}")
    if code != 0:
        raise Refused(f"the branch could not be sent to the remote ({start.last(said)}): the remote is reached from here, and this is run again")
    made = open_issues(machine, dest, gh)
    body = (dest / TEXT).read_text(encoding="utf-8").replace(NOT_LINKED, IN_THE_VM.format(folder=start.made_in(read)) if inside else RECORDS.format(dest=dest.as_posix()))
    for key, url in made.items():
        body = body.replace(placeholder(key), url)
    body = body.replace(BY_GRADE, by_grade(load_json(dest / ISSUES) or [], made)).replace(LATER, by_later(load_json(dest / ISSUES) or [], made))
    start.write(dest / "body.md", body)
    code, said = host(machine, gh, "pr", "list", "--head", branch, "--state", "open", "--json", "number,url")
    if code != 0:
        raise Refused(f"the code host could not say whether {branch} has a pull request open ({start.last(said)}): its tool is signed in here, and this is run again")
    listed = as_json(said, "which pull request the branch has")
    if listed:
        code, said = host(machine, gh, "pr", "edit", branch, "--title", what["title"], "--body-file", str(dest / "body.md"))
        url = listed[0].get("url", "")
    else:
        code, said = host(machine, gh, "pr", "create", "--base", what["into"], "--head", branch, "--title", what["title"], "--body-file", str(dest / "body.md"))
        url = start.last(said)
    if code != 0:
        raise Refused(f"the code host did not take the pull request ({start.last(said)}): the branch {branch} is on the remote, and this is run again")
    held = {"url": url, "branch": branch, "into": what["into"], "head": head, "at": now(), "again": bool(listed), "issues": made}
    start.write(dest / OPENED, json.dumps(held, indent=2) + "\n")
    return held


def open_issues(machine, dest, gh):
    """{an issue's key: its link}: each issue `write` set down (`issues.json`) opened on the code host, but one an earlier `open` opened already
    (`opened.json` keeps each), so that `open` run again opens none twice. Each one opened is kept at once; Refused at the first the code host does not
    take, those before it kept. One the code host holds open already, its body ending in the same marker line (`kd-defect: SLICE/KEY`), is taken as it is
    and not opened again."""
    issues = load_json(dest / ISSUES) or []
    earlier = load_json(dest / OPENED) or {}
    made = dict(earlier.get("issues") or {})
    held, labelled_ = None, set()
    for number, each in enumerate(issues, 1):
        if each["key"] in made:
            continue
        if held is None:
            code, said = host(machine, gh, "issue", "list", "--state", "open", "--limit", "200", "--json", "number,url,body")
            if code != 0:
                raise Refused(f"the code host could not list its open issues ({start.last(said)}): no issue is opened before it is known which it holds; its tool is "
                              "signed in here, and `open` is run again")
            held = as_json(said, "which issues are open")
        line = next((one for one in each["body"].splitlines() if one.startswith(MARKER)), None)
        there = next((one.get("url", "") for one in held if line and line in str(one.get("body", "")).splitlines()), "")
        if there:
            made[each["key"]] = there
            start.write(dest / OPENED, json.dumps({**earlier, "issues": made}, indent=2) + "\n")
            continue
        path = dest / f"issue-{number}.md"
        start.write(path, each["body"])
        labels = each.get("labels") or ([each["label"]] if each.get("label") else [])
        for label in labels:
            if label not in labelled_:
                # A label not there yet is made, never a failure (`--force` makes it, or leaves the one there as it is said).
                host(machine, gh, "label", "create", label, "--force", "--description",
                     "the later slice it is placed for" if label.startswith("for ") else "how grave a defect left standing is, as its finding says")
                labelled_.add(label)
        code, said = host(machine, gh, "issue", "create", "--title", each["title"], "--body-file", str(path), *[part for label in labels for part in ("--label", label)])
        if code != 0:
            raise Refused(f"the code host did not take the issue {each['key']} (\"{each['title']}\": {start.last(said)}): no pull request is opened yet; "
                          f"{len(made)} issues opened before it are kept in {OPENED}, and `open` is run again, which opens none of them twice")
        made[each["key"]] = start.last(said)
        start.write(dest / OPENED, json.dumps({**earlier, "issues": made}, indent=2) + "\n")
    return made


def weakened(read, machine, kept, base, step=None):
    """What a red check's fixer did, between the commit it was handed (`base`) and the project as it stands, that weakens a test or a check, read by the
    gate's own functions: {deleted, asserting less, loosened}, each a list of lines. Where `step` (its number) is a fix of the code host's red, the
    workflow's lines it changed are let through as its gate lets them (`builder.workflow_mended`)."""
    now = builder.tree(read, machine)
    moved = start.changed(machine, base, now)
    found = builder.loosened(read, machine, kept, base, now, moved)
    if step is not None:
        found = builder.workflow_mended(read, kept, step, (kept.get("steps") or {}).get(step) or {}, found)
    return {"deleted": fixing.deleted(read, machine, kept, base, moved), "asserting less": builder.asserting_less(read, machine, kept, {"base": base}, moved),
            "loosened": builder.said_loosened(kept, found)}


BLOCKED = re.compile(r"\b403\b|Forbidden|blocked|denied", re.I)          # the log's site refused this machine: the log may well be there
MISSING = re.compile(r"\b404\b|BlobNotFound|Not Found|no logs?\b", re.I)    # the code host keeps no log for the job
STEP_RAN = ("success", "failure", "timed_out")          # a step's conclusion that says it ran; a step never begun has none, or `skipped`


def ids_of(check):
    """(the run, the job) a check's link names, each None where it names none."""
    link = check.get("link", "")
    job, run = re.search(r"/job/(\d+)", link), re.search(r"/runs/(\d+)", link)
    return (run.group(1) if run else None), (job.group(1) if job else None)


def steps_ran(machine, gh, check):
    """Whether any step of a check's job ran, asked of the code host (`gh api .../actions/jobs/JOB`, its `steps`): False where none did (met on
    2026-12-15: a job cancelled after fifteen minutes with no step run and no log), None where the code host could not say."""
    _run, job = ids_of(check)
    if not job:
        return None
    code, said = host(machine, gh, "api", f"repos/{{owner}}/{{repo}}/actions/jobs/{job}", timeout=120)
    try:
        steps = json.loads(said).get("steps") if code == 0 else None
    except (ValueError, AttributeError):
        steps = None
    if not isinstance(steps, list):
        return None
    return any(isinstance(step, dict) and step.get("conclusion") in STEP_RAN for step in steps)


def failing_lines(machine, gh, check):
    """What a failed check printed, as the code host keeps it, for the fixer; where nothing could be fetched, a line that says so plainly, and whether
    the log's site refused this machine (it may well be there) or the code host keeps none."""
    link = check.get("link", "")
    run, job = ids_of(check)
    if not job and not run:
        return f"NO LINES COULD BE FETCHED: the code host gives no run for this check ({link or 'no link'})"
    code, said = host(machine, gh, "run", "view", *(("--job", job) if job else (run,)), "--log-failed", timeout=600)
    if code == 0 and said.strip():
        return said
    last_ = start.last(said) if said.strip() else "nothing was answered"
    if BLOCKED.search(said):
        return (f"NO LINES COULD BE FETCHED: the site the code host keeps its logs at refused this machine ({last_}). The log is likely there, and is read "
                f"on the code host ({link}); the site is one this VM may not reach (`steer.py preflight` lists the sites it allows)")
    if MISSING.search(said):
        return f"NO LINES COULD BE FETCHED: the code host keeps no log for this job ({last_}): {link}"
    return f"NO LINES COULD BE FETCHED ({last_}): {link}"


NEVER_RAN = "cancelled with no step run; that is the code host's or the workflow's, not the code's"
REASON_MOST = 300               # characters of the code host's own reason for a check that never ran, in a line said


def host_says(machine, gh, check):
    """The code host's own reason for a check that never ran: its annotations' messages (`gh api .../check-runs/JOB/annotations`; a check run's id
    is its job's), joined and cut to `REASON_MOST`, or '' where none can be fetched. Met on 2026-12-15: "The job was not acquired by Runner of type
    hosted even after multiple attempts", and a notice that macOS arm64 runners were short."""
    _run, job = ids_of(check)
    if not job:
        return ""
    code, said = host(machine, gh, "api", f"repos/{{owner}}/{{repo}}/check-runs/{job}/annotations", timeout=120)
    try:
        held = json.loads(said) if code == 0 else []
    except ValueError:
        held = []
    words = "; ".join(dict.fromkeys(" ".join(str(each.get("message", "")).split()) for each in held if isinstance(each, dict) and each.get("message")))
    return short(words.rstrip(". "), REASON_MOST) if words else ""


def why_never(reasons, name):
    """The code host's own words for a check that never ran, as a clause, or none."""
    return f"; the code host says: {reasons[name]}" if reasons.get(name) else ""


def watched_lines(dest):
    path = pathlib.Path(dest) / WATCHED
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()] if path.is_file() else []


def watch(read, machine, dest, gh, minutes=MINUTES):
    """(green or not, the lines said): the checks waited on to a settled result."""
    dest = records_at(read, machine, gh, "watching the checks", dest)
    held = opened_of(dest)
    branch, head = held["branch"], held["head"]
    until, rerun, before_rerun, told, reasons = time.monotonic() + minutes * 60, [], set(), [], {}
    while True:
        code, said = host(machine, gh, "pr", "checks", branch, "--json", "name,bucket,link")
        if code != 0 and "no checks reported" in said:
            checks_ = []
        else:
            checks_ = as_json(said, "the pull request's checks")
        settled = bool(checks_) and all(each.get("bucket") in SETTLED for each in checks_)
        if settled and rerun and any(each.get("link", "") in before_rerun for each in checks_):
            settled = False         # the code host still shows the jobs that were run again: their new jobs have not begun
        if settled and not rerun:
            failed = [each for each in checks_ if each["bucket"] in ("fail", "cancel")]
            if failed and all(steps_ran(machine, gh, each) is False for each in failed):
                # A check that never ran says nothing of the code: it is run again once, and watched again; no round is counted.
                runs = list(dict.fromkeys(run for run, _job in map(ids_of, failed) if run))
                for run in runs:
                    host(machine, gh, "run", "rerun", run, "--failed", timeout=120)
                rerun, before_rerun = [each.get("name", "") for each in failed], {each.get("link", "") for each in failed}
                reasons = {each.get("name", ""): host_says(machine, gh, each) for each in failed}
                told.append(f"{', '.join(rerun)} never ran on {head[:7]} ({NEVER_RAN}"
                            + "".join(why_never(reasons, name) for name in rerun) + "): run again once on the code host (`gh run rerun "
                            f"{' '.join(runs) or 'RUN'} --failed`), and watched again")
                until = time.monotonic() + minutes * 60
                sleep(PAUSE)
                continue
        if settled or time.monotonic() >= until:
            break
        sleep(PAUSE)
    before = watched_lines(dest)
    red_heads = list(dict.fromkeys(each["head"] for each in before if each["result"] == "red"))
    line = {"at": now(), "head": head, "checks": [{"name": each.get("name", ""), "bucket": each.get("bucket", ""), "link": each.get("link", "")} for each in checks_],
            **({"run again": rerun} if rerun else {})}
    failed = [each for each in checks_ if each.get("bucket") in ("fail", "cancel")]
    never = [each for each in failed if rerun and steps_ran(machine, gh, each) is False] if settled else []
    if never and len(never) == len(failed):
        line["result"] = "never ran"
        reasons = {each.get("name", ""): host_says(machine, gh, each) or reasons.get(each.get("name", ""), "") for each in never}
        line["the code host says"] = {name: words for name, words in reasons.items() if words}
        said = [*told, *(f"The check {each.get('name')} never ran on the code host twice: {NEVER_RAN}{why_never(reasons, each.get('name', ''))}. "
                         "No fixer is started and no round is counted; it is the owner's to look at on the code host (the workflow's runner, the "
                         "account's minutes)" for each in never)]
    elif not checks_:
        line["result"] = "none"
        said = [f"No check ran on {head[:7]}: no result is never green. The workflow is looked at (it runs on a pull request), and `watch` run again"]
    elif not settled:
        line["result"] = "not settled"
        running = [each.get("name", "") for each in checks_ if each.get("bucket") not in SETTLED]
        said = [f"{len(running)} checks still running on {head[:7]} after {minutes} minutes ({', '.join(running)}): not settled, and not green. `watch` is run again"]
    elif all(each["bucket"] in ("pass", "skipping") for each in checks_) and any(each["bucket"] == "pass" for each in checks_):
        line["result"] = "green"
        said = [f"Green on {head[:7]}: " + ", ".join(f"{each.get('name')} {SETTLED[each['bucket']]}" for each in checks_) + ". Merging is the owner's"]
    else:
        line["result"] = "red"
        # The rounds fixed so far travel with the build's records (`conduct.py red` keeps each as `red-R.jsonl` in the build's folder, which `out`
        # copies): a round watched in a new folder is counted after them, not as the first again.
        fixed = [int(found.group(1)) for path in dest.glob("red-*.jsonl") for found in [re.fullmatch(r"red-([1-9]\d*)\.jsonl", path.name)] if found]
        number = red_heads.index(head) + 1 if head in red_heads else max([len(red_heads), *fixed]) + 1
        path = dest / f"red-{number}.txt"
        start.write(path, "".join(f"## {each.get('name')} ({SETTLED[each['bucket']]})\n\n"
                                  + (f"It never ran: {NEVER_RAN}. Nothing in the code is to be mended for it." if steps_ran(machine, gh, each) is False
                                     else failing_lines(machine, gh, each).rstrip()) + "\n\n" for each in failed))
        line.update(round=number, failing=path.name)
        said = [f"Red on {head[:7]}, round {number} of {ROUNDS}: " + ", ".join(f"{each.get('name')} {SETTLED[each['bucket']]}" for each in failed) + f". Its failing lines are kept in {path}"]
        said.append(f"{ROUNDS} rounds were red: it is the owner's now, with the failing lines of each round (red-1.txt to red-{ROUNDS}.txt), and no further fixer is started"
                    if number >= ROUNDS else
                    f"They go to one fresh fixer in the VM, told no test is weakened: `conduct.py red SLICE --command COMMAND` there, which reads {path.name} where "
                    f"it is kept (a fix step, its gate, the audit, and what it weakens said); then `write`, `open` and `watch` again in the VM"
                    if machine.where() == "inside" else
                    f"They go to one fresh fixer in the VM, told no test is weakened: {path.name} copied into the VM with the VM tool, then there "
                    f"`conduct.py red SLICE PATH/{path.name} --command COMMAND` (a fix step, its gate, the audit, and what it weakens said); then `write` "
                    "in the VM, `out` to a new folder, `open` and `watch` here")
    with open(dest / WATCHED, "a", encoding="utf-8", newline="\n") as kept:
        kept.write(json.dumps(line, ensure_ascii=False) + "\n")
    return line["result"] == "green", (said if line["result"] == "never ran" else [*told, *said])


def fetch_comments(read, machine, dest, gh):
    dest = records_at(read, machine, gh, "an outside reviewer's comments", dest)
    held = opened_of(dest)
    code, said = host(machine, gh, "pr", "view", held["branch"], "--json", "number,author,comments,reviews")
    if code != 0:
        raise Refused(f"the code host could not show the pull request ({start.last(said)}): its tool is signed in here, and this is run again")
    view = as_json(said, "the pull request")
    code, said = host(machine, gh, "api", f"repos/{{owner}}/{{repo}}/pulls/{view.get('number')}/comments")
    on_lines = as_json(said, "the comments on its lines") if code == 0 else []
    author = ((view.get("author") or {}).get("login") or "")
    found = []
    for kind, items in (("said", view.get("comments") or []), ("review", view.get("reviews") or []), ("line", on_lines or [])):
        for each in items:
            by = ((each.get("author") or each.get("user") or {}).get("login") or "")
            says = (each.get("body") or "").strip()
            if not says or by == author:
                continue
            place = f"{each['path']}:{each.get('line') or each.get('original_line') or ''}".rstrip(":") if each.get("path") else ""
            found.append({"comment": f"{kind}-{each.get('id') or len(found) + 1}", "by": by, "place": place, "says": says})
    start.write(dest / COMMENTS, "".join(json.dumps(each, ensure_ascii=False) + "\n" for each in found))
    return found


def read_comments(path):
    seen = {}

    def wrong(held, at):
        if not held["comment"].strip() or not held["says"].strip():
            return "\"comment\" or \"says\" is empty"
        if held["comment"] in seen:
            return f"\"{held['comment']}\" was named already, at line {seen[held['comment']]}"
        seen[held["comment"]] = at
        return ""
    return {each["comment"]: each for _at, each in reading.lines_of(path, COMMENT, wrong)}


def read_verdicts(path, comments):
    """[(line, the verdict)] of a file of verdicts, against the comments; Refused where a line is not so, or a comment is left without one."""
    seen = {}

    def wrong(held, at):
        if held["comment"] not in comments:
            return f"\"{held['comment']}\" names no comment of those given"
        if held["comment"] in seen:
            return f"\"{held['comment']}\" was given a verdict already, at line {seen[held['comment']]}: a comment is given one"
        if held["verdict"] not in VERDICTS:
            return f"\"verdict\" is \"{held['verdict']}\", and it is one of " + ", ".join(f'"{each}"' for each in VERDICTS)
        if not held["why"].strip():
            return "\"why\" is empty: a verdict says what in the code or the plan shows it, and a decline's reason is one that can be checked"
        seen[held["comment"]] = at
        return ""

    found = reading.lines_of(path, VERDICT, wrong)
    left = [name for name in comments if name not in seen]
    if left:
        raise Refused(f"{path} leaves {len(left)} comments without a verdict: " + "; ".join(left[:20]) + ": each is given one, against the code as it stands")
    return found


def said_verdicts(found):
    counts = {way: sum(1 for _at, each in found if each["verdict"] == way) for way in VERDICTS}
    return ([f"{len(found)} comments given a verdict: " + ", ".join(f"{way} {count}" for way, count in counts.items()) + "."]
            + [f"- {each['comment']}: {each['verdict']}: {short(each['why'])}" for _at, each in found]
            + (["A fix from a comment goes the way of any fix: a fix step, its gate, read once, before the comment is answered fixed."] if counts["fix"] else []))


def merged(read, machine, dest, gh, destroying):
    """Once the owner has merged the pull request: what the coming-back is due to mark, and the VM destroyed where its commits and records are out."""
    outside_only(machine, "what follows a merge")
    dest = pathlib.Path(dest).resolve()
    inside = vm_reaches(machine)
    if inside and not dest.exists():
        copy_out(read, machine, dest)
    held = opened_of(dest)
    asked = ("pr", "view", held["branch"], "--json", "state,mergedAt,url")
    code, said = machine.vm(shlex.join([*VM_GH, *asked]), timeout=300) if inside else host(machine, gh, *asked)
    if code != 0:
        raise Refused(f"the code host could not show the pull request ({start.last(said)}): its tool is signed in here, and this is run again")
    view = as_json(said, "the pull request")
    if view.get("state") != "MERGED":
        raise Refused(f"the pull request is {str(view.get('state', 'not known')).lower()}, not merged: merging is the owner's, and nothing follows it before")
    lines = []
    text = (dest / TEXT).read_text(encoding="utf-8") if (dest / TEXT).is_file() else ""
    named = re.search(r"^Completes:\s*slice\s*\d+\s*:\s*(.+)$", text, re.M)
    names = [each.strip() for each in named.group(1).split(",")] if named else []
    planned = [row["name"] for row in start.rows(read)[0] if row["from"] == "the slice"]
    left = [name for name in planned if name not in names]
    lines.append(("It names every criterion of the slice: planning's coming-back is due, and marks slice " + str(slice_number(read)) + " built" if names and not left else
                  f"It names {len(names)} of the slice's {len(planned)} criteria: the slice is not built yet, and planning's coming-back marks nothing for it"
                  + (f"; still to come: {', '.join(left)}" if left else "")) + " (the startup report reads the merged pull request's `Completes:` line)")
    start.write(dest / MERGED, json.dumps({"url": held["url"], "merged at": view.get("mergedAt", ""), "named": names, "at": now()}, indent=2) + "\n")
    code, name = machine.named()
    if code != 0:
        raise Refused(f"the project's VM is not known here ({name}): nothing is destroyed")
    code, heads = machine.vm("git for-each-ref '--format=%(objectname)' refs/heads", timeout=120)
    if code != 0 or not heads.strip():
        raise Refused(f"the VM could not say which commits its copy holds ({start.last(heads)}): nothing is destroyed. The VM is started, and this is run again")
    if inside:          # the commits were sent from the VM: each branch's head is held on the code host, as the VM's copy fetches it
        code, said = machine.vm("git fetch -q origin && for s in $(git for-each-ref '--format=%(objectname)' refs/heads); do "
                                "[ -n \"$(git branch -r --contains \"$s\")\" ] || echo \"$s\"; done", timeout=600)
        if code != 0:
            raise Refused(f"the VM could not say which of its commits the code host holds ({start.last(said)}): nothing is destroyed. This is run again")
        missing = said.split()
    else:
        missing = [sha for sha in heads.split() if machine.git("cat-file", "-e", f"{sha}^{{commit}}")[0] != 0]
    if missing:
        raise Refused(f"{len(missing)} commits of the VM's copy are not held " + ("on the code host" if inside else "here") + f" (the first: {missing[0][:7]}): "
                      "nothing is destroyed. They are " + ("sent first (`write` and `open` in the VM)" if inside else
                                                         "written, copied out and fetched first (`write` in the VM, then `out` and `open` here)"))
    listing = vm_listing(read, machine)
    out_held = copied(dest)["files"]
    wrong = sorted(set(listing) ^ set(out_held)) + [path for path in listing if path in out_held and listing[path] != out_held[path]]
    if wrong:
        raise Refused(f"{len(wrong)} files of the VM's {start.made_in(read)}/ are not in {dest} as the VM holds them (the first: {wrong[0]}): nothing is destroyed. "
                      "They are copied out again into a new folder (`request.py out SLICE NEW`), and `merged` given that one")
    code, said = destroying(name)
    if code != 0:
        raise Refused(f"the VM tool could not destroy {name} ({start.last(said)}): it is destroyed by hand with the VM tool")
    lines.append(f"The VM {name} is destroyed: each of its {len(heads.split())} branches' commits is held " + ("on the code host" if inside else "here")
                 + f", and each of its {len(listing)} records is in {dest}.")
    return lines


# --- the commands ---------------------------------------------------------------------------------------------------------------

def say_checks(found, out):
    for name, answer, said in found:
        print(f"- {'NO' if answer == NO else answer}: {name}: {said}", file=out)


def main(arguments, out=sys.stdout, machine=None, gh=GH, destroying=None):
    shapes = {"ready": 2, "write": 2, "owner": 4, "back": 3, "out": 3, "open": (2, 3), "comments": (2, 3), "merged": 3, "verdicts": 3}
    if not arguments or arguments[0] not in (*shapes, "watch"):
        print(__doc__, file=out)
        return 2
    command, rest = arguments[0], list(arguments[1:])
    minutes = MINUTES
    if command == "watch":
        if "--minutes" in rest:
            at = rest.index("--minutes")
            try:
                minutes = float(rest[at + 1])
            except (IndexError, ValueError):
                print(__doc__, file=out)
                return 2
            del rest[at:at + 2]
        if len(rest) not in (1, 2):
            print(__doc__, file=out)
            return 2
    elif len(arguments) not in (shapes[command] if isinstance(shapes[command], tuple) else (shapes[command],)):
        print(__doc__, file=out)
        return 2
    try:
        if command == "verdicts":
            print("\n".join(said_verdicts(read_verdicts(rest[0], read_comments(rest[1])))), file=out)
            return 0
        read = reading.loaded(rest[0])
        machine = machine or start.Machine(read["project"])
        if command in ("ready", "write", "owner"):
            if machine.where() != "inside":
                raise Refused(start.INSIDE_ONLY)
            kept = reading.register_of(read)
            machine.environ = {**machine.environ, builder.REGISTER_AT: str(read["register"])}
            if command == "owner":
                each = keep_owner(read, kept, rest[1], rest[2])
                print(f"The owner's word on {rest[1]} is kept ({start.made_in(read)}/{fixing.READ}/{OWNER}); it goes in its defect's issue, opened with the pull request "
                      f"({each['place']}).", file=out)
                return 0
            found = checks(read, machine, kept)
            say_checks(found, out)
            failing = [name for name, answer, _said in found if answer == NO]
            if command == "ready":
                keep_ready(read, machine, found)
                for name, value in measures(read, kept).items():
                    print(f"- measure: {name}: {said_measure(value)}", file=out)
                print(f"{len(found) - len(failing)} of {len(found)} hold." + (" `write` makes what is to be opened." if not failing else ""), file=out)
                return 1 if failing else 0
            if failing:
                raise Refused(f"{len(failing)} checks say no ({', '.join(failing)}): each is put right as it says, and `write` run again")
            lines, what = write_request(read, machine, kept, found)
            print(f"Written in {start.made_in(read)}: {TEXT} ({len(lines)} lines), {WHAT} and {BUNDLE} ({what['branch']} at {what['head'][:7]}, into {what['into']}). "
                  "Next, on the owner's machine: `request.py out SLICE DEST`, then `request.py open SLICE DEST`.", file=out)
            return 0
        if command == "back":
            laid, kept, default, last, how = lay_back(read, machine, rest[1])
            print(f"{start.made_in(read)} is laid back from {rest[1]}: {len(laid)} files, the register with {len(kept.get('steps') or {})} steps, the last ({last[:7]}) held "
                  f"by {default}: {how}; kept out of the commits. Next: `fix.py lane SLICE NAME FINDING ...`.", file=out)
            return 0
        if command == "out":
            listing = copy_out(read, machine, rest[1])
            print(f"{len(listing)} files of the VM's {start.made_in(read)}/ are in {rest[1]}, each as the VM holds it ({OUT}). Next: `request.py open SLICE {rest[1]}`.", file=out)
            return 0
        given = rest[1] if len(rest) > 1 else None
        if command == "open":
            held = open_request(read, machine, given, gh)
            print(f"{'Brought up to date' if held['again'] else 'Opened'}: {held['url']} ({held['branch']} at {held['head'][:7]} into {held['into']}), "
                  f"with {len(held['issues'])} follow-up issues linked from it. Next: `request.py watch SLICE{' ' + given if given else ''}`.", file=out)
            return 0
        if command == "watch":
            green, said = watch(read, machine, given, gh, minutes)
            print("\n".join(said), file=out)
            return 0 if green else 1
        if command == "comments":
            found = fetch_comments(read, machine, given, gh)
            kept_in = (pathlib.Path(given) if given else read["made"]) / COMMENTS
            print(f"{len(found)} comments of an outside reviewer kept in {kept_in}. Next: each is given a verdict against the code as it stands, "
                  f"one line a comment, checked by `request.py verdicts VERDICTS {kept_in}`.", file=out)
            return 0
        lines = merged(read, machine, rest[1], gh, destroying or (lambda name: machine.tool("rm", "--force", name, timeout=600)))
        print("\n".join(lines), file=out)
        return 0
    except (Refused, start.Refused, builder.Refused, register.Unreadable) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
