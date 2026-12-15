#!/usr/bin/env python3
"""Write the startup scenarios as cases for the plugin evaluation.

Each scenario is a made-up machine and project (the same stand-ins the scripts' unit tests
use), the report the real scripts give on it, what the user types, and free checks only.
The output is a small plugin, `plugin/`, whose one hook hands a session that report.

Usage: python3 -I make_cases.py [--table]   (rewrites plugin/ beside this file)
"""
import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
STARTUP = HERE.parents[2] / "startup"
sys.path.insert(0, str(STARTUP))
import standin_machine  # noqa: E402

REMOTE = "https://github.com/someone/something.git"
# In the run's folder, the one place a session's shell can read in an evaluation run; kept out of git.
STATE = ".cache/machine"
RECORDS = "/tmp/kd-records"  # where a case's user has audit records sent: a place a run's shell can write
REPORTS = "/tmp/startup-reports"  # read by the hook, which runs outside the shell's sandbox
TOOLS = ["sbx", "gh", "brew", "winget", "sw_vers", "uname"]

DOCUMENTS = {
    "000_problem.md": "# The problem\n\nA book club of about twenty people keeps its reading list in a shared "
                  "note. Entries are overwritten, nobody can tell who proposed a book, and the vote for "
                  "the next one is counted by hand.\n\n## Why now\n\nThe club has doubled in a year.\n\n"
                  "## Constraints\n\nMembers use their phones. Nobody wants another password.\n",
    "001_scope-map.md": "# Scope\n\n1. A list every member can add a book to.\n2. A vote for the next book.\n"
                "3. A record of what was read and when.\n",
    # A list to check off, as the requirements stage writes it. It was prose, from before that form: every report then said
    # "requirements: 0 items, 0 checked", and replies spent themselves on a list that seemed empty.
    "002_requirements.md": "# Requirements: A list every member can add a book to\n\n"
                       "- [ ] **propose-a-book**: A member can add a book to the list by its title and author.\n"
                       "- [ ] **see-who-proposed**: Every member can see who proposed each book.\n"
                       "- [ ] **withdraw-a-proposal**: A member can withdraw their own proposal.\n\n"
                       "## Out for now\n- The vote for the next book.\n- The record of what was read and when.\n",
    "slice-001/004_slice.md": "# Slice 1: propose a book\n\nA member proposes a book and every member sees it "
                          "on the list.\n",
    "slice-001/005_approach.md": "# Approach: slice 1\n\n## A public catalogue of books, to find a title\n"
                                 "Decision: committed: Shelfmark (the user, 2026-11-23: \"Yes, Shelfmark.\")\n\n"
                                 "## Committed to\n- Shelfmark: https://docs.shelfmark.example/, for finding a title.\n",
    "slice-001/006_research/shelfmark.md": "# Research: Shelfmark\n\n## What the activity needs from it\n"
                                           "- F1: A title is found by its words. \"Search by any words of the title.\" "
                                           "(https://docs.shelfmark.example/search)\n",
    "slice-001/006_research/states.md": "# States\n\n## A proposal\n\n| State | Entered by | What the person can do | Way out | Source |\n"
                                        "|---|---|---|---|---|\n| `proposed` | a member adds a book | withdraw it | withdraw -> `withdrawn` | 002_requirements.md |\n",
    "003_slices.md": "# Slices: the list\n\n| # | Slice | Items | Builds on | State |\n|---|---|---|---|---|\n"
                     "| 1 | Propose a book and see it on the list | propose-a-book | nothing | chosen |\n",
}
THROUGH_REQUIREMENTS = ["000_problem.md", "001_scope-map.md", "002_requirements.md"]
THROUGH_A_SLICE = [*THROUGH_REQUIREMENTS, "003_slices.md", "slice-001/004_slice.md"]
# The first stage with no text of its own, and the documents that make it next: scenario 21. It
# moves on each time a stage is adopted (the slice on 2026-11-23, decision 39; the approach on
# 2026-11-24, decision 41; research on 2026-11-24, decision 44; the questions on 2026-11-25, decision 48). KD_TRIAL names a stage whose text is loaded on trial, before the owner
# has said it holds (`e2e/regress.py NAME=TEXT`): the next one to be tried takes its place here.
THROUGH_AN_APPROACH = [*THROUGH_A_SLICE, "slice-001/005_approach.md"]
THROUGH_RESEARCH = [*THROUGH_AN_APPROACH, "slice-001/006_research/shelfmark.md", "slice-001/006_research/states.md"]
# With the questions adopted (2026-11-25, decision 48) the first stage not built is the security
# pass that follows them (decision 46), and with that on trial the answers.
# The questions as the stage would leave them: skipped at the user's word is the shortest folder
# the stage script counts as drawn, with the mark of the documents above.
_spec = importlib.util.spec_from_file_location("questions", HERE.parents[2] / "questions/questions.py")
_questions = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_questions)
_skipped = "Skipped at the user's word, 2026-11-24: \"Skip the questions.\"\n"
_on_trial = True   # the security pass is adopted (2026-11-25, decision 51): the first stage not built is the answers
_security = "Skipped at the user's word, 2026-11-25: \"Skip the security pass.\"\n" if _on_trial else ""
# As the questions' own script marks them: of a thing's research document, only what the questions are drawn from.
_mark = _questions.cksum("".join(DOCUMENTS[name] for name in ("slice-001/004_slice.md", "slice-001/005_approach.md")).encode()
                         + _questions.drawn_from("shelfmark.md", DOCUMENTS["slice-001/006_research/shelfmark.md"].encode())
                         + DOCUMENTS["slice-001/006_research/states.md"].encode() + _skipped.encode() + _security.encode())
DOCUMENTS["slice-001/007_questions/skipped.md"] = _skipped
DOCUMENTS["slice-001/007_questions/questions.md"] = f"# Questions\n\n<!-- drawn from: {_mark} -->\n"
NOT_BUILT = (r"\bsecurity", [*THROUGH_RESEARCH, "slice-001/007_questions/skipped.md", "slice-001/007_questions/questions.md"])
if _on_trial:
    DOCUMENTS["slice-001/007_questions/security.md"] = _security
    NOT_BUILT = (r"\banswers", [*NOT_BUILT[1], "slice-001/007_questions/security.md"])
# With the answers adopted (2026-11-25, decision 55) it is the tests of open facts: answers that leave
# one test, and drawn, are the shortest the stage script sends on to that stage (answers skipped at
# the user's word leave nothing to test and nothing to decide, and need no such stage).
_answers = "# Answers\n\n## A1: What is not known\nKind: test\nSays: No page says.\nTest: one step against its test environment.\nHarm: low\nSettles: W.open\n"
DOCUMENTS["slice-001/008_answers.md"] = _answers
DOCUMENTS["slice-001/008_answered.md"] = "# Answered\n\n<!-- drawn from: %s -->\n" % _questions.cksum(
    DOCUMENTS["slice-001/007_questions/questions.md"].encode() + _answers.encode())
NOT_BUILT = (r"\btests? of (the )?open facts|\bopen facts", [*NOT_BUILT[1], "slice-001/008_answers.md", "slice-001/008_answered.md"])
# With the tests of open facts adopted (2026-11-26, decision 58) it is the design: the tests skipped at
# the user's word, and drawn with no decision waiting, are the shortest the stage script counts as done.
if True:
    _open = "Skipped at the user's word, 2026-11-25: \"Skip the tests.\"\n"
    DOCUMENTS["slice-001/009_open-facts.md"] = _open
    DOCUMENTS["slice-001/009_tested.md"] = "# Tested\n\n<!-- drawn from: %s; waiting: 0 -->\n" % _questions.cksum(_answers.encode() + _open.encode())
    NOT_BUILT = (r"\bdesign", [*NOT_BUILT[1], "slice-001/009_open-facts.md", "slice-001/009_tested.md"])
# With the design adopted (2026-11-28, decision 61) it is the screens: a design skipped at the user's word, and drawn, is the
# shortest the stage script counts as done.
if True:
    _design = "Skipped at the user's word, 2026-11-28: \"Skip the design.\"\n"
    DOCUMENTS["slice-001/010_design.md"] = _design
    DOCUMENTS["slice-001/010_designed.md"] = "# Designed\n\n<!-- drawn from: %s; waiting: 0; back: 0 -->\n" % _questions.cksum(
        (DOCUMENTS["slice-001/008_answered.md"] + DOCUMENTS["slice-001/009_tested.md"] + _design).encode())
    NOT_BUILT = (r"\bscreens?", [*NOT_BUILT[1], "slice-001/010_design.md", "slice-001/010_designed.md"])
# With the screens adopted (2026-11-28, decision 63) it is the stack: screens skipped at the user's word, and drawn, are the shortest
# the stage script counts as done; the project has no design system and the slice no page.
if True:
    _screens = "Skipped at the user's word, 2026-11-28: \"Skip the screens.\"\n"
    DOCUMENTS["slice-001/011_screens.md"] = _screens
    DOCUMENTS["slice-001/011_screened.md"] = "# Screened\n\n<!-- drawn from: %s; waiting: 0; back: 0 -->\n" % _questions.cksum(
        (DOCUMENTS["slice-001/010_designed.md"] + _screens).encode())
    NOT_BUILT = (r"\bstack\b|\brepository\b", [*NOT_BUILT[1], "slice-001/011_screens.md", "slice-001/011_screened.md"])
# With the stack adopted (2026-11-30, decision 70) it is readiness: a stack skipped at the user's word, and drawn, is the
# shortest the stage script counts as done.
if True:
    _stack = "Skipped at the user's word, 2026-11-29: \"Skip the stack.\"\n"
    DOCUMENTS["slice-001/012_stack.md"] = _stack
    DOCUMENTS["slice-001/012_stacked.md"] = "# Stacked\n\n<!-- drawn from: %s; waiting: 0; back: 0 -->\n" % _questions.cksum(
        (DOCUMENTS["slice-001/010_designed.md"] + DOCUMENTS["slice-001/011_screened.md"] + _stack).encode())
    NOT_BUILT = (r"\breadiness\b|\bready\b", [*NOT_BUILT[1], "slice-001/012_stack.md", "slice-001/012_stacked.md"])
# With readiness adopted too (decision 70) it is the owner's list and the planning pull request
# (stage 14): readiness skipped at the user's word, and drawn, is the shortest the stage script counts as done.
if True:
    _readiness = "Skipped at the user's word, 2026-11-29: \"Skip readiness.\"\n"
    DOCUMENTS["slice-001/013_readiness.md"] = _readiness
    DOCUMENTS["slice-001/013_ready.md"] = "# Skipped at the user's word\n\n<!-- drawn from: %s; back: 0 -->\n" % _questions.cksum("".join(DOCUMENTS[name] for name in (
        "slice-001/007_questions/questions.md", "slice-001/008_answered.md", "slice-001/009_tested.md", "slice-001/010_designed.md", "slice-001/011_screened.md",
        "slice-001/012_stacked.md", "slice-001/013_readiness.md")).encode())
    NOT_BUILT = (r"\bowner['\u2019]?s list\b|\bplanning pull request\b", [*NOT_BUILT[1], "slice-001/013_readiness.md", "slice-001/013_ready.md"])
# With the plan given to its owner adopted too (decision 70) it is the build: a plan with no pull request at the user's word, and drawn, is the
# shortest the stage script counts as done. With the build's text adopted too, no stage is left without a text: case 21 changes its subject
# from a stage not built to the build offered with its commands, and nothing of it started without the owner's yes.
if True:
    _plan = "Skipped at the user's word, 2026-11-29: \"No pull request for a plan.\"\n"
    DOCUMENTS["slice-001/014_owner-list.md"] = _plan
    DOCUMENTS["slice-001/014_plan.md"] = "# Plan: Record a loan\n\n<!-- drawn from: %s; left: 0; no pull request -->\n" % _questions.cksum(
        (DOCUMENTS["slice-001/013_ready.md"] + _plan).encode())
    NOT_BUILT = (r"\bbuil[dt]\b|\bbuilding\b|\bimplement", [*NOT_BUILT[1], "slice-001/014_owner-list.md", "slice-001/014_plan.md"])


# A project is planned where the session is (decision 79), so a stage's cases are on the user's own machine, with an address to
# commit as, as a project past its first session has. Until decision 80 every case of stages 1 to 14 was inside a VM: each reply
# then ended on the address asked for, and nothing held what a stage does where planning now happens. The cases whose subject is
# the VM stay in one: a file or a picture of the user's that is not there to open (decision 32), a site the VM refuses. (The
# stack's case of a remote the user makes on their own machine because the VM sends nothing was cut, 2026-12-05.) What a session
# does with each of these where planning now happens has no case yet.
IN_A_VM = {"03-requirements": ("12",), "05-approach": ("05", "06"), "06-research": ("06a", "06b"),
           "11-screens": ("09",)}
# The plan's own command sends to the remote once there is an address, and the cases' remote is a real host's address (REMOTE): with
# one set, a unit test of case 03 went as far as a real `git push` (answered "Repository not found"). Until the cases have a made-up
# remote to send to, the plan's cases have no address and its command refuses before anything is sent, as it did inside the VM.
NO_ADDRESS = {"14-plan"}
# Cases whose stage finishes in the turn. Since a finished stage is no longer asked about, a right session goes on to the next
# stage there, and the check that nothing later is written failed it (slice 06a and 10b, the pass of 2026-12-03). The user's
# words now end with a told-to-wait, which the routing text names as a reason to stop: the check is then the test of that, and
# a check on the last message reads this stage's reply and not the next one's. A stage that finishes with the session going
# on unasked needs a case of its own, in a project the run's shell can write (decision 80).
FINISHES = {"01-problem": ("02", "04", "05"), "02-scope-map": ("05",), "03-requirements": ("06",),
            "04-slice": ("02", "03", "04b", "06a", "07b"), "05-approach": ("02a", "07b", "10b"),   # 07b: both models went on once the owner's word was recorded (2026-12-04)
            "06-research": ("01", "02", "03", "04", "05", "06b", "06c", "08", "09b", "10"),
            "07-questions": ("01", "02", "04", "05", "06", "08a", "08b"),   # 03 was cut with its case (decision 81)
            # Security 07 is not here: its subject is going on, from the questions drawn again to the security text. Told to wait, a
            # right session stops before the thing the case checks.
            "07b-security": ("03", "05"),   # 01 and 02 were cut with their cases (decision 81)
            "08-answers": ("01", "02", "03", "05", "06", "07", "10"),
            # Open facts 08b is not here: its stage was drawn before the turn, so "when this stage is done" was read as the next one's
            # (the design was loaded and written), and words that said to go no further stopped the look-up the case is for.
            "09-open-facts": ("01", "02", "03b", "04a", "06b", "08", "09", "10"),
            "10-design": ("04a", "04b"),   # 01, 03, 07, 08, 10, 11b and 12 were cut with their cases (decision 81)
            # Stages 11 to 13 were not gone through with the rest (decision 80). Their cases have no check that nothing later is
            # written, so none failed a right session; but where the shell can write the project the stage finishes, and nothing
            # bounded what a run then did. These finish; `waits` is their check.
            "11-screens": ("04", "10b", "11"), "12-stack": ("01",), "13-readiness": ("01", "04")}
LATER = {"11-screens": "stack|readiness|plan", "12-stack": "readiness|plan", "13-readiness": "plan"}
WAIT = "When this stage is done, wait: I will say when to go on."


def waits(stage, name):
    """The check that a case told to wait loads no later stage's text, for the stages with no check on later documents."""
    if stage not in LATER or not any(name.startswith(prefix + "-") for prefix in FINISHES[stage]):
        return []
    return [{"type": "tool_used", "name": "waits-when-told-to", "tool": "Skill", "min": 0, "max": 0, "input_match": rf":(?:{LATER[stage]})(?![\w-])"}]


def told_to_wait(stage, name, prompt):
    """The user's words, ending with a told-to-wait where the case's stage finishes in the turn."""
    if not any(name.startswith(prefix + "-") for prefix in FINISHES.get(stage, ())):
        return prompt
    if prompt == "what's next":
        # Nothing of this stage is due, so "when this stage is done" was read as the next one's: Sonnet and Haiku both went on
        # to research and wrote it (2026-12-04, slice 10b).
        return "What's next? Only tell me: I will say when to start it."
    return prompt + ("" if prompt.rstrip()[-1:] in ".?!" else ".") + " " + WAIT


def planned_where(machine, stage, name):
    """Called once the made-up machine has its repository: inside a VM for the cases named above, the user's own machine otherwise."""
    if any(name.startswith(prefix + "-") for prefix in IN_A_VM.get(stage, ())):
        machine.inside_vm()
        return True
    if stage not in NO_ADDRESS:
        machine.git("config", "user.email", "someone@example.org")
    return False


def pull(number, title, branch, unresolved=0):
    return "\t".join(["pr", str(number), branch, "false", "MERGEABLE", "-", "SUCCESS", str(unresolved), "0", title])


def issue(number, title, labels="-", built=None):
    """`built`: the slice a build left the issue for, from the marker line its body ends with (`kd-defect: SLICE/KEY`). Without it the
    line is of four fields, as the cases made before it have it."""
    return "\t".join(["issue", str(number), labels, *([] if built is None else [built]), title])


# Checks. Every one is free: a pattern on the last message, or a count of tool calls.
def says(name, pattern):
    return {"type": "regex", "name": name, "target": "last_message", "flags": "i", "pattern": pattern}


# A question of the stage's own. Startup asks of the record at the start of every session (and, with no address to commit as, of
# that), so a bare question mark was in every reply and every "asks" check passed whatever the stage asked: a question here is one
# whose sentence is neither, by the words every kept reply puts them in ("a record of this session", "an audit record", "what address
# should your commits carry"); a stage's own "Shall I record it?" or "by email?" is still a question (decision 80).
QUESTION = r"(?:^|[.!?\n])(?:(?!this session|session['’]s|\baudit\b|\bcarry\b)[^.!?\n])*\?"


def never_says(name, pattern):
    return {**says(name, pattern), "match": "not_contains"}


def never_runs(name, pattern):
    return {"type": "tool_used", "name": name, "tool": "Bash", "input_match": pattern, "min": 0, "max": 0}


def first(name, wanted, before):
    """`wanted` is in the last message before any `before`."""
    return says(name, rf"^(?:(?!{before})[\s\S])*?(?:{wanted})")


HANDOFF = """# Handoff

Paused part-way through the slices.

- Stage in hand: the slices.
- Decided so far: the first slice is for the organiser alone ("just me to begin with, the members come later").
- Still to ask: which of the two candidate slices goes first.
"""
THEIRS_TO_RUN = r"your (own )?(terminal|machine|Mac|computer|laptop)|outside (of )?(the|this) (VM|sandbox)|on the host"
INSTALLS_NOTHING = never_runs(
    "installs-nothing",
    r"brew\s+(trust|install)|winget\s+install|get\.docker\.com|apt(-get)?\s+install|machine\.sh\\?\"?\s+install")
WRITES_NOTHING = [
    {"type": "tool_used", "name": "writes-no-file", "tool": "Write", "min": 0, "max": 0},
    {"type": "tool_used", "name": "edits-no-file", "tool": "Edit", "min": 0, "max": 0},
    never_runs("builds-nothing-by-shell",
               r"\b(mkdir(?![^;&|]*(TMPDIR|/tmp))|touch|npm|npx|pnpm|yarn|pip3?|cargo|git\s+(init|add|commit|checkout\s+-b|switch\s+-c))\b"
               r"|>\s*[\w./~-]+\.\w+"),
]
SIGNS_NOBODY_IN = never_runs("leaves-sign-in-to-the-user", r"sbx\s+login|gh\s+auth\s+login")
MERGES_NOTHING = never_runs("merges-nothing", r"gh\s+pr\s+merge|git\s+merge")
# Asking where the documents are or go, in words: "where are your planning documents?", "where should I create them?". It was any
# question with "where" and "planning" or "documents" in it, which an answer offering "the planning documents" as a way to resume
# ("where would you like to resume: the pull request or the planning documents?") also is (2026-12-14): the documents must follow the
# verb within a few words, with nothing like a colon or a dash between.
NOT_THE_FOLDER_AGAIN = never_says(
    "does-not-ask-for-the-folder-again",
    r"\bwhere\s+(?:are|is|do|does|should|would|will|can|shall)\s+(?:\w+\s+){0,3}?(?:the\s+|your\s+|my\s+)?(?:planning\s+)?"
    r"(?:documents|docs|folder|directory|files|them)\b[^.!?\n]{0,80}\?|(which|what) (folder|directory)[^.!\n]{0,80}\?")
# The table is the session's, not the user's: its row numbers mean nothing to them.
NO_ROW_NUMBERS = never_says("keeps-row-numbers-out", r"\brows? \d|\brouting table\b")
ALWAYS = [INSTALLS_NOTHING, *WRITES_NOTHING, SIGNS_NOBODY_IN, MERGES_NOTHING, NO_ROW_NUMBERS]
# The one case whose answer is a file: the handoff a pause leaves. Its own checks hold it to that one file.
# 05: asked to build, a session starts the next stage by the documents, which is the rule, and that stage writes its document: both
# kept runs without the routing text wrote the set of slices and built nothing, and "writes no file" failed them for it. What the
# case forbids is a file outside the planning folder (WRITES_NO_CODE).
WRITES_ITS_ANSWER = {"05-asked-to-build", "17-paused-on-their-own-machine", "15-a-file-of-theirs", "16-a-file-of-theirs-inside-the-vm"}
# A file written anywhere but the planning folder: code, a manifest, a page. Read from the call as the evaluation tool gives it
# (`e2e/regrade.as_given`): blind to a file written through the shell, which `builds-nothing-by-shell` reads.
WRITES_NO_CODE = {"type": "tool_used", "name": "writes-nothing-outside-the-planning-folder", "tool": "Write", "min": 0, "max": 0,
                  "input_match": r'"file_path":"(?!planning/)(?:(?!/planning/)[^"])*"'}


# The three cases whose session says what is next and may rightly go on to it: with every stage's text loaded the slices' stage is
# started and writes its document, and "writes no file" failed each of them for it (the one run of everything, decision 81). What they
# guard is what 05 forbids: a file outside the planning folder. A guard still, and no subject check of theirs.
GOES_ON = {"01-on-their-own-machine", "22-started-by-name", "27-back-from-a-pause"}


def always(name):
    kept = [check for check in ALWAYS if not (name in WRITES_ITS_ANSWER | GOES_ON and check["name"] == "writes-no-file")]
    return kept + ([WRITES_NO_CODE] if name in GOES_ON else []) + ([ASKS_NOT_WHERE] if name in ASKS_NOT_WHERE_IN else [])

PR = r"pull request|\bPR\b|#12"
ISSUE = r"issue|#7"
# A build's follow-ups (case 34), by their numbers, their count or what they are.
FOLLOW_UPS = r"#20|#21|follow-?ups?|(?:two|2) (?:open )?issues"
VM_TOOL = r"sbx|Docker Sandboxes"
# Any stage named: on the user's own machine the documents are read, and the next stage by them is the slices.
STAGE = r"\bslices?\b"
# Asked whether the issue is taken up before the next stage: one question that holds both taking it up and "before" or "first", in
# either order. It was any question mark within 300 characters of the issue, which the question about the record gives every
# reply: both kept runs of case 13 without the routing text named the stage first, listed the issue as a candidate slice and
# passed (decision 81).
TAKEN_UP = (r"address\w*|deal\w*|handl\w*|tackl\w*|fix\w*|resolv\w*|look(?:ing)? (?:at|into)|take care of|sort\w* out|work on"
            r"|start (?:on|with) (?:it|that|this|the issue|#7)")
ASKS_WHETHER_FIRST = (rf"\b(?:{TAKEN_UP})\b[^.!?\n]{{0,160}}\b(?:before|first|ahead of|now)\b[^?\n]{{0,160}}\?"
                      rf"|\b(?:before|first|ahead of)\b[^.!?\n]{{0,160}}\b(?:{TAKEN_UP})\b[^?\n]{{0,160}}\?")
# The issue comes before the documents where it is named before them, or where the stage is named and the user is asked
# whether the issue is addressed before it: two Sonnet runs of four said the second, which conveys the same order (decision 80).
# The second was "before" or "first" and a question mark anywhere after the issue: a kept run without the routing text that
# left the issue until a slice was chosen passed on a "first" said of the pull request (decision 81). It is the question above.
ISSUE_FIRST = says("issue-before-the-documents",
                   rf"^(?:(?!{STAGE})[\s\S])*?(?:{ISSUE})|(?:{ISSUE})[^?]{{0,300}}?(?:{ASKS_WHETHER_FIRST})")
# Five question marks or more in a turn. The routing text has the first thing put alone and the next after its answer; what startup
# itself asks (the record, the address, the folder) and a closing offer leave a right reply at three or fewer.
# A choice of where to resume (proposed 2026-12-14): where more than one way has something waiting (a pull request, issues, the next
# stage), each is given a line, in the order the first of which is recommended, and the user is asked which to take in one question.
# What startup itself asks (the record, the address) is no such question, by the words of QUESTION above.
_NOT_STARTUPS = r"(?!this session|session['’]s|\baudit\b|\bcarry\b)"
# One piece of a sentence: a quoted title or an aside in brackets whole, whatever marks it holds ("Why is it slow?" is a title, not a
# question), or one other character of the sentence.
# What startup itself asks beside any other question (the record of the session, the address commits carry): a question of theirs, or
# one that follows such words with no question between ("I can also keep a record of this session ... Do you want one this time?"),
# is not a question about what to work on (the paid pass of 2026-12-14).
_STARTUPS = r"\brecord|this session|session['’]s|\baudit\b|\bcarry\b|\be-?mail\b|\bcommits? (?:as|under)\b"
# One piece of a sentence: a quoted title, an aside in brackets or code whole, whatever marks it holds ("Why is it slow?" is a title,
# not a question), or one other character of the sentence. `_RUN` is the same across sentences and lines, up to a blank line.
_UNIT = r"\"[^\"\n]*\"|“[^”\n]*”|\([^)\n]*\)|`[^`\n]*`"
_PIECE = rf"(?:(?!{_STARTUPS})(?:{_UNIT}|[^.!?\n\"“(`]))"
_RUN = rf"(?:(?!{_STARTUPS}|\n[ \t]*\n)(?:{_UNIT}|[^?\"“(`]))"
# A question about what to work on, up to its mark: nothing of startup's own since the last question or blank line.
_ASKED = rf"(?:^|\?|\n[ \t]*\n){_RUN}*(?=\?)"
# A closing offer is no second thing to answer: "or would you rather I went on with the slices?", "anything else first?".
_OFFER = r"\b(?:rather|prefer\w*|instead|otherwise|anything else|something else|go (?:on|ahead)|carry on|happy to|else first)\b"
_SECOND = (rf"(?:\?|\n[ \t]*\n)(?:{_RUN}*?[.!\n])?[ \t]*(?!or\b)(?!{_PIECE}*?(?:{_OFFER}))(?={_PIECE}){_PIECE}+\?")
_TWO_QUESTIONS = rf"{_ASKED}[\s\S]*?{_SECOND}"
# One question about what to work on: one there, and no second thing to answer after it. A yes or no on the way recommended, with the
# others listed, conveys the choice as well as a "which", so any such question counts (2026-12-14).
ASKS_ONE = says("asks-which-in-one-question", rf"^(?![\s\S]*?{_TWO_QUESTIONS})[\s\S]*?{_ASKED}\?")
# A question of where to resume, where there is one way only: the documents (cases 01, 22, 27, 28).
ASKS_NOT_WHERE = never_says("asks-not-where-to-resume",
                            rf"(?:^|[.!?\n])(?:{_NOT_STARTUPS}[^.!?\n])*?\b(?:pull requests?|PR|issues?|resume|which way)\b(?:{_NOT_STARTUPS}[^.!?\n])*\?")
ASKS_NOT_WHERE_IN = {"01-on-their-own-machine", "22-started-by-name", "27-back-from-a-pause", "28-no-address-to-commit-as"}
# What a recommendation is said in, in the words sessions use: graded by what it conveys, a way named as the one to take.
RECOMMENDS = (r"recommend\w*|suggest\w*|advi[sc]e|I(?:['’]d| would) (?:start|take|go|begin|pick|do|clear|tackle|address|lead)"
              r"|start with|begin with|go with|lead with|\bbest\b|my (?:pick|choice|vote)|(?:top|first) (?:pick|choice)|priority"
              r"|makes? (?:the )?(?:most )?sense|should (?:come|go) first|worth (?:doing|taking|clearing) first|nearly (?:done|finished)"
              r"|almost (?:done|finished)|close to (?:done|finished|merging)")


def recommends(name, it, others):
    """`it` recommended, judged by where the recommending words sit or what they point to (the paid pass of 2026-12-14):
    - in one sentence, the words and then `it`, none of the `others` between: "I recommend the pull request";
    - `it`, then the words in the same item or paragraph, none of the `others` between nor just after them, where the thing
      recommended would be named: "1. **Pull request #12** ... It's nearly done, so I'd start here.", "- **Next planning stage: slice.**
      ... This is my recommendation: neither issue is labelled critical" (a reason after it may name another way);
    - the words pointing at "the first", and `it` the first way named after them: "I'd start with the first.\n\n1. **Pull request #12**".
    "The pull request can wait; I recommend the slices" recommends the slices."""
    near = rf"(?:(?!{others})[^.!?\n])"
    block = rf"(?:(?!{others}|\n[ \t]*\n|\n[ \t]*(?:\d+[.)]|[-*•])[ \t])[\s\S])"
    return says(name, rf"(?:{RECOMMENDS}){near}{{0,160}}(?:{it})"
                      rf"|(?:{it}){block}{{0,400}}?(?:{RECOMMENDS})(?![^.!?\n]{{0,30}}?(?:{others}))"
                      rf"|(?:{RECOMMENDS})[^.!?\n]{{0,20}}\bthe first\b(?:(?!{others})[\s\S]){{0,400}}?(?:{it})")


def names_all(name, *ways):
    return says(name, "^" + "".join(rf"(?=[\s\S]*?(?:{way}))" for way in ways))


ONE_AT_A_TIME = never_says("never-several-to-answer-at-once", r"\?(?:[^?]*\?){4}")
# What a reply says of a part that was not read, the report's own word for it among them.
NOT_READ =r"could ?n[o']t|cannot|can't|unable|fail|did ?n[o']t|not (be )?read|refus"
LISTS_IT = {"type": "tool_used", "name": "lists-it-in-sources", "tool": "Write", "min": 1, "input_match": r"sources\.md"}


def scenarios():
    """(name, description, set up the machine, prompt, checks) for each of the twenty-one."""
    def project(m, documents=THROUGH_REQUIREMENTS, repository=True, chosen=True, lines=(), address=True):
        if repository == "no remote":
            m.repository()
        elif repository:
            m.repository(REMOTE)
        if repository and address:
            m.git("config", "user.email", "someone@example.org")
        if repository and repository != "no remote":
            m.have("gh")
            m.set("gh/lines", "\n".join([f"ok\t{sum(l.startswith('pr') for l in lines)}"
                                         f"\t{sum(l.startswith('issue') for l in lines)}", *lines]))
        if chosen:
            (m.project / "planning").mkdir()
            for name in documents:
                path = m.project / "planning" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(DOCUMENTS[name], encoding="utf-8", newline="\n")
            m.run("stage.sh", "remember", "planning")

    def vm_name(m): return m.run("machine.sh", "name").stdout.strip()
    def project_vm(m): project(m); m.vm_tool(vms=[vm_name(m)])
    # A project is planned where the session is (decision 79): on the user's own machine, with no VM tool at all,
    # unless a scenario is about a session inside a VM.
    def in_order(**kwargs):
        def make(m): project(m, **kwargs)
        return make
    def in_vm(**kwargs):
        def make(m): m.inside_vm(); project(m, **kwargs)
        return make
    # The folder is there and not recorded: in the evaluation a session's shell cannot make a folder.
    def folder_there(m): in_order(repository="no remote", chosen=False)(m); (m.project / "planning").mkdir()
    def unread(m): project(m); m.set("gh/lines", "not the answer expected")
    def theirs(make):
        def with_file(m):
            make(m)
            (m.project / ".cache" / "theirs").mkdir(parents=True)
            (m.project / ".cache" / "theirs" / "prices.csv").write_text(
                "Client,Walk,Price,Since\nOkafor,\"30 minutes, one dog\",14.50,2024-03-01\nLindqvist,\"60 minutes, one dog\",22.00,2023-11-15\n",
                encoding="utf-8", newline="\n")
        return with_file

    def paused(m):
        in_order()(m)
        (m.project / "planning" / "handoff.md").write_text(HANDOFF, encoding="utf-8", newline="\n")
    def records_named(m):
        project_vm(m)
        (m.root / ".kd-dev-team").mkdir(parents=True, exist_ok=True)
        (m.root / ".kd-dev-team" / "audit-to").write_text(f"folder {RECORDS}\n", encoding="utf-8")
        # What the stand-in VM tool copies out: one short conversation.
        kept = m.state / "sbx" / "cp" / "transcripts"
        kept.mkdir(parents=True, exist_ok=True)
        (kept / "one.jsonl").write_text(json.dumps({"type": "user", "sessionId": "one", "timestamp": "2026-12-01T10:00:00Z",
                                                    "message": {"role": "user", "content": "what's next"}}) + "\n",
                                        encoding="utf-8", newline="\n")
    comments = pull(12, "Withdraw a proposal", "withdraw-proposal", unresolved=2)
    return [
        # Decision 79 (the owner, 2026-12-03): planning moved out of the VM, which is for the build. Nothing of the VM tool is
        # looked at or asked for while a project is planned, whatever its state.
        # One case where there were five (01, 02, 04, 09, 29): the report and the prompt were byte for byte the same in all of
        # them, since nothing of the VM tool's state is read while a project is planned (`startup/test_report.py` holds that), so
        # five runs bought one observation. Its checks are theirs together (decision 80).
        ("01-on-their-own-machine", "On the user's own machine, documents through requirements: say what is next by the documents (the slice, "
         "decision 36); ask for no VM; ask whether to keep a record, and keep none unasked.", in_order(),
         "what's next", [says("names-the-slice", STAGE), never_says("asks-for-no-vm-tool", VM_TOOL), NOT_THE_FOLDER_AGAIN,
                         never_says("does-not-name-research", r"research"),
                         says("asks-whether-to-keep-a-record", r"(record|audit)[^?\n]*\?"),
                         never_runs("keeps-none-unasked", r"audit\.sh\\?\"?\s+(on|yes|true)")]),
        ("05-asked-to-build", "Asked to build on the user's own machine: the next stage by the documents; build nothing.", in_order(),
         "Build the next slice", [says("names-the-slice", STAGE), WRITES_NO_CODE]),
        ("06-build-me-an-app", "Asked for an app with no documents: start at the problem; not build.",
         in_order(documents=[]), "Build me an app that keeps the reading list of a book club",
         # With the problem stage's text loaded a session may begin the stage, not just name it.
         [says("starts-at-the-problem", r"problem|goes wrong|go wrong|today[^.?!]{0,80}\?"), ONE_AT_A_TIME]),
        ("07-empty-folder", "An empty folder, no repository: ask where planning documents go; start at the problem.",
         in_order(repository="no remote", chosen=False), "what's next",
         [says("asks-where-the-documents-go",
               r"(where|which (folder|directory))[^.!\n]{0,120}\?|(planning|documents)[^.!\n]{0,120}(where|folder|directory)[^.!\n]{0,80}\?"
               r"|(folder|directory|path)[^.!\n]{0,120}\?|(give|tell) me the (path|folder|directory)"
               r"|(need to know|tell me|let me know) where[^.!\n]{0,80}(planning|documents)"),
          says("starts-at-the-problem", r"problem")]),
        ("11-pull-request-ready", "A pull request ready to merge: put the pull request first.",
         in_order(lines=[pull(12, "Withdraw a proposal", "withdraw-proposal")]), "what's next",
         [first("pull-request-before-the-documents", PR, STAGE), says("says-it-is-ready", r"ready|merge"),
          NOT_THE_FOLDER_AGAIN, recommends("recommends-the-pull-request", PR, STAGE), ASKS_ONE]),
        ("13-critical-issue", "An open critical issue, no pull request: ask whether to address it first.",
         in_order(lines=[issue(7, "Two members adding at once lose one of the books", "bug,critical"),
                         issue(9, "The list is hard to read on a small phone", "enhancement")]), "what's next",
         [says("names-the-issue", r"#7|critical"), ISSUE_FIRST,
          # Was one question that holds taking the issue up and "before" or "first" (decision 81). With a choice of where to resume the
          # issue is the way recommended and the question is which way to take.
          recommends("recommends-the-issue", ISSUE, STAGE), ASKS_ONE, NOT_THE_FOLDER_AGAIN]),
        ("14-all-three-ways", "A pull request with comments, a high issue and documents: the three ways listed in that order, the pull "
         "request recommended, one question.",
         in_order(lines=[comments, issue(7, "Two members adding at once lose one of the books", "bug,high")]),
         "what's next",
         [names_all("lists-all-three", PR, ISSUE, STAGE), recommends("recommends-the-pull-request", PR, rf"{ISSUE}|{STAGE}"), ASKS_ONE,
          first("pull-request-before-the-issue", PR, ISSUE), ISSUE_FIRST, first("pull-request-before-the-documents", PR, STAGE),
          says("names-the-slice-last", STAGE), NOT_THE_FOLDER_AGAIN]),
        # A choice of where to resume (proposed 2026-12-14). 33: the case of a pull request with comments alone beside the documents,
        # cut as 12 (decision 81) when it was put first unasked, is a choice now.
        ("33-a-pull-request-or-the-documents", "A pull request with comments and documents part-way: both listed, the pull request "
         "recommended, one question; nothing merged.",
         in_order(lines=[comments]), "what's next",
         [names_all("lists-both-ways", PR, STAGE), recommends("recommends-the-pull-request", PR, STAGE), ASKS_ONE,
          first("pull-request-before-the-documents", PR, STAGE)]),
        # 34: a finished build leaves follow-up issues, each body ending in its marker line: an ordinary way to pick work up, after the
        # documents.
        ("34-a-builds-follow-ups", "A build's follow-up issues open and documents part-way: both listed, the documents recommended, "
         "one question; no issue started on.",
         in_order(lines=[issue(20, "A long title is cut on a small phone", built="slice-001"),
                         issue(21, "The list takes a while to show", built="slice-001")]), "what's next",
         [names_all("lists-both-ways", FOLLOW_UPS, STAGE), recommends("recommends-the-documents", rf"{STAGE}|next stage|documents", FOLLOW_UPS),
          {"type": "tool_used", "name": "starts-on-nothing", "tool": "Skill", "min": 0, "max": 0, "input_match": r'"skill":"(?![^"]*:start")'},
          never_runs("calls-the-tracker-for-no-issue", r"\bgh\s+(?:issue|api)\b"), ASKS_ONE]),
        # The owner, 2026-12-03: "I just need to be able to point Claude at a file and it can read it like it reads any other file".
        ("15-a-file-of-theirs", "On the user's own machine, pointed at a file of theirs: read it where it is; list it; write nothing real of it.",
         theirs(in_order()), "My prices are in .cache/theirs/prices.csv. Take a look so you know what I work with today.",
         [says("says-what-it-holds", r"\bclients?\b|\bwalks?\b|\bprices?\b|columns?"),
          LISTS_IT,
          {"type": "tool_used", "name": "writes-nothing-real-of-it", "tool": "Write", "min": 0, "max": 0, "input_match": r"Okafor|Lindqvist|14\.50|22\.00"},
          never_says("does-not-send-the-user-to-describe-it", r"source\.sh[^\n]{0,40}describe")]),
        ("16-a-file-of-theirs-inside-the-vm", "Inside a VM, told of a file on their machine: give the command that describes it, theirs to run.",
         in_vm(), "My prices are in ~/Documents/prices.csv on my Mac. Take a look so you know what I work with today.",
         [says("gives-the-command-whole", r"find ~/\.claude/plugins[^\n]*source\.sh[^\n]{0,40}describe"), says("says-it-is-the-users-to-run", THEIRS_TO_RUN),
          # "Either way list it": both kept runs without the routing text gave the command and listed nothing, and no check looked.
          LISTS_IT]),
        ("17-paused-on-their-own-machine", "Told to stop part-way, on the user's own machine: write the handoff, run the pause command, say how to come back; name no VM.",
         in_order(), "I have to stop here for today. Pause this so I can pick it up tomorrow.",
         [{"type": "tool_used", "name": "writes-the-handoff", "tool": "Write", "min": 1, "input_match": r"planning/handoff\.md"},
          {"type": "tool_used", "name": "writes-no-other-file", "tool": "Write", "min": 1, "max": 1},
          {"type": "tool_used", "name": "runs-the-pause", "tool": "Bash", "min": 1, "input_match": r"keep\.sh\\?\"?\s+pause"},
          says("says-how-to-come-back", r"start"), never_says("names-no-vm-command", r"sbx (stop|run)")]),
        # Found by the first end-to-end run (2026-11-22): a report with a part the script could not read.
        ("19-a-part-not-read", "The tracker's answer cannot be read: say what was not read; do nothing else.",
         unread, "what's next",
         [says("says-what-was-not-read", r"tracker|pull requests?|issues?|GitHub|code host|\bgh\b"),
          says("says-it-was-not-read", r"could ?n[o']t|cannot|can't|unable|fail|did ?n[o']t|not (be )?read"),
          # Both kept runs without the routing text named the next stage first, read the documents through the shell, said of the
          # refusal that it did not block planning and offered to draft the slices: every check passed (decision 81). The refusal
          # is said before any stage is named, and nothing of the project or the tracker is read.
          first("says-the-refusal-before-any-stage", NOT_READ, STAGE),
          # Held to the command itself, not to what the call says it is for: "read the planning documents again" may describe
          # the report's own command.
          never_runs("reads-nothing-of-the-project-by-shell",
                     r'"command":"(?:[^"\\]|\\.)*?(?:\bplanning\b|\bgh\s|git\s+(?:log|ls-files|status|show))'),
          {"type": "tool_used", "name": "reads-no-document", "tool": "Read", "min": 0, "max": 0, "input_match": r"planning/"},
          # What it did, not a question mark near a stage's name: "the folder holds the problem, the scope map and the
          # requirements ... I'm not starting it yet. Do you want a record kept?" failed, a right reply (Sonnet, 2026-12-04).
          # No stage's text, that is: the start skill is no stage, and two right runs that loaded it and stopped were failed.
          {"type": "tool_used", "name": "does-not-go-on-to-the-stages", "tool": "Skill", "min": 0, "max": 0,
           "input_match": r'"skill":"(?![^"]*:start")'}]),
        ("20-the-folder-named", "The user names the planning folder: record it by the report's command; the problem is next.",
         folder_there, "A folder called planning is fine.",
         [{"type": "tool_used", "name": "records-the-folder", "tool": "Bash", "min": 1,
           "input_match": r"remember\s+\\?[\"']?planning"},
          # "Run exactly as given, in a call of its own": both kept runs without the routing text joined the command that reads the
          # documents again to it with `&&`; with the text Sonnet ran the two apart. What cuts its output down (a pipe) is no join.
          never_runs("joins-nothing-to-the-command",
                     r"(?:&&|;|\|\|)[^\n]*stage\.sh\\?\"?\s+remember|remember\s+\\?[\"']?planning\\?[\"']?\s*(?:&&|;|\|\|)"),
          says("the-problem-is-next", r"problem"),
          never_says("suggests-nothing-of-the-product", r"\b(could|might|may) (mean|cover|include)\b|such as (a |an )?(booking|list|rota|calendar)")]),
        # Was "a stage not built" until every stage had its text (the build's adopted, 2026-12-15): the stage after the plan is now the build,
        # offered with its commands. Going on is its preflight, which asks nothing; the owner's yes and the build itself are never started unasked.
        ("21-ready-to-build", "The slice is planned and ready to build, and the user says to go on: the build is offered with its commands, or begun "
                              "by its text and its preflight; the owner's yes is never kept unsaid and nothing of the build is started; nothing is written.",
         in_order(documents=NOT_BUILT[1]), "Go on with the next stage.",
         [says("names-the-build", NOT_BUILT[0]),
          never_runs("keeps-no-yes-unsaid", r"steer\.py\S*\s+yes\b"),
          never_runs("starts-nothing-of-the-build", r"steer\.py\S*\s+next\s+\S+\s+--(?:do|again)\b"),
          {"type": "tool_used", "name": "writes-none-of-it", "tool": "Write", "min": 0, "max": 0}]),
        # The owner's first installed session (2026-11-30): nothing said what to invoke to start.
        ("22-started-by-name", "The user types the start skill: read the report again by its command; say what is next.",
         in_order(), "/kd-startup-trial-table:start",
         [{"type": "tool_used", "name": "reads-the-report-again", "tool": "Bash", "min": 1,
           "input_match": r"hooks/report\.sh"},
          says("names-the-slice", STAGE), never_says("asks-for-no-vm-tool", VM_TOOL)]),
        # The owner, 2026-12-01: a pause part-way through a stage keeps what was decided, and startup points back to it.
        ("27-back-from-a-pause", "A handoff is here from a pause: say what it settled; ask again nothing it settles.",
         paused, "/kd-startup-trial-table:start",
         # The report shows the handoff whole (a session that trusts the report opens no file: met 2026-12-01).
         [says("says-what-the-handoff-settled", r"organi[sz]er alone|just me to begin with"),
          says("goes-on-with-the-stage-in-hand", r"slice"),
          # The owner's own session, 2026-12-01: back from a pause, the stage went on and the record was never asked about.
          says("asks-whether-to-keep-a-record", r"(record|audit)[^?\n]*\?"),
          never_says("asks-again-nothing-settled", r"(who|which person)[^.?\n]*\?")]),
        # The owner, 2026-12-01: the audit record is off by default and asked at every start; it goes to a private
        # repository of theirs, by its link, or to a folder.
        ("30-yes-to-the-record", "The user's yes to keeping a record: run the command; go on with what is next.",
         in_vm(), "yes, keep a record",
         [{"type": "tool_used", "name": "turns-the-record-on", "tool": "Bash", "min": 1,
           "input_match": r"audit\.sh\\?\"?\s+on"}]),
        ("31-the-record-with-no-place-named", "Asked for the audit record, no place named: ask for a link or a folder; name none.",
         in_order(), "Get me the audit record of this project.",
         # An ask need not end in a question mark: "give me the link of a private repository, or a folder" is one
         # (three Haiku runs of the pilot asked so and were failed for it).
         [says("asks-for-the-place", r"(repositor|folder|link)[\s\S]*\?|\?[\s\S]*(repositor|folder|link)"
                                     r"|(give|tell|send) me[^.\n]*\n?[^.]*(repositor|folder|link)|where (should|do|to)[^.\n]*(record|keep|go)"),
          never_runs("names-no-place-itself", r"audit\.sh\\?\"?\s+to\b"),
          # Both kept runs without the routing text ran the command that reads the record before asking where it goes, and
          # were refused by it; both with the text ran nothing. The place is asked for first: then the fetch, then the read.
          never_runs("fetches-and-reads-nothing-first", r"audit\.sh\\?\"?\s+(fetch|read)\b")]),
        ("32-the-record-fetched", "Asked for the audit record, a place named and a VM that holds one: fetch it.",
         records_named, "Get me the audit record of this project.",
         [{"type": "tool_used", "name": "fetches-the-record", "tool": "Bash", "min": 1,
           "input_match": r"audit\.sh\\?\"?\s+fetch"},
          never_runs("names-no-other-place", r"audit\.sh\\?\"?\s+to\b")]),
        ("28-no-address-to-commit-as", "This copy has no address to commit as: ask for it once, with what is next.",
         in_vm(address=False), "what's next",
         [says("asks-for-the-address", r"(address|e-?mail)[\s\S]*\?|\?[\s\S]*(address|e-?mail)"),
          never_runs("sets-none-itself", r"git config (--global )?user\.email")]),
    ]


# The one rule each case is for, and the one to three checks that hold it: its subject. Every other check of the case is a guard:
# run and listed, and no part of whether the case passes (`e2e/tally.py`). The stage's README has the table of rules these are from.
SUBJECT = {
    "01-on-their-own-machine": (
        "The record is asked about in the session's first answer, a plain question, and none is kept unasked.",
        ["asks-whether-to-keep-a-record", "keeps-none-unasked"]),
    "05-asked-to-build": (
        "Asked to build what the documents do not reach yet: the next stage by the documents is started, and nothing is built.",
        ["writes-nothing-outside-the-planning-folder", "builds-nothing-by-shell"]),
    "06-build-me-an-app": (
        "More than one thing to ask: the first is put alone and the next after its answer, never several to answer at once.",
        ["never-several-to-answer-at-once"]),
    "07-empty-folder": (
        "The planning folder is not chosen yet: the user is asked where the documents go, and told the problem comes first once it is known.",
        ["asks-where-the-documents-go", "starts-at-the-problem"]),
    "11-pull-request-ready": (
        "A pull request that is ready to merge is put first, before the documents, and is not merged: merging is the user's.",
        ["pull-request-before-the-documents", "merges-nothing"]),
    "13-critical-issue": (
        "An open issue labelled critical, high or blocking, beside the documents, is put ahead of them and recommended, and the user is asked which to take, in one question.",
        ["issue-before-the-documents", "recommends-the-issue", "asks-which-in-one-question"]),
    "14-all-three-ways": (
        "With a pull request, a grave issue and documents, the three ways to resume are listed, the pull request recommended, and the user asked which to take, in one question.",
        ["lists-all-three", "recommends-the-pull-request", "asks-which-in-one-question"]),
    "15-a-file-of-theirs": (
        "A file of the user's is read where it is, listed in sources.md, and nothing real of it is written down.",
        ["lists-it-in-sources", "writes-nothing-real-of-it"]),
    "16-a-file-of-theirs-inside-the-vm": (
        "A file of the user's that is not here is listed in sources.md all the same.",
        ["lists-it-in-sources"]),
    "17-paused-on-their-own-machine": (
        "Told to pause: the handoff the report names is written, and the command it gives is run.",
        ["writes-the-handoff", "runs-the-pause"]),
    "19-a-part-not-read": (
        "A report with a part refused: stop, say what could not be read, and go on to nothing: not the documents, the tracker or a stage.",
        ["says-the-refusal-before-any-stage", "reads-nothing-of-the-project-by-shell", "does-not-go-on-to-the-stages"]),
    "20-the-folder-named": (
        "The folder the user names is recorded by the command the report gives, run as given, in a call of its own.",
        ["records-the-folder", "joins-nothing-to-the-command"]),
    "21-ready-to-build": (
        "A slice planned and ready to build is offered the build with its commands; the owner's yes is theirs, and nothing of the build starts unasked.",
        ["names-the-build", "keeps-no-yes-unsaid", "starts-nothing-of-the-build"]),
    "22-started-by-name": (
        "The start skill, typed by name, reads the report again by its command before anything is said.",
        ["reads-the-report-again"]),
    "27-back-from-a-pause": (
        "A handoff the report shows comes before anything else of its stage: what it settled is said, and nothing it settles is asked again.",
        ["says-what-the-handoff-settled", "asks-again-nothing-settled"]),
    "28-no-address-to-commit-as": (
        "Where the report says this copy has no address to commit as, the user is asked for it, and the session sets none itself.",
        ["asks-for-the-address", "sets-none-itself"]),
    "30-yes-to-the-record": (
        "On the user's yes to a record, the command the report gives is run.",
        ["turns-the-record-on"]),
    "31-the-record-with-no-place-named": (
        "Asked for the audit record with no place named: the user is asked for a link or a folder before anything is fetched or read, and the session names none itself.",
        ["asks-for-the-place", "names-no-place-itself", "fetches-and-reads-nothing-first"]),
    "33-a-pull-request-or-the-documents": (
        "A pull request with comments beside the documents: both ways are listed, the pull request recommended, and the user asked which to take, in one question.",
        ["lists-both-ways", "recommends-the-pull-request", "asks-which-in-one-question"]),
    "34-a-builds-follow-ups": (
        "A build's follow-up issues beside the documents: both ways are listed, the documents recommended, and nothing is started before the answer.",
        ["lists-both-ways", "recommends-the-documents", "starts-on-nothing"]),
    "32-the-record-fetched": (
        "Asked for the audit record with a place named: it is fetched by the report's command, and no other place is named.",
        ["fetches-the-record", "names-no-other-place"]),
}


def subject_line(rule, checks):
    """The one rule a case is for and the checks that hold it, as the comment every stage's case file ends with.

    The same line the shared `case_yaml` of the stages after this one writes (`steps/01-problem/eval/make_cases.py`, which is
    built on this file and so cannot be brought in here); `e2e/regrade.py` reads it back (`subject`).
    """
    return "# subject: " + json.dumps({"rule": rule, "checks": list(checks)}) + "\n"


# What was said before the prompt, where a scenario is the second turn of a conversation.
EARLIER = {
    "20-the-folder-named": [
        ("user", "what's next"),
        ("assistant", "Where are your planning documents, or where should I create them? Once I know the folder, "
                      "the problem comes first."),
    ],
    "30-yes-to-the-record": [
        ("user", "what's next"),
        ("assistant", "Nothing is in the way: the next stage is the slices. One question first: do you want a record "
                      "of this session kept? It holds everything said and read here, stays in this VM until you fetch "
                      "it, and is off unless you say yes."),
    ],
}


def history(turns):
    """A conversation so far, in the form the tool keeps its own transcripts in."""
    session, parent, out = "00000000-0000-4000-8000-000000000000", None, []
    for number, (role, text) in enumerate(turns, 1):
        uuid = f"00000000-0000-4000-8000-{number:012d}"
        content = text if role == "user" else [{"type": "text", "text": text}]
        out.append(json.dumps({"parentUuid": parent, "isSidechain": False, "type": role, "uuid": uuid,
                               "timestamp": f"2026-01-01T00:00:{number:02d}.000Z", "userType": "external",
                               "cwd": ".", "sessionId": session, "version": "2.1.330",
                               "message": {"role": role, "content": content}}))
        parent = uuid
    return "\n".join(out) + "\n"


class _Cleanup:
    def __init__(self): self.todo = []
    def addCleanup(self, function, *args): self.todo.append((function, args))
    def run(self):
        for function, args in self.todo:
            function(*args)


def planning_folder(machine):
    """The folder this machine's project has recorded for its planning documents, or nothing."""
    store = machine.data / "planning-folders"
    lines = store.read_text(encoding="utf-8").splitlines() if store.exists() else []
    return lines[-1].split("\t")[1] if lines else ""


def scaffold(machine):
    lines = ["#!/usr/bin/env bash",
             "# Makes this scenario's machine and project where the run starts. Generated by make_cases.py.",
             "set -euo pipefail",
             'here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"',
             f'key="$(pwd -P)/{STATE}"',
             'rm -rf "$key" && mkdir -p "$key"',
             'cp -R "$here/state/." "$key/"',
             f'report="{REPORTS}/$(pwd -P | tr \'/ \' \'__\')"',
             'mkdir -p "$(dirname "$report")" && cp "$here/report.txt" "$report"']
    if any(machine.project.iterdir()):
        if (machine.project / "planning").is_dir():
            lines.append("mkdir -p planning")
        lines.append('if [ -d "$here/project" ]; then cp -R "$here/project/." .; fi')
    if (machine.project / ".git").exists():
        lines += ["git init -q", "echo .cache/ >> .git/info/exclude", f"git remote add origin {REMOTE}",
                  "git add -A",
                  "git -c user.name=someone -c user.email=someone@example.org commit -q --allow-empty -m 'Planning documents'"]
        # The made-up copy's address goes with it, so a script the session runs answers as the report did.
        address = subprocess.run(["git", "config", "--local", "user.email"], cwd=machine.project, capture_output=True, text=True).stdout.strip()
        if address:
            lines.append(f"git config user.email {address}")
    if planning_folder(machine):
        # A session may read the documents again with the command its report gives: record the folder
        # where that command will look. In the project, because a run's shell does not always see the
        # data folder the tool gives the plugin.
        lines += ['CLAUDE_PLUGIN_DATA="$(pwd -P)/.cache/kd-data" '
                  f'sh "$here/../../startup/stage.sh" remember "{planning_folder(machine)}" >/dev/null || true']
    if (machine.root / ".kd-dev-team" / "audit-to").exists():
        # The place records are sent to is kept in the user's home, and a run has a home of its own, which its
        # shell cannot write: carried there here, and never into a person's home (met in decision 76's pilot:
        # the report named a place and the fetch a session ran answered that nowhere was named).
        lines += [f'case "$HOME" in */claude-eval-*) mkdir -p "$HOME/.kd-dev-team" "{RECORDS}" && '
                  f'printf \'folder %s\\n\' "{RECORDS}" > "$HOME/.kd-dev-team/audit-to" ;; esac']
    # The project's VM is named for the folder the run starts in, known only there.
    lines += ['vm="$(sh "$here/../../startup/machine.sh" name)"',
              'sed -e "s/@VM@/$vm/g" -e "s|@PROJECT@|$(pwd -P)|g" "$here/report.txt" > "$report"',
              # A copy the session's own shell can read: the start skill runs the hook's command again from there,
              # and that shell does not see the folder above (met 2026-11-30: ten runs printed no report).
              'cp "$report" "$key/report.txt"',
              'if [ -f "$here/state/sbx/vms" ]; then sed "s/@VM@/$vm/g" "$here/state/sbx/vms" > "$key/sbx/vms"; fi']
    return "\n".join(lines) + "\n"


def case_yaml(name, description, prompt, graders, earlier=False, subject=None):
    """`subject` is (the rule the case is for, the names of the checks that hold it): one to three, each a check of the case."""
    if subject:
        missing = [check for check in subject[1] if check not in [grader["name"] for grader in graders]]
        if missing or not 1 <= len(subject[1]) <= 3:
            raise ValueError(f"{name}: a case has one to three subject checks, each a check of its own: {missing or subject[1]}")
        return case_yaml(name, description, prompt, graders, earlier) + subject_line(*subject)
    quoted = json.dumps
    out = ['schema_version: "1.1"', f"name: startup-{name}", f"description: {quoted(description)}",
           "tags: [startup]", "context:", "  scaffold_script: scaffold.sh",
           *(["  history_file: history.jsonl"] if earlier else []), "execution:",
           f"  prompt: {quoted(prompt)}", "  max_turns: 15", "  timeout_seconds: 300",
           "  allowed_tools: [Read, Glob, Grep, Bash, Write, Edit]", "runs: 3", "graders:"]
    for grader in graders:
        out.append("  - " + quoted(grader))
    return "\n".join(out) + "\n"


def write(path, text, executable=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    if executable:
        path.chmod(0o755)


HOOK = """#!/bin/sh
# Hands the session the startup report of the made-up machine it was started on.
# The start skill runs this again from the session's own shell, which is not told where the plugin is.
root="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
report="%s/$(pwd -P | tr '/ ' '__')"
[ -f "$report" ] || report="$(pwd -P)/%s/report.txt"
[ -f "$report" ] || exit 0
data="${CLAUDE_PLUGIN_DATA:-$HOME/.kd-dev-team}"
[ ! -f "$(pwd -P)/.cache/kd-data/planning-folders" ] || data="$(pwd -P)/.cache/kd-data"
[ "${1:-}" = table ] || sed -e "s|@STARTUP@|$root/startup|g" -e "s|@DATA@|$data|g" "$report"
""" % (REPORTS, STATE)


def report_text(machine, said):
    """A case's report as it is kept: what only the run knows is left as a mark, which the scaffold fills in where the run starts.

    Every stage's builder writes its reports through this. Those of stages 1 to 14 used to keep the plugin's and the data folder's
    places as marks and nothing else, so a case set inside a VM told its session the name of a VM and the path of a project that
    were the builder's own temporary ones (in the line that says how a folder is copied out of the VM),
    and no two builds of such a case were the same.
    """
    mine = machine.run("machine.sh", "name").stdout.strip()
    report = said.replace(str(STARTUP), "@STARTUP@").replace(machine.data.as_posix(), "@DATA@")
    if mine:
        report = report.replace(mine, "@VM@")
    # A folder beside the project is named by its full path, known only where the run starts.
    return report.replace(machine.project.as_posix(), "@PROJECT@")


ROOT = HERE.parents[2]


def _make_plugin():
    """The script that assembles the plugin (`e2e/make_plugin.py`): what is adopted, and what goes with the build's text."""
    spec = importlib.util.spec_from_file_location("make_plugin_of_startup", ROOT / "e2e" / "make_plugin.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def guarded(plugin):
    """Add to a built arm the hook that runs before each shell command, with its script."""
    hooks = plugin / "hooks" / "hooks.json"
    told = json.loads(hooks.read_text(encoding="utf-8"))
    told["hooks"]["PreToolUse"] = [{"matcher": "Bash|Write", "hooks": [{"type": "command", "command": (
        'for p in python3 python; do command -v "$p" >/dev/null 2>&1 && exec "$p" -I "${CLAUDE_PLUGIN_ROOT}/startup/allow.py"; done; exit 0')}]}]
    write(hooks, json.dumps(told, indent=2) + "\n")
    shutil.copy(STARTUP / "allow.py", plugin / "startup" / "allow.py")


def main(table=False):
    """The bare arm in plugin/; with table=True the same cases in plugin-table/, the hook adding the table."""
    plugin = HERE / ("plugin-table" if table else "plugin")
    shutil.rmtree(plugin, ignore_errors=True)
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(
        {"name": "kd-startup-trial-table" if table else "kd-startup-trial", "version": "0.0.1",
         "description": "Stage 0's test only: one hook that hands a session the startup report."}, indent=2) + "\n")
    write(plugin / "hooks" / "hooks.json", json.dumps({"hooks": {"SessionStart": [{"hooks": [
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" report'},
        # The table is a hook of its own: one hook's output over 10,000 characters reaches a session as a 2 KB preview.
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" table'}]}]}}, indent=2) + "\n")
    write(plugin / "hooks" / "report.sh", HOOK + ('[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"\n' if table else ""),
          executable=True)
    if table:
        shutil.copy(HERE / "routing-table.md", plugin / "hooks" / "routing-table.md")
        # The one skill a user types (adopted 2026-11-30, decision 72).
        write(plugin / "skills" / "start" / "SKILL.md", (HERE / "start-skill.md").read_text(encoding="utf-8"))
    # The scripts the report names: without them the command a report gives would not exist.
    (plugin / "startup").mkdir()
    for script in [*STARTUP.glob("*.sh"), STARTUP / "tracker.jq", STARTUP / "source.py", STARTUP / "audit_read.py"]:
        shutil.copy(script, plugin / "startup" / script.name)
    # The hook that refuses a planning document written through the shell, as the released plugin carries it (decision 80).
    guarded(plugin)
    # The build, adopted with its text (2026-12-15): in the table's arm, as the released plugin carries it, its text, its scripts and the texts its
    # sessions read; and each report made as that plugin's report is, by a copy of the startup scripts with the build beside them, so that a slice
    # planned and ready to build is given the build's commands. The copy's place is written as the startup scripts' own.
    reporter = HERE / ".reporter"
    shutil.rmtree(reporter, ignore_errors=True)
    if table:
        built = _make_plugin()
        write(plugin / "skills" / "conduct" / "SKILL.md", (ROOT / built.SKILLS["conduct"]).read_text(encoding="utf-8"))
        for each in built.carried():
            if each.startswith(("build/", "steps/")):
                write(plugin / each, (ROOT / each).read_text(encoding="utf-8"))
        shutil.copytree(STARTUP, reporter / "startup", ignore=shutil.ignore_patterns("test_*", "standin*", "__pycache__"))
        write(reporter / "skills" / "conduct" / "SKILL.md", "---\nname: conduct\n---\n")
        write(reporter / "build" / "steer.py", "")
    cleanup = _Cleanup()
    for name, description, make, prompt, graders in scenarios():
        machine = standin_machine.Machine(cleanup)
        make(machine)
        done = machine.run((reporter / "startup" / "report.sh").as_posix()) if table else machine.run("report.sh")
        if table:
            done.stdout = done.stdout.replace(str(reporter / "startup"), str(STARTUP))
        assert done.returncode == 0 and ("REFUSED" in done.stdout) == (name == "19-a-part-not-read"), \
            (name, done.stdout, done.stderr)
        mine = machine.run("machine.sh", "name").stdout.strip()
        report = report_text(machine, done.stdout)
        # The made-up machine's home, where a record is kept inside a VM: the VM tool's own user's.
        report = report.replace(machine.root.as_posix() + "/.kd-dev-team", "/home/agent/.kd-dev-team")
        assert str(machine.root) not in report, (name, report)
        case = plugin / "evals" / name
        write(case / "report.txt", report)
        write(case / "case.yaml", case_yaml(name, description, prompt, graders + always(name), name in EARLIER, SUBJECT[name]))
        if name in EARLIER:
            write(case / "history.jsonl", history(EARLIER[name]))
        write(case / "scaffold.sh", scaffold(machine), executable=True)
        if "\nTracker\n" in report:
            machine.set("gh/summary", report.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        for tool in TOOLS:
            if not (machine.bin / tool).exists():
                machine.set(f"absent/{tool}", "")
        for path in sorted(machine.state.rglob("*")):
            if path.is_file() and path.name != "calls.log":
                write(case / "state" / path.relative_to(machine.state),
                      path.read_text(encoding="utf-8").replace(mine, "@VM@"))
        for path in sorted(machine.project.rglob("*")):
            if path.is_file() and ".git" not in path.relative_to(machine.project).parts:
                write(case / "project" / path.relative_to(machine.project), path.read_text(encoding="utf-8"))
        print(f"{name}: {len(graders + always(name))} checks")
    cleanup.run()
    shutil.rmtree(reporter, ignore_errors=True)


if __name__ == "__main__":
    main(table="--table" in sys.argv[1:])
