#!/usr/bin/env python3
"""The script that conducts a slice's build: step 0 by a session, the cut into steps by a session (or written by hand) checked and kept, then one
builder after another, a step each; and the end of the slice, from the end's scripts to the checks before its pull request.

    python3 -I conduct.py next SLICE                     where the build stands, from its records alone: which of the start, step 0, the cut, the steps,
                                                         the end and the pull request is done, which is next, and the exact command for it. It runs
                                                         nothing. Outside the VM it can ask only for the register, and says to ask again inside
    python3 -I conduct.py step0 SLICE --command COMMAND  step 0 by one session (COMMAND, its text `steps/17-build/eval/step0-text.md` filled and on its
                                                         standard input, in the project's folder): the manifest and its lockfile, the checks behind one
                                                         command, the workflow, one trivial test, a product that starts, `start.py step0`'s proofs and the
                                                         gate's commit, and `test-one` proven. Then checked from the records alone; it is never started
                                                         again on its own
    python3 -I conduct.py cut SLICE --command COMMAND    the cut by one session (its text `cut-text.md`), which writes it as FILE below in its own folder;
                                                         then checked and kept as `cut SLICE FILE` keeps one
    python3 -I conduct.py cut SLICE FILE                 check the cut a session wrote (FILE, below) and keep it as the build's: two to eight steps,
                                                         each naming the register's rows it holds, and every row in one step, never none or two.
                                                         Where the stack picks the journeys (`For: journeys`), one step more is appended by
                                                         script after the cut's own and outside its count: the journeys' step, its rows the
                                                         journeys `.kd/journeys.json` draws (`J1`, ...), `"journeys": true`; its session is
                                                         handed `journey-text.md` (and where this plugin holds none yet, the build stops for
                                                         the owner with that said), opened by `builder.py step SLICE N --journeys`
    python3 -I conduct.py run SLICE --command COMMAND [--audit] [--again] [--way principles|protocol]
                                                         for each step of the cut not yet committed, in order: start a builder session (COMMAND, a shell's
                                                         line, run in the project's folder, the builder's adopted text `shape-text.md` filled from the
                                                         build's records on its standard input), wait for it to end, and see that the step's gate committed
                                                         it as the cut says. With --audit, the audit is then run on that commit: where its copies of the
                                                         product are kept apart (`apart.py`), beside the next step's session, every audit finished and
                                                         its findings counted before every step is said committed and audited; else before the next
                                                         session. Run again, it finishes any audit begun and not finished. A step left open from the
                                                         plan as it was (the register made again since it was opened, or its rows not the cut's) is
                                                         set aside and opened again with the cut's rows by script before its session (`builder.py
                                                         reopen`), said in a line; where something is in the way (a change of the product's code or
                                                         tests in no commit, a gap, a cut not made again), it stops and says what. A step a session
                                                         left open with its work in it (ended at its ceiling, or without a commit: `left_open`) is
                                                         closed first: where nothing lacks that can be seen without a run (every row's own test seen
                                                         red and then green, or a gap recorded, and nothing the gate's checks refuse), by its gate,
                                                         run by this script with a message drawn from its rows (`message_of`: "Step N holds A, B, C
                                                         and K more; D waits on a gap"); else by one builder session started again for it, told so
                                                         (`open_words`, as `[[open step]]` and `KD_OPEN_STEP`). A second session started again for
                                                         the same step is never started on its own: it stops for the owner, and --again is their
                                                         word for one more. Stops at the first thing it cannot handle, and says it in plain words,
                                                         for the owner's session
    python3 -I conduct.py fix SLICE FINDING... --command COMMAND [--audit]
                                                         the fix (stage 22): one fixer session (COMMAND, handed the next step's number and the FINDINGs
                                                         as `KD_STEP` and `KD_ROWS`), which opens that step with `builder.py step SLICE N --fix
                                                         FINDING ...`; its gate's result checked as a step's is, the step a fix holding the FINDINGs;
                                                         with --audit, the audit then run on its commit, as on any step's. Once the end's
                                                         readers have read (with --audit), a further round goes through the end's own fixer,
                                                         handed its text, and says what it fixed and what it left as an issue: a finding whose
                                                         fixer met a gap is left, as at the end (below), and its exit is 0
    python3 -I conduct.py red SLICE [FILE] --command COMMAND
                                                         a red round of the pull request's check, fixed in the VM. FILE is `red-R.txt` as `request.py
                                                         watch` wrote it: where the VM reaches the code host, `watch` runs there and keeps it in the
                                                         build's folder, and FILE is left out (the round watched last, `red-R.txt` of the highest R
                                                         there, is read where it is); else it was written on the owner's machine and copied into the
                                                         VM by the VM tool from there (`sbx cp DEST/red-R.txt VM:PATH`, any PATH). Its failing lines become one finding, `red-R:1`, kept as
                                                         building/SLICE-NAME/red-R.jsonl; one fixer for it, as the end's (its text filled, its gate,
                                                         the audit), who records the code host's red with `builder.py red SLICE --check red-R:1` where
                                                         nothing here shows it; then what the fix weakens (a test deleted or asserting less, a check
                                                         loosened: `request.py`'s `weakened`), said, and a no where anything does. A fixer that meets a
                                                         gap leaves it as an issue. Then `write`, `out`, `open` and `watch` again
    python3 -I conduct.py bring SLICE                    after a builder's gap was settled by planning and the plan merged again on the code host: the
                                                         default branch fetched from the code host (`origin`, over https, which the VM reaches) and merged
                                                         into the build's branch, so that the register can be made again from the plan as merged (`start.py
                                                         register`). Refused where a step is open (it is closed first, by `run`, and the refusal
                                                         says so with the command), where the tree holds what no commit does, and where the merge
                                                         meets a conflict (it is taken back, and the conflict looked at by hand). `next` names it
                                                         where a gap stands, no step is open with its work in it, and the plan on the code host, as
                                                         last fetched, is newer than the branch's
    python3 -I conduct.py end SLICE --command COMMAND [--light] [--kept KEPT] [--advisories FILE] [--readers NAMES] [--no-fix] [--again]
                                                         the end of a built slice (stages 18 to 22), each session through COMMAND, and it stops where
                                                         the pull request is to be written (below). Run again after any stop, it goes on from what its
                                                         records hold, and repeats no session that ended and no script on a head it has read. --light:
                                                         two cold readers, not three (a slice that adds no outside system, no lasting thing, no stored
                                                         data and no secret; the owner's or planning's word, not this script's). --kept and --advisories
                                                         are `end.py all`'s. --readers NAMES (`cold-1,cold-3,structure`) and --no-fix:
                                                         a reading alone, for a comparison (`e2e/arms.py`): those readers only, no
                                                         fixer, nothing matched or checked after them, a gap or a script's refusal said
                                                         and read past. --again: the owner's word for two more mends of the checks
                                                         before the pull request, where two did not make them hold (step 11)

SLICE is the slice's folder, for example planning/slice-001.

The end, in its order (`design/build-phase.md`, sections 5 to 7):

1. `end.py all` on the slice as it stands. A grave finding of the scripts, or a check refused, stops the end before any session is paid for.
2. The readers, each a fresh session, side by side: three cold readers (two with --light), the walk, the angle readers (tests, code, structure,
   security, reliability, and accessibility where the slice has a screen). Each in a room of its own outside the project, at a port of its own: a
   copy of the project as it stands, its port moved to the room's in no commit (a cold reader's, its cold copy, `read.py cold`), with the stack's
   install run there for every kind that runs code but the cold reader, who follows the README; for the walk, security, reliability and
   accessibility, the product started there emptied, by the register's `start` with its made-up settings, and stopped after the session. The rooms
   share the machine's network (a session reaches its model's service through it), so each holds ports of its own: the product's, and each port the
   tests' fakes bind or the made-up settings name (`sessions.bound_by`), moved in the room's copy. Not covered: a port the tests build at run time,
   or name in a kind of file `bound_by` does not read. No room
   holds the build's `read/` or another session's record. The tests reader's text is handed, first, each step's audit (the changes no test
   noticed) and the slice's tests measured (`end.py tests`), so that it reads the survivors and makes no mutation pass of its own (`read.py
   handed`). Each file checked by `read.py findings` or `read.py walk`, however its session ended: what a reader wrote before it was ended at a
   ceiling is kept and used where it passes. One that does not pass is run once more, then said as failed, and the end goes on without it; what
   it was to read is then said read by no one, by name and how each try ended, in the readers' check before the pull request, at the top of its
   text and in where the build stands (`request.py`'s `unread`, which `next` and `steer.py next` print).
3. The matching, by its session (none where no reader found anything), checked by `read.py match`.
4. The leads tried once, by one session on the running product (none where nothing is to be tried), checked by `fix.py leads`; then the
   sorting, by one session handed only the confirmed findings (none where none is), checked by `fix.py sort`. A file of either that does not
   pass twice stops the end.
5. What went to the fix: one fixer (`fix`, its text on its standard input), its gate's result checked and the audit run on its lines; the fix read
   once by a fresh reader (`fix-read-N.jsonl`); `end.py all` again. A second fix only for what the first broke, which the fix's reader ran; its
   gate's result checked and its lines audited, `end.py all` again, and not read: then it stops. A finding whose fixer met a gap is not sent back
   to planning: it is left (its gap kept as `left`, said with the fixer's words and the stage that would have to decide it), and stands as an issue
   that names that stage, or goes to the owner where grave; a fix step left open holding only such findings is taken out, and the end goes on in
   the same run. A gap a builder met during the steps still goes to planning. A fixer is never started again on its own: a fix step left open for
   another reason, or never opened, stops the end, with what to do. Where the plan was drawn again since a finding was left (the owner held the
   slice for it), one fixer more takes it up.
6. A late walk: where the walks kept leave items of the register unlisted (the plan drawn again during the end added them, and fix steps built
   them), one walk more handed only those (`walk-2`, its file `read/walk-2.jsonl` beside the first, checked as a walk is). What it finds stands as a
   fix's reader's finding does. None where every item is listed. Looked for again before each run of the checks at 11, so that an item a mend or a
   commit after the end added is walked late by the end `next` names, never by hand (met in two real builds, 2026-12-22).
7. Nothing stale is carried: where a fix step was committed after the leads were tried, every finding still standing but those that went to a
   line is tried once more on the product as it stands, by one session of the kind `lead` (`lead-again`, its file checked by `fix.py leads` and kept
   as `read/leads-again.jsonl`). One it does not reproduce is gone since the fixes. Not started again for the head it was tried at.
8. The delivered head read cold once: where a commit after the head the readers read (kept as `readers at` when they are first started) changed a
   file of the product's code or its tests, one more cold reader, `cold-head`, in a room as the other cold readers' (`read.py cold`'s copy of the
   head as it now stands, its own ports), its file `read/cold-head.jsonl`. What it ran is tried no further; what it did not run stands as a lead,
   not tried, never put to the owner. Where it found anything, the matching's kind is run once more (`matching-head`) over its findings and every
   finding still standing that is more than a line, handed only those, its groups kept as `read/groups-head.json` and read before the first
   matching's, so that one defect is one issue. Each stands as a follow-up issue labelled as found by that read; a grave one goes on to step 9.
   No fix round is started for them: the owner can hold the slice and say fix. Where nothing changed, no session, said in a line; read once, and
   never again; where it fails twice, the head is said read by no one, as any reader is.
9. Each grave defect standing without the owner's word is held against the plan's kept pages before it reaches them: one session of the kind
   `grave` (Sonnet), in a room as the sorting's (nothing running, the plan and the code readable, no `read/`), handed each such defect with its
   findings and every research document of the slice and its kept pages' folder (`fix.py`'s `research_pages`); its file `read/grave.jsonl`,
   checked by `fix.py grave` against what is written beside it (`grave-given.json`). A file that does not pass is run once more, then said as
   failed. A verdict is advice and never keeps a defect from the owner (the owner, 2026-12-16: the check's first trial said `stopped` for a truly
   grave defect in one run of three): every grave defect goes on to step 10 whatever was said, the verdict's line beside it (`stopped`: the page's
   words, and likely safe to ship with it as an issue; `reaches`: the harm can happen as claimed; `not said`: the pages do not say; failed: the
   pages were not checked). Each verdict is kept in the end's record (`grave`), with the findings it was given: a defect held once is not held again, unless a finding joined
   it since; a session that failed twice at a head is not started again there. None where no grave defect stands, said in a line.
10. A grave defect still standing (the findings grouped by the matching's groups), without the owner's word on any of its findings: the end stops
   with a list for the owner, a defect at a time, each with its findings, the line of the check of the plan's pages, and the two choices: hold the
   slice and go back, or ship with it as an issue to be taken next. Their word is kept with `request.py owner SLICE FINDING WORDS`. Nothing else
   is put to them: every other defect that stands and is more than a line is a follow-up issue, opened with the pull request (`request.py write`
   and `open`).
11. `request.py ready`, its result said. No pull request is written here: `request.py write SLICE` writes what is to be opened. Where a check says no
   for what a builder can mend (`request.py`'s `mendable`: the clean clone's install, check or tests; a journey that fails or a shown row with no
   frame; a screen that fails; a README, the workflow or `assumed.md` lacking; a grave finding of the end's scripts but a secret or the owner's
   data), a mend follows: the checks' words a finding each, `mend-N:K` (`mend-N.jsonl` in the build's folder), one fixer as at step 5 handed them
   (its text's `[[end check]]`), its step a fix committed through its gate and held by the check that said no, never by a test of its own
   (`builder.is_mend`); then `end.py all` on the head, and the checks again. Two mends at most; then the end stops for the owner with the checks'
   words (`unmended` in its record), and `end ... --again` is their word for two more. A check no builder mends is said as before (met in a real
   build, 2026-12-21: a row with no frame stopped the end, no script named a next thing, and the session edited a test and the register by hand).
   Once a reader is paid for, a grave finding of the end's scripts a builder can mend no longer stops the end at `end.py all`: the checks say it.

A session of the end is any shell's line, COMMAND, run in its room by `sessions.py room` (inside a namespace of processes of its own where the
machine can make one, `unshare`; where it cannot, as on macOS and Windows, the output and the record say the session was not kept apart, and
why), with its text on its standard input and in its environment: `KD_SESSION` (its name: cold-1, walk, security, matching, lead, sorting,
walk-N, lead-again, cold-head, matching-head, grave, fix-read-N, or for a fixer fix-N), `KD_KIND`, `KD_MODEL` (the model of its kind, from the one table, `sessions.MODELS`: Opus for the security
reader and the fixer, Sonnet for every other), `KD_MAX_MINUTES` (the one guard against a session that hung, `sessions.STALL_MINUTES`: 240 minutes
for every kind; no money's ceiling is handed), `KD_SLICE`, `KD_OUT` (the folder it writes its file in; scratch under `KD_OUT/work`) and `KD_REGISTER`; a fixer is handed
`KD_STEP` and `KD_ROWS` as `fix` hands them. A reader's shell is told to give one command five minutes (`BASH_DEFAULT_TIMEOUT_MS`,
`BASH_MAX_TIMEOUT_MS`), a fixer's five by default and thirty at most. A session past its minutes is ended, and said so; one the tool ended at a
money's ceiling (handed it by hand, never by this script) is said so.

What the end keeps, in `building/SLICE-NAME/` and in no commit: the readers' files as `read/NAME.jsonl` (the walk's as `read/walk.jsonl`, a late walk's as `read/walk-2.jsonl`), the
matching's `read/groups.json`, the leads tried as `read/leads.jsonl` (and tried again after the fixes, `read/leads-again.jsonl`), the sorting as `read/sorted.jsonl` (where `request.py` and `fix.py kept`
read them, beside the owner's `read/owner.jsonl`), the cold read of the delivered head as `read/cold-head.jsonl` and its matching as
`read/groups-head.json`, the last grave defects' file as `read/grave.jsonl`, each fix's reader's file as `fix-read-N.jsonl`; each session's text, what it printed
(`record.jsonl`, `stderr.txt`) and its room's spec in `sessions/NAME/K/`, K its try; and `end-conducted.json`, each session of the end with
its model, ceilings, cost (from the tool's own result line where the record holds one, else none), seconds, how it ended, whether it was kept
apart and whether its file held, each fix and what it was for, the head the readers read (`readers at`), the cold read of the delivered head
(`head read`: the head, whether it was made and why not, and its matching), each grave defect's verdict against the plan's pages (`grave`: the
defect, its findings, the harm, the page and its words, why, the head; and each holding that failed twice), and where the end last stopped. The fixers' sessions are steps of
`conducted.json`, as any step's.

FILE, the cut, as one session writes it along the design's parts (`design/build-phase.md`, section 4), in JSON:

    {"steps": [{"rows": ["ROW", ...], "ends with": "what runs at the end of the step, in a line"}, ...]}

The steps are numbered from 1 in the order given; step 0 is the start's. A row is named as the register names it.

The builder session is started by one seam, `session`: COMMAND, in the project's folder, with its text on its standard input and what the step is
in its environment (`KD_SLICE`, `KD_STEP`, `KD_ROWS`, a row a line, `KD_REGISTER`, `KD_SESSION` as step-N, `KD_KIND` as build, `KD_MODEL`,
`KD_MAX_MINUTES`, `KD_FAKE_PORT`, the port held for its fake of an outside system while it lasts, and `KD_OPEN_STEP`, empty but
for a session started again for a step left open, which it tells of). Its text is the builder's
adopted text, `steps/17-build/eval/shape-text.md`, with every place filled from the build's records (`builder_values`: the step, its rows and as a
shell's words, the slice, the build's folder, this folder, the helper the register names, the fake's port, and for a session started again for a
step left open, what that is); a place with no value stops the build before any session is paid for. The model is the one
table's and the minutes the one guard's (`sessions.MODELS`, `sessions.STALL_MINUTES`: the builder on Sonnet, 240 minutes whatever its step's size, no
money's ceiling; its shell gives one command five minutes by default and thirty at most, as the gate may take many minutes). Step 0's session and the cut's are started the same way,
each with its own text (`step0-text.md`, `cut-text.md`; `steps/17-build/eval/README.md` lists each one's places, what fills each, what the session
must leave, and which command checks it), `KD_OUT` its own folder of `sessions/`. This script reads nothing a session says: what a step did is read
from the register the builder's script keeps, and from git.

After each session, the gate's result is checked: the step is opened with the rows the cut gives it, committed, the branch at its commit, and
nothing left in no commit. The audit (`builder.py audit SLICE N`) is run on the commit only where --audit asks (`DECISIONS.md`, 99: it took most
of a step's minutes): its findings are kept in the step's record in the build's folder and go to the lane findings go to; they stop nothing.
Since 2026-12-15 (four and a half of a slice's five and a half hours were the audit, in the first build through the plugin on a real machine) it
tries several changes at once and runs beside the next builder session where its runs are kept apart (`Beside`, `design/build-phase.md`,
"The audit side by side"); while it runs it holds `audit-N.lock` in the build's folder, and `conducted.json` says it running, which `next` reads. A step that leaves a row waiting on a gap stops the build there: the gap goes
to its planning stage, the plan is drawn again, and the register made again, before `run` is called again.

What it keeps, in `building/SLICE-NAME/` and in no commit: `cut.json`, the cut as checked, and `conducted.json`, each step's session (its model
and ceilings, seconds, how it ended, and its cost where what it printed ends in the tool's own result line; its text and what it printed are kept
in `sessions/step-N/K/`), the gate's result as checked, and, where the audit was asked for, its findings counted; step 0's session and what its
records showed (`step 0`, kept in `sessions/step-0/K/`) and the cut's (`cut`, in `sessions/cut/K/`, with the cut it wrote).

Not held by this script, and said: that the cut follows the design's parts and that each step ends in something that runs (a session's judgement,
read by no script); how a row that waited on a gap finds its later step once the plan is drawn again (the cut is made again then, by a session or
by hand); a fix asked for alone (`fix`) before the end's readers have read, whose session is handed no text (after them it is handed the fixer's text as the end fills it); at the end, a script's own findings that are not grave (they are in the
pull request's text, from `end.json`, and are neither matched nor sorted); whether a slice is light (--light is given or not).

No model, no cost: COMMAND is whatever is given.
"""
import copy
import datetime
import importlib.util
import io
import json
import os
import pathlib
import queue
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


requesting = _load("request", _HERE / "request.py")         # and through it the other scripts of the end, one copy of each
fixing, reading, ending, builder = requesting.fixing, requesting.reading, requesting.end, requesting.builder
start, register, last = builder.start, builder.register, builder.last
sessions = _load("sessions", _HERE / "sessions.py")
planner = _load("planner", _HERE / "planner.py")

CUT, CONDUCTED, SESSIONS, THE_END = builder.CUT, "conducted.json", "sessions", fixing.END_CONDUCTED
FEWEST, MOST = 2, 8          # steps a slice is cut into
CUT_WRITTEN = "cut-written.json"     # what the cut's session writes, in its own folder of `sessions/cut/K/`, for `cut` to check
CUT_FORM = '{"steps": [{"rows": ["ROW", ...], "ends with": "what runs at the end of the step, in a line"}, ...]}'
Refused = builder.Refused


def room(stand):
    """The fewest and the most steps a cut may add to the ones that stand: where gaps have filled the slice's most, the rows left go in one step more."""
    return max(1, FEWEST - len(stand)), max(1, MOST - len(stand))


def cut(read, kept, path, out):
    """The cut a session wrote, checked against the register, and kept as the build's."""
    try:
        given = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Refused(f"the cut cannot be read as JSON ({error}): it is written as {{\"steps\": [{{\"rows\": [\"ROW\", ...], \"ends with\": \"...\"}}, ...]}}") from None
    steps = given.get("steps") if isinstance(given, dict) else None
    if not isinstance(steps, list) or not all(isinstance(each, dict) and isinstance(each.get("rows"), list) and each["rows"] for each in steps):
        raise Refused("the cut is a list of steps under \"steps\", each with the rows it holds under \"rows\", at least one: {\"steps\": [{\"rows\": [\"ROW\", ...], \"ends with\": \"...\"}, ...]}")
    stand, built = standing(read, kept)
    names = [row["name"] for row in register.criteria(kept) if row["name"] not in built]
    wrong = []
    fewest, most = room(stand)
    if not fewest <= len(steps) <= most:
        wrong.append(f"the cut has {len(stand) + len(steps)} steps" + (f", {len(stand)} of them built already" if stand else "")
                     + f": a slice is cut into {FEWEST} to {MOST}, along the design's parts"
                     + (f", and the rows left after {len(stand)} built steps go in {fewest} to {most}" if stand else ""))
    held = {}
    for number, each in enumerate(steps, after(kept) + 1):
        if not str(each.get("ends with", "")).strip():
            wrong.append(f"step {number} does not say what runs at its end (\"ends with\"): each step ends in something that runs")
        for row in each["rows"]:
            if row in built:
                wrong.append(f"step {number} names {row}, which step {built[row]} built and committed: the cut holds the rows that are left, and what is built stands")
            elif row not in names:
                wrong.append(f"step {number} names {row}, which is no row of the register")
            held.setdefault(row, []).append(number)
    wrong += [f"{row} is in steps {', '.join(map(str, at))}: a row is in one step" for row, at in held.items() if len(at) > 1]
    wrong += [f"{row} is in no step: every row of the register" + (" that is not built" if stand else "") + " is in one" for row in names if row not in held]
    if wrong:
        print("\n".join(f"- NO: {each}" for each in wrong), file=out)
        print("The cut is refused: nothing is kept. It is written again, each line above put right.", file=out)
        return 1
    kept_cut = {"cut": 1, "plan": kept["plan"], "at": start.now(),
                "steps": [*stand, *({"step": str(number), "rows": list(dict.fromkeys(each["rows"])), "ends with": each["ends with"].strip()}
                                    for number, each in enumerate(steps, after(kept) + 1))]}
    drawn = journeys_drawn(read, kept)
    if drawn:
        kept_cut["steps"].append({"step": str(after(kept) + len(steps) + 1), "rows": list(drawn), "journeys": True, "ends with": JOURNEYS_END})
    start.write(read["made"] / CUT, json.dumps(kept_cut, indent=2, ensure_ascii=False) + "\n")
    for each in kept_cut["steps"]:
        print(f"- step {each['step']}: {', '.join(each['rows'])}; it ends with: {each['ends with']}", file=out)
    print(f"The cut is kept: {len(kept_cut['steps'])} steps, every one of the register's {len(names) + len(built)} rows in one"
          + (f" ({len(stand)} steps built already, which stand; {len(names)} rows were left to cut)" if stand else "")
          + (f", and the journeys' step after them, appended by script: {len(drawn)} journeys of {start.JOURNEYS}, outside the cut's count" if drawn else "") + ".", file=out)
    return 0


JOURNEYS_END = "every journey runs in a real browser and leaves its video and its trace"


def journeys_drawn(read, kept):
    """The journeys the journeys step will hold, as `.kd/journeys.json` draws them from the plan as it stands (the same function the start draws it
    with), where the stack picks the journeys and no journeys step is committed yet; {} otherwise. Appended to the cut by script, after the cut's own
    steps and outside their count: a journey crosses several steps' rows, so it is written once they are built (`design/build-phase.md`)."""
    if not start.journeys_of(read) or any((held.get("way") == "journeys" and held.get("commit")) for held in (kept.get("steps") or {}).values()):
        return {}
    return start.journeys.flows(start.screens.states_words(read["readiness"]["screened"]), register.criteria(kept))


def standing(read, kept):
    """([each step the gate has committed, as the cut keeps it], {a row it built: its step}). A cut made again after a gap went back to planning holds
    the rows that are left, among them a row that waited on the gap; what is built stands, under its own number (met on 2026-12-14: a second cut
    dealt every row again, and the builder's script refused its step 2, whose rows step 1 had built)."""
    try:
        said = {each["step"]: each.get("ends with", "") for each in json.loads((read["made"] / CUT).read_text(encoding="utf-8")).get("steps", [])}
    except (OSError, ValueError, AttributeError, KeyError, TypeError):
        said = {}
    stand, built = [], {}
    again = {row["name"] for row in register.criteria(kept) if not row.get("stamps")}   # a row the plan changed starts again with no stamp: it is left
    now = {row["name"]: row.get("mark") for row in register.criteria(kept)}
    for number, held in sorted((kept.get("steps") or {}).items(), key=lambda each: int(each[0])):
        if not held.get("commit"):
            break
        if held.get("way") in ("fix", "journeys"):
            continue
        stand.append({"step": number, "rows": list(held["rows"]), "ends with": said.get(number) or "built and committed"})
        if builder.principled(held):
            # The principles way writes no stamps (met in the owner's build on 0.1.27: after the register was made again, every row its steps built
            # read as unbuilt). A row it built stands unless the plan changed it: its mark as the step's commit kept it, or, for a step committed
            # before that was kept, as the plan stood at that commit.
            then = held.get("marks") or start.row_marks_at(read, held["commit"])
            changed = {row for row in held["rows"] if then.get(row) != now.get(row)}
        else:
            changed = again
        built.update({row: number for row in held["rows"] if row not in held.get("waits", []) and row not in changed})
    return stand, built


def after(kept):
    """The number of the last step committed, a fix step of the slice's end among them: the steps a cut adds are numbered after it."""
    return max([int(number) for number, held in (kept.get("steps") or {}).items() if held.get("commit")], default=0)


def the_cut(read, kept):
    path = read["made"] / CUT
    try:
        held = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise Refused("there is no cut yet: the slice is cut into steps first (`conduct.py cut SLICE FILE`)") from None
    if held.get("plan") != kept["plan"]:
        raise Refused("the plan was drawn again after the cut was made: the cut is made again first (`conduct.py cut SLICE FILE`), its rows as the register names them now")
    return held["steps"]


def session(command, project, environ, folder=None, given=None, minutes=None):
    """The seam: one builder's or fixer's session, started and waited for. (how it ended, or None where it was ended at its minutes' ceiling; its seconds).
    Where `folder` is given, what the session prints is kept there as `record.jsonl` (and `stderr.txt`), its text `given` handed on its standard input,
    and it is ended at `minutes`. The unit tests put a stand-in here."""
    if folder is None:
        began = time.monotonic()
        done = subprocess.run(command, shell=True, cwd=project, env=environ, stdin=subprocess.DEVNULL)
        return done.returncode, round(time.monotonic() - began, 1)
    pathlib.Path(folder).mkdir(parents=True, exist_ok=True)
    code, seconds, _wall = sessions.session(command, project, environ, pathlib.Path(folder), minutes, given)
    return code, seconds


def of_the_record(folder, code=0):
    """{cost usd, how, why} of a session kept in `folder`, read from the tool's own result line in its record where it holds one."""
    path = pathlib.Path(folder) / "record.jsonl"
    record = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    cost, turns, _result = sessions.spent(record)
    how, why = sessions.ended(code, record)
    return {"cost usd": cost, "turns": turns, "how": how, "why": why}


def as_committed(read, machine, kept, step):
    """What is wrong with the gate's result for a step of the cut, a line each: none where the step is opened with the cut's rows, committed by the
    gate, the branch at that commit, and nothing left in no commit."""
    held = kept.get("steps", {}).get(step["step"])
    if not held:
        return [f"step {step['step']} was never opened: the session ended before `builder.py step`"]
    wrong = []
    if sorted(held["rows"]) != sorted(step["rows"]):
        wrong.append(f"step {step['step']} was opened with {', '.join(held['rows'])}, and the cut gives it {', '.join(step['rows'])}")
    if not held.get("commit"):
        wrong.append(f"step {step['step']} is not committed: its gate made no commit before the session ended")
        return wrong
    head = machine.git("rev-parse", "HEAD")[1].strip()
    if head != held["commit"]:
        wrong.append(f"the branch is at {head[:7]}, and the gate committed step {step['step']} at {held['commit'][:7]}: something was committed or moved after the gate")
    loose = builder.not_committed(read, machine, kept)
    if loose:
        wrong.append(f"{len(loose)} files are changed and in no commit after the step's gate (the first: {loose[0][3:]})")
    return wrong


def principles_script():
    """The principles way's script, loaded once, as a step's after-commit is made by it."""
    if not PRINCIPLES_LOADED:
        PRINCIPLES_LOADED.append(_load("principles", _HERE / "principles.py"))
    return PRINCIPLES_LOADED[0]


PRINCIPLES_LOADED = []


def keep(read, record):
    start.write(read["made"] / CONDUCTED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")


def session_folder(read, name):
    """Where a session's record is kept, in the build's folder: `sessions/NAME/K`, K the first number not yet taken."""
    folder = read["made"] / SESSIONS / name
    number = 1
    while (folder / str(number)).exists():
        number += 1
    return folder / str(number)


def conducted(read, machine, step, command, said, audited, out, given=None, more=None, minutes=None):
    """One session for one step, its gate's result checked, and the audit run on its commit where it is asked for: (the register as the session left it,
    why the build stops, or '' where it goes on). What was done is kept in `said`, and what the session printed in `sessions/step-N/K/` of the build's
    folder, with what it cost where its record gives it. `given` is the session's text, `more` what else its environment is handed, `minutes` its ceiling."""
    environ = {**machine.environ, "KD_SLICE": start.relative(read, read["folder"]), "KD_STEP": step["step"], "KD_ROWS": "\n".join(step["rows"]),
               builder.REGISTER_AT: str(read["register"]), **(more or {})}
    folder = session_folder(read, f"step-{step['step']}")
    if given is not None:
        start.write(folder / "text.md", given)
    code, seconds = session(command, read["project"], environ, folder=folder, given=given, minutes=minutes)
    said.update(ended=start.now(), session={"ended": code, "seconds": seconds, **of_the_record(folder, code), "kept in": start.relative(read, folder)})
    if code is None:
        print(f"- the session was ended at its ceiling of {minutes} minutes: {start.relative(read, folder)} keeps what it printed", file=out)
    return gate_checked(read, machine, step, said, audited, out)


def gate_checked(read, machine, step, said, audited, out):
    """The gate's result for a step checked once its session ended, or once its gate was run by script, and the audit run on its commit where it is
    asked for: (the register as it stands, why the build stops, or '' where it goes on)."""
    try:
        kept = register.load(read["register"])
    except register.Unreadable as error:
        return None, f"the register is not as the builder's script wrote it ({error}): what the session did cannot be read"
    held = kept.get("steps", {}).get(step["step"])
    if held and held.get("commit") and builder.principled(held) and builder.not_committed(read, machine, kept) \
            and machine.git("rev-parse", "HEAD")[1].strip() == held["commit"]:
        # What the session changed after its step's commit is committed on that step by script, not left to stop the build (met in the owner's build
        # on 0.1.27, a line of a document after step 8's commit). Refused as any commit is where its check does not hold.
        why = principles_script().after_commit(read, machine, kept, step["step"], out)
        if why:
            print(f"- what step {step['step']}'s session changed after its commit is not committed: {why}", file=out)
        kept = register.load(read["register"])
        held = kept.get("steps", {}).get(step["step"])
    wrong = as_committed(read, machine, kept, step)
    if held and step.get("fix") and builder.way_of(held) != "fix":
        wrong.append(f"step {step['step']} was opened as no fix: a fix is opened with `builder.py step SLICE {step['step']} --fix FINDING ...`")
    said["gate"] = {"holds": not wrong, "wrong": wrong}
    if wrong:
        return kept, "the gate's result is not as " + ("the fix asks" if step.get("fix") else "the cut says") + ":\n" + "\n".join(f"- {each}" for each in wrong)
    said["gate"].update(commit=held["commit"], waits=held.get("waits", []))
    print(f"- the gate committed step {step['step']} at {held['commit'][:7]}" + (f"; waiting on a gap: {', '.join(held['waits'])}" if held.get("waits") else ""), file=out)
    if audited:
        said["audit"] = audit_said(read, machine, kept, step["step"], out)
        if "findings" not in said["audit"]:
            return kept, f"the audit of its commit could not be run: {said['audit']['refused']}"
    return kept, ""


AUDITING = "audit-{number}"       # the lock an audit holds in the build's folder while it runs (`audit-N.lock`): `next` reads it


def audit_said(read, machine, kept, number, out, slots=None):
    """The audit of a step's commit, run now (`builder.py audit`, with the workers `slots` gives, all of them where none is given): what
    `conducted.json` keeps of it, its findings counted, or why it could not be run or was stopped. It holds `audit-N.lock` while it runs."""
    lock = sessions.hold(AUDITING.format(number=number), read["made"])
    try:
        code = builder.audit(read, machine, kept, number, out, slots)
    except (Refused, start.Refused) as error:
        return {"refused": str(error)}
    finally:
        if lock is not None:
            lock.close()
    if code != 0:
        return {"refused": "it was stopped before every change was made; what it made is kept, and `run` called again finishes it"}
    record = json.loads(builder.audit_file(read, number).read_text(encoding="utf-8"))
    return {"findings": len(record["findings"]), builder.NO_UNIT: len(record.get(builder.NO_UNIT) or {}),
            "kept in": start.relative(read, builder.audit_file(read, number))}


def unfinished(record, number):
    """Whether the audit of a step was begun and has not counted its findings: running, stopped, or refused."""
    said = ((record.get("steps") or {}).get(number) or {}).get("audit")
    return said is not None and "findings" not in said


class Beside:
    """The audits of the steps' commits on a thread of their own, one after another, each beside the next step's builder session, whose builder
    neither waits for it nor needs it. Only where the audit's commands are kept apart (`builder.isolation`): each copy of the product it starts
    listens in a network namespace of its own, so none meets the builder's own. While a session runs, the audit has three quarters of its workers (`lend`),
    since the builder runs the tests too. What each audit said is printed, and kept in `conducted.json`, as it is collected, on the conducting
    thread alone: `collect` after each step, `finish` before `run` ends, however it ends."""

    def __init__(self, read, machine):
        self.read, self.machine = read, copy.copy(machine)      # a machine of its own: the conducting thread changes its own's environment for a moment
        self.slots, self.waiting, self.done, self.thread = builder.Slots(), queue.Queue(), queue.Queue(), None

    def add(self, said, number, kept):
        said["audit"] = {"running": True, "began": start.now()}
        if self.thread is None:
            self.thread = threading.Thread(target=self.work, daemon=True)
            self.thread.start()
        self.waiting.put((number, copy.deepcopy(kept)))

    def work(self):
        while True:
            given = self.waiting.get()
            if given is None:
                return
            number, kept = given
            said = io.StringIO()
            try:
                found = audit_said(self.read, self.machine, kept, number, said, self.slots)
            except Exception as error:     # noqa: BLE001 - said, and kept as the audit's: the build goes on, and `run` called again runs it again
                found = {"refused": f"it stopped on an error ({error!r})"}
            self.done.put((number, said.getvalue(), found))

    def collect(self, record, out):
        while True:
            try:
                number, said, found = self.done.get_nowait()
            except queue.Empty:
                return
            print(said.rstrip(), file=out) if said.strip() else None
            record["steps"].setdefault(number, {})["audit"] = found

    def finish(self, record, out, halt=False):
        """Every audit given is ended and collected: let finish, or with `halt` (the conductor itself stopped) each worker's change finished and
        recorded and no other made, the rest left to `run` called again."""
        if halt:
            self.slots.stop.set()
        if self.thread is not None:
            self.waiting.put(None)
            self.thread.join()
            self.thread = None
        self.collect(record, out)


def fix(read, machine, kept, findings, command, out, audited=False, text=None, more=None, minutes=None, rows_too=()):
    """One fixer session for the findings that go to the fix (stage 22): the next step, opened by the session with `builder.py step SLICE N --fix
    FINDING ...`, checked as a step's gate is, and audited on its commit where it is asked for, as any step is. `text`, where the end hands one, is the
    fixer's text with its places filled (a function of the step's number), handed on its standard input."""
    if not command.strip():
        raise Refused("no fixer session is named: fix SLICE FINDING ... --command COMMAND, COMMAND the shell's line that starts one")
    wrong = [name for name in findings if not builder.FINDING.fullmatch(name)]
    if wrong or not findings:
        raise Refused(f"{', '.join(wrong) or 'no finding'} is not a confirmed finding's name: its reader's file's name, a colon and its line (`fix SLICE cold-1:3 --command ...`)")
    steps = kept.get("steps") or {}
    open_ = [number for number, held in steps.items() if not held.get("commit")]
    if open_:
        raise Refused(f"step {open_[0]} is open and not committed: its gate comes first, then the fix")
    number = str(max(map(int, steps or {"0": None})) + 1)
    record = conducting(read)
    if builder.way_of_build(record) == "principles":
        # A fix of the principles way is held to that way's commit (met in the owner's build on 0.1.27: the fixes were gated the protocol's way, and
        # refused 95 times over the marks of files they never touched): opened by script, marked as built that way, no audit of its own.
        opened = io.StringIO()
        builder.step(read, machine, kept, number, [builder.FIX, *findings], opened)
        kept = register.load(read["register"])
        kept["steps"][number]["principles"] = True
        # The rows the planner's answer to a finding added to the plan are built by the fix of that finding, and held by its step (met in the owner's
        # build on 0.1.27: held by no step, the request's check refused them).
        kept["steps"][number]["rows"] += [row for row in rows_too if row not in kept["steps"][number]["rows"]]
        register.save(read["register"], kept)
        audited = False
    said = record["steps"][number] = {"rows": list(findings), "fix": True, "began": start.now()}
    print(f"step {number}, a fix ({', '.join(findings)}): a fixer session is started", file=out)
    _kept, why = conducted(read, machine, {"step": number, "rows": list(findings), "fix": True}, command, said, audited, out,
                           text(number) if text else None, more, minutes)
    keep(read, record)
    if why:
        print(f"The fix stops at step {number}: {why}", file=out)
        return 1
    print(f"The fix is committed{' and audited' if audited else ''}: step {number}.", file=out)
    return 0


def conducting(read):
    """`conducted.json` as kept, or a new one."""
    path = read["made"] / CONDUCTED
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {"conducted": 1, "steps": {}}


def of_kind(kind, name):
    """(the model of a kind of session, its minutes' guard, what its environment is handed of them): the one table, `sessions.MODELS`, and the one
    guard of every kind (`sessions.STALL_MINUTES`). No money's ceiling: none is handed."""
    model = sessions.MODELS[kind]
    minutes = sessions.STALL_MINUTES
    return model, minutes, {"KD_SESSION": name, "KD_KIND": kind, "KD_MODEL": model, "KD_MAX_MINUTES": f"{minutes:g}",
                                      "BASH_DEFAULT_TIMEOUT_MS": str(sessions.SHELL_WAIT_DEFAULT), "BASH_MAX_TIMEOUT_MS": str(sessions.SHELL_WAIT)}


def port_of(kept):
    """The port of the register's address, or None."""
    address = (kept["entries"].get("address") or {}).get("value", "")
    try:
        return urllib.parse.urlsplit(address).port if address else None
    except ValueError:
        return None


def a_port(kept, what):
    """(a port no run holds and nothing answers at, held while the session lasts; its lock), never the product's own. Refused where none is free."""
    try:
        ports, locks = sessions.claim(count=1, never=tuple(each for each in (port_of(kept),) if each))
    except sessions.Taken as error:
        raise Refused(f"{error}: no port could be held for {what}; runs that are over are left to end, and the command is run again") from None
    return ports[0], locks


def common_values(read, kept):
    """What every text of the build may mark, filled from its records: the slice, the build's folder, the scripts' folder, the helper (the register's),
    the files every commit holds, and the stack's commands as the hand-over holds them."""
    return {"slice": start.relative(read, read["folder"]), "made": start.made_in(read), "scripts": _HERE.as_posix(), "helper": start.helper_said(kept),
            "entries": start.ENTRIES, "shown words": start.SHOWN_WORDS, **start.stack_values(read),
            **{name: start.command_of(read, name) or f"(none: the stack names no `{name}` command)" for name in ("check", "test")},
            **journey_places(read, kept), **method_places(read, kept)}


def method_places(read, kept):
    """The places of the build's texts that differ between a build whose stack picks the running product's client (the owner's method of
    2026-12-17) and one planned before it (the helper that drives pages laid, or none), each filled with the whole sentence or clause that applies
    to this build, or with nothing: so one text reads right for both, and no `(none: ...)` stands in the middle of a sentence. A place that holds
    a whole line (`journey settings`, `trivial tests`, `helper laid`) takes its line with it where it is empty (`sessions.fill`).

    `own test`, `units held`, `page read`, `as read`, `no browser`: the builder's (`shape-text.md`); `the way it went`, `markup read`, `fix units`:
    the fixer's (`fix-text.md`); `picks handed`, `journey commands`, `journey settings`, `workflow browser`, `trivial tests`, `helper laid`,
    `trivial paths`, `running entries`, `step zero proof`: step 0's (`step0-text.md`)."""
    client, parser, tool = start.client_of(read), start.parser_of(read), start.journeys_of(read)
    named = lambda pick: f"`{pick['pick']}`"   # noqa: E731
    test, check, scripts, slice_ = (start.command_of(read, "test") or "the stack's test command"), (start.command_of(read, "check") or "the one check command"), \
        _HERE.as_posix(), start.relative(read, read["folder"])
    if not client:
        helper = (kept or {}).get("helper") or {}
        laid = helper.get("uses", "")
        return {"own test": "Where a person meets the row, the test goes through the running product; where no person does, it imports the code",
                "units held": " The gate refuses a unit test that goes through the product",
                "page read": "a test through the running product goes through the page and its words, at the address the test started it at"
                             + (f", with the helper `{laid}`" if laid else ""),
                "as read": "through the helper" if laid else "through the page as the product serves it",
                "no browser": "What only a browser can show is left to the walk of the slice at the end of the build.",
                "the way it went": "through the running product" + (f" with the helper `{laid}`" if laid else "") + " where a person meets it, by importing the code "
                                   "where none does",
                "markup read": ("through the helper" if laid else "through the page as the product serves it") + ", and where the defect is one only a "
                               "browser shows (a style, a size) the test holds the one property the finding names and no more of the rule",
                "fix units": "", "unit floor": f"{builder.UNIT_FLOOR}%", "picks handed": "", "journey commands": "", "journey settings": "", "workflow browser": "",
                "trivial tests": f"- one trivial test, which `{check}` and `{test}` both run, and which a change of a few words in it makes fail;",
                "helper laid": f"The helper that drives pages: `{start.helper_said(kept)}`. Where it is laid, it stays as laid and goes into step 0's commit, "
                               "with what the tests' folder needs for a test to load it.",
                "trivial paths": "TEST is the trivial test's path from this folder, OLD words in it that are there once, NEW what they become so that it fails",
                "running entries": "",
                "step zero proof": f"`python3 -I {scripts}/start.py step0 {slice_} TEST OLD NEW` proves step 0: the install held to the lockfile, the check passing "
                               "and failing with the test broken, each limit refusing a file written past it, the product answering at its address."}
    journeys, browser = start.command_of(read, "journeys"), start.command_of(read, "browser")
    floor = f"{builder.unit_floor(read)[0]:g}%"
    reads = f" and reads what it answers with {named(parser)}" if parser else " and reads what it answers"
    picks = [f"what a test speaks to the running product with, {named(client)}"] + ([f"what it reads its pages with, {named(parser)}"] if parser else []) \
        + ([f"the journey tool, {named(tool)}"] if tool else [])
    return {"own test": f"It goes through the product: it makes the product whole as the register's `start` makes it, speaks to it with {named(client)}{reads}: "
                        "the status, where it sends the person, and what the page says. Where no page shows the row, it asserts what the product keeps or "
                        "sends, read where it is kept or sent. The gate refuses a row's own test that imports the code instead, or that does not speak to the "
                        f"product with {named(client)}, itself or through a helper of the tests",
            "units held": (f" Unit tests run at least {floor} of the lines the step adds or changes, whichever unit test reaches them; a line only the "
                           "product whole reaches (the file that starts and wires it) is recorded with why, `python3 -I "
                           f"{scripts}/builder.py whole {slice_} FILE WHY`. The gate refuses a unit test that goes through the product, and a step under "
                           "that floor"),
            "unit floor": floor,
            "page read": (f"a test through the product sends the request a form or a link of the page would send, and reads the page it gets back with "
                          f"{named(parser)}" if parser else "a test through the product sends the requests the product is sent, and reads what it answers"),
            "as read": f"as {named(parser)} reads it" if parser else "as the product answers it",
            "no browser": "Nothing among the tests stands in for a browser (following links or pressing buttons by their words, keeping cookies from page to "
                          "page)" + (f": what only a browser shows (a page's own script running, how it is laid out, where the focus goes) is a journey's, "
                                     f"written by {named(tool)} in its own step once the rows are built, and the gate refuses a test here that drives a "
                                     "browser." if tool else "."),
            "the way it went": f"where a person meets it, through the product with {named(client)}" + (f", reading what it answers with {named(parser)}" if parser else "")
                               + "; where none does, by importing the code" + (
                                   f"; and where only a browser shows it (a page's own script, a style, a size), as a journey of {named(tool)} in the journeys' "
                                   "folder that goes to that state as the run went and holds the one property the finding names and no more of the rule"
                                   if tool else ""),
            "markup read": (f"as {named(parser)} reads it" if parser else "as the product answers it") + (", or in a journey by its role and words" if tool else ""),
            "fix units": f" (unit tests run at least {floor} of the lines it adds or changes, or the gate refuses it; a line only the product whole reaches "
                         "is recorded with why, by `whole`)",
            "picks handed": ", among them " + ", ".join(picks[:-1]) + (" and " if len(picks) > 1 else "") + picks[-1],
            "journey commands": f", every journey run `{journeys}`, the journey tool's browser installed `{browser}`" if tool else "",
            "journey settings": ("- the journey tool's settings: a video and a trace of every journey, written under a folder the ignores keep out of every "
                                 "commit, and the unit runner told not to run the folder the journeys live in;" if tool else ""),
            "workflow browser": f", after installing the journey tool's browser by `{browser}`" if tool else "",
            "trivial tests": "\n".join([f"- {'three' if tool else 'two'} trivial tests, which `{check}` and `{test}` run, each made to fail by a change of a few words in it:",
                                         "  - a unit test, which imports a little of the product's code and calls it, and starts nothing;",
                                         "  - an integration test, which makes the product whole as the register's `start` makes it (from the file that command "
                                         f"runs, or what that file makes the product with), speaks to it with {named(client)}, asks for its first page, stops it whole (no shell between)"
                                         + (f" and reads the answer with {named(parser)} (its heading" if parser else " and reads the answer (") + "; for a command "
                                         "line, its exit code and first line);",
                                         *([f"  - a journey of {named(tool)} in the journeys' folder, which starts the product as the tests do, opens its first "
                                            "page in the browser and asserts its heading by its role, inside one step named `step 0: it answers` "
                                            "(`test.step('step 0: it answers', ...)`, or the binding's `tracing.group`);"] if tool else [])]),
            "helper laid": "",
            "trivial paths": "TEST is the trivial unit test's path from this folder, OLD words in it that are there once, NEW what they become so that it "
                             "fails; TEST2, OLD2 and NEW2 the same of the trivial integration test" + (", TEST3, OLD3 and NEW3 of the trivial journey" if tool else ""),
            "running entries": (f" Where the journey tool is picked, also `journeys-at` (the journeys' folder, as `tests/journeys`) and `journey-one` (the "
                                f"command of `{journeys}` that runs one journey file, `{{file}}` where it goes and `{{out}}` where its video and trace are "
                                "written)." if tool else ""),
            "step zero proof": f"`python3 -I {scripts}/start.py step0 {slice_} TEST OLD NEW --integration TEST2 OLD2 NEW2" + (" --journey TEST3 OLD3 NEW3" if tool else "")
                           + "` proves step 0: the install held to the lockfile" + (f", the journey tool's browser installed by `{browser}`" if tool else "")
                           + ", the check passing and failing with the unit test broken, each limit refusing a file written past it, the unit test read as one "
                           "that starts nothing, the integration test passing and failing by `test-one` and read as one that goes through the product with "
                           + named(client) + (f" and {named(parser)}" if parser else "")
                           + (", the journey passing and failing by `journey-one` and leaving a video, a trace and a picture of its step" if tool else "")
                           + ", and the product answering at its address."}


def journey_places(read, kept):
    """The running product's places every text may mark (`start.picks_said`: `[[client]]`, `[[parser]]`, `[[journey tool]]`, `[[journeys]]`,
    `[[browser]]`), and the register's `[[journeys at]]` and `[[journey one]]`, each `(none: WHY)` where it is not there."""
    said = start.picks_said(read)
    none = said["journey tool"] if said["journey tool"].startswith("(none") else None
    for place, name in (("journeys at", start.JOURNEYS_AT), ("journey one", start.JOURNEY_ONE)):
        value = ((kept or {}).get("entries", {}).get(name) or {}).get("value", "")
        said[place] = value or none or f"(none: the register's `{name}` is not written yet: step 0 writes it)"
    return said


WAYS = ("principles", "protocol")


def kept_in_mind_said(read):
    """Every line the answers' drawing keeps in mind (0.1.35), for the walk, or `none.`."""
    lines = [line for line in kept_in_mind_lines(read)]
    return ("\n\n" + "\n".join(lines) + "\n\n") if lines else "none."


def kept_in_mind_lines(read):
    drawn = sorted(read["folder"].glob("[0-9]*_answered.md"))
    text = drawn[-1].read_text(encoding="utf-8") if drawn else ""
    lines = [line.strip() for line in text.split("## Kept in mind", 1)[1].split("\n## ", 1)[0].splitlines()] if "## Kept in mind" in text else []
    return [line for line in lines if line.startswith("- ")]


def kept_in_mind(read, kept, rows):
    """The lines the answers' drawing keeps in mind (0.1.35) under the items of a step's rows, as notes for its builder, or `none`."""
    items = {((start.register.row(kept, row) or {}).get("under") or row.split(" / ")[0]).strip() for row in rows}
    found = [line for line in kept_in_mind_lines(read) if line[2:].split(":", 1)[0].strip() in items]
    return ("\n\n" + "\n".join(found) + "\n\n") if found else "none."


def principles_values(read, kept, step, fake_port):
    """The places of the principles way's text (`principles-text.md`), each a command of `principles.py` or a file of the build's records."""
    scripts, slice_ = _HERE.as_posix(), start.relative(read, read["folder"])
    client = start.client_of(read)
    own = {row["name"] for row in kept.get("rows", []) if (row.get("from") or "the slice") == "the slice"}      # the slice's own criteria (0.1.30)
    return {**common_values(read, kept), "handover": f"{start.made_in(read)}/handover.md",
            "rows": ", ".join(f"`{row}`" + (" (a criterion of the slice)" if row in own else "") for row in step["rows"]),
            "kept in mind": kept_in_mind(read, kept, step["rows"]),
            "client": f"`{client['pick']}`" if client else "the stack's own way of speaking to the running product",
            "check": f"`python3 -I {scripts}/principles.py check {slice_}`",
            "mutation": f"`python3 -I {scripts}/principles.py mutation {slice_}`",
            "exception": f"`python3 -I {scripts}/principles.py exception {slice_} KIND TARGET WHY` (KIND `whole`, `unseen`, `changed` or `check`)",
            "trace": f"`{start.made_in(read)}/trace.json` (`{{\"rows\": {{\"ROW\": [\"TEST FILE\", \"TEST FILE::test name\"]}}}}`)",
            "commit": (f"`python3 -I {scripts}/principles.py commit {slice_} \"MESSAGE\"` (it starts the product with the register's made-up settings alone: "
                       f"a setting the product comes to need is written there once, `python3 -I {scripts}/start.py set {slice_} made-up-settings \"NAME=VALUE ...\"`, "
                       "with every setting it reads, and never given by hand in front of a command)"),
            "gap": f"`python3 -I {scripts}/principles.py gap {slice_} ROW STAGE \"QUESTION\" [FILE ...]` (it waits for the plan's answer, {planner.MINUTES} minutes "
                   "at most: give it that timeout)", "step": step["step"], "fake port": str(fake_port),
            "test": f"`python3 -I {scripts}/principles.py test {slice_} [TEST ...]`"}


def journey_values(read, kept, step, fake_port, open_step=""):
    """The places of the journeys step's text (`journey-text.md`): the builder's, with the journeys drawn (`[[flows]]`, the file's path), the
    journey tool, the folder journeys live in and how one is run, and `--journeys` in place of the rows on the step's command."""
    return {**builder_values(read, kept, step, fake_port, open_step), "row arguments": builder.JOURNEYS, "flows": start.JOURNEYS,
            "journey names": ", ".join(f"`{name}`" for name in step["rows"])}


def builder_values(read, kept, step, fake_port, open_step=""):
    """The places of the builder's text (`shape-text.md`), each from the build's records: the step and its rows, the rows as a shell's words, the
    slice, the build's folder, the scripts', the helper, the port the session's fake of an outside system stands at, and, for a session started
    again for a step left open with its work in it, what that is (`open_words`; none for a step not yet opened)."""
    rows = step["rows"]
    return {**common_values(read, kept), "step": step["step"], "rows": ", ".join(f"`{row}`" for row in rows), "row arguments": shlex.join(rows),
            "fake port": str(fake_port), "open step": open_step}


# --- a step left open with its work in it ------------------------------------------------------------------------------------

AGAIN = 1          # sessions started again on their own for a step left open with work in it; one more only at the owner's word, each time


def named(names, most=3):
    """Names as a sentence lists them: 'a, b and c', or the first `most` and how many more."""
    names = list(names)
    if len(names) > most:
        return f"{', '.join(names[:most])} and {len(names) - most} more"
    return " and ".join([", ".join(names[:-1]), names[-1]]) if len(names) > 1 else "".join(names)


def ended_words(said):
    """How the last session of a step ended, in the run's own words, from what `conducted.json` keeps of it."""
    session = (said or {}).get("session") or {}
    if session and session.get("ended") is None:
        minutes = ((said or {}).get("ceilings") or {}).get("minutes")
        return f"was ended at its ceiling of {minutes:g} minutes" if isinstance(minutes, (int, float)) else "was ended at its ceiling"
    return "ended without a commit"


def left_open(read, machine, kept, record=None):
    """The step of the cut a session left open with its work in it, as its closing sees it: {step, rows, held, lacking, waits, wrong, files, ended,
    again, gate alone, owner}, `held` its rows held or waiting on a gap and `lacking` the others (`builder.closing`), `wrong` what the gate's checks
    refuse that can be seen without a run, `files` the files changed since it was opened, `ended` how its last session ended, `again` the sessions
    started again for it so far, `gate alone` whether its gate alone may close it (nothing lacks, nothing is refused), `owner` whether only the
    owner's word starts a session for it now. None where no step is open, where the open one is a fix, was opened from the plan as it was
    (`builder.stale_step`, which `run` opens again by script) or holds no work (no file changed and nothing recorded in it). Nothing is run or
    written. Met in the owner's real build (2026-12-17): a step of 18 rows, every row red and green, its session ended at its ceiling before its
    gate, 43 files in no commit; `bring` refused, and nothing said what to do."""
    number, held = next(((number, held) for number, held in (kept.get("steps") or {}).items() if not held.get("commit")), (None, None))
    if number is None or builder.way_of(held) == "fix" or builder.stale_step(read, machine, kept, draw=False):
        return None
    found = principled_closing(read, machine, kept, number, held) if builder.principled(held) else builder.closing(read, machine, kept, number)
    if not found["files"] and not found["stamped"]:
        return None
    said = ((conducting(read) if record is None else record).get("steps") or {}).get(number) or {}
    again = said.get("again", 0)
    alone = not found["lacking"] and not found["wrong"] and bool(found["files"]) and not builder.principled(held)   # its commit is its own command's
    if builder.principled(held):
        found["principles"] = True
    # Every row waits on a gap, and nothing of the step is left: there is nothing to build and nothing to commit, so no session is started for it
    # and nothing waits on the owner's word; the build stops at the gap, as after a step committed with rows waiting (met in the trial's first
    # round, 2026-12-18: a session was started again for such a step, and the build then stopped for the owner).
    gaps = not found["lacking"] and not found["wrong"] and not found["files"] and bool(found["waits"])
    # Its commit refused for a line of a tool's settings or the workflow while the stack stands as it did then: a session started again would meet
    # the same refusal (met in two real builds, 2026-12-22: three sessions in turn). It is the stack stage's, asked of its planner (`stack_asked`).
    walled = held.get(builder.SETTINGS_REFUSED) or {}
    walled = (walled.get("said") or []) if walled.get("stack") == start.stack_mark(read) else []
    return {"step": number, "rows": list(held["rows"]), **{name: found[name] for name in ("held", "lacking", "waits", "wrong", "files")},
            **({"principles": found["last check"]} if found.get("principles") else {}), "walled": walled,
            "ended": ended_words(said), "again": again, "gate alone": alone, "gaps alone": gaps, "owner": not alone and not gaps and again >= AGAIN}


def stack_asked(read, machine, kept, left, command, said, out):
    """A step left open whose commit was refused for a line of a tool's settings or the workflow its rows need (`left["walled"]`), asked of the stack
    stage's planner by script, once, before any session is started again for it: (the register, the words its session is started with). Settled in
    the stack, the line goes in at its commit, which proves step 0 again (`builder.step0_again`); else the session puts the lines back and commits
    without them, the gap recorded unanswered for the end's scripts."""
    number = left["step"]
    if not said.get("stack asked"):
        asked = [row for row in left["rows"] for each in (register.row(kept, row) or {"stamps": []})["stamps"]
                 if each.get("what") in ("gap", "gap answered") and each.get("stage") == "stack" and each.get("step") == number]
        row = (asked or left["rows"])[0]
        question = (f"Step {number}'s commit is refused for what its rows need of the workflow or a tool's settings, which the stack as drawn does not run: "
                    f"{left['walled'][0][:500]} Which is right, the criterion or the stack?")
        print(f"- step {number}'s commit was refused for a line the stack does not run: the stack stage's planner is asked once, by script, before any "
              "session is started again for it", file=out)
        answer = planner.ask(read, machine, kept, row, "stack", question, [], number, out, command)
        said["stack asked"] = {"at": start.now(), "row": row, **{name: answer.get(name) for name in ("says", "unanswered") if answer.get(name)}}
        kept = register.load(read["register"])
        if answer.get("commit"):        # the plan's answer is its own commit, under the step's work, and the step goes on under the plan as answered
            kept["steps"][number].update(base=answer["commit"], plan=kept["plan"])
            register.save(read["register"], kept)
    if start.restacked(start.load(str(read["folder"])), kept):
        return kept, (f"The stack stage settled what step {number}'s commit refused: the stack's drawing changed, so the step lays what it now says, as "
                      "step 0 would, and its commit proves step 0 again.")
    return kept, (f"Step {number}'s commit was refused for lines of the workflow or a tool's settings ({'; '.join(each[:200] for each in left['walled'][:2])}), "
                  "and the stack stage's planner did not settle them in the stack: they are put back as they were and the step committed without them; "
                  "what its rows lack of them stands recorded as a gap, for the end.")


def gap_words(waits):
    return (f"{', '.join(waits)} waits on a gap, which goes to its planning stage; once it is settled there, the register is made again, the cut made "
            "again, and `run` called again")


def principled_closing(read, machine, kept, number, held):
    """A principles step as it stands, by what that way holds and nothing of the marks: its rows in the trace (`held`) or not (`lacking`), its last
    check (`last check`), the files changed since it was opened, and the gaps and runs recorded."""
    now = start.tree(read, machine)
    moved = start.changed(machine, held["base"], now)
    traced = builder.trace_tests(read["made"]) if builder.way_of(held) != "journeys" else {
        mark["row"]: [path] for path, text in builder.journey_files(read, machine, kept).items() for mark in builder.marks(text, held["rows"]) if mark["kind"] == "journey"}
    waits = builder.waiting(kept, number)
    lacking = [row for row in held["rows"] if row not in waits and not traced.get(row)]
    runs = (read["made"] / "test-runs.jsonl").is_file()
    return {"held": [row for row in held["rows"] if row not in lacking], "lacking": lacking, "waits": waits, "wrong": [],
            "files": sorted(path for path in moved if not path.startswith(start.DRAWN)), "stamped": len(waits) + int(runs),
            "last check": held.get("last check") or {}}


def lacks(left):
    """What a step left open lacks, in a line."""
    if "principles" in left:
        return f"{named(left['lacking'])} named in no row of the trace, or the check, or the commit" if left["lacking"] else "its check and its commit"
    found = ([f"{named(left['lacking'])} with no test of {'their' if len(left['lacking']) > 1 else 'its'} own seen red and then green, and no gap recorded"]
             if left["lacking"] else []) + left["wrong"][:3] + ([f"and {len(left['wrong']) - 3} more refusals of the gate's checks"] if len(left["wrong"]) > 3 else [])
    return "; ".join(found) or "nothing that can be seen without a run"


def open_said(left):
    """A step left open with its work in it, as `next` says it: how many rows are held, how many lack, and whether its gate alone closes it or a
    session is needed; and where its commit was refused for a line the stack does not run, that the stack's planner is asked first."""
    return held_open(left) + ("; its commit was refused for a line of the workflow or a tool's settings the stack does not run, which the stack "
                              "stage's planner is asked of once, by script, before any session" if left.get("walled") else "")


def held_open(left):
    n = left["step"]
    if "principles" in left:
        check = left["principles"]
        reported = len(check.get("reported") or {}) + len(check.get("missed") or [])
        return (f"step {n} is open with its work in it ({len(left['files'])} files changed since it was opened), built the principles way, left by a "
                f"session that {left['ended']}: {len(left['held'])} of {len(left['rows'])} rows named in the trace"
                + (f" ({len(left['waits'])} of them waiting on a gap)" if left["waits"] else "")
                + ("; its last check " + ("held" if check.get("holds") else "did not hold") + f" at {check.get('at')}" + (f", {reported} things reported" if reported else "")
                   if check else "; no check was run") + "; its commit is `principles.py commit`'s: "
                + ("a session was started again for it already, and one more is started only at the owner's word" if left["owner"] else
                   "one session is started again to finish it and commit it"))
    return (f"step {n} is open with its work in it ({len(left['files'])} files changed since it was opened), left by a session that {left['ended']}: "
            f"{len(left['held'])} of {len(left['rows'])} rows held" + (f" ({len(left['waits'])} of them waiting on a gap)" if left["waits"] else "")
            + (f", {len(left['lacking'])} lacking" if left["lacking"] else "") + (f", {len(left['wrong'])} refused by the gate's checks" if left["wrong"] else "")
            + ("; nothing lacking can be seen without a run, so its gate alone closes it, run by script" if left["gate alone"] else
               "; every row waits on a gap and nothing is left to build: no session is started for it, and the build stops at the gap" if left["gaps alone"] else
               f"; it lacks {lacks(left)}: " + ("a session was started again for it already, and one more is started only at the owner's word" if left["owner"]
                                                else "one session is started again to finish it and gate it")))


def open_words(read, left):
    """What a builder session started again for a step left open is told (its text's `[[open step]]`, and `KD_OPEN_STEP`)."""
    return (f"Step {left['step']} is open already, with work in it from an earlier session that {left['ended']}: it is not opened again, and nothing "
            f"of it is undone. `python3 -I {_HERE.as_posix()}/builder.py next {start.relative(read, read['folder'])}` says what it still lacks "
            f"({lacks(left)}); that is finished, and then the step is gated." + (f" {left['stack said']}" if left.get("stack said") else ""))


def message_of(left):
    """The commit's message of a step closed by its gate run by script, drawn from its rows: those built, and those left waiting on a gap."""
    built = [row for row in left["rows"] if row not in left["waits"]]
    waits = f"{named(left['waits'])} {'waits' if len(left['waits']) == 1 else 'wait'} on a gap"
    if not built:
        return f"Step {left['step']} builds no row: {waits}"
    return f"Step {left['step']} holds {named(built)}" + (f"; {waits}" if left["waits"] else "")


def owners_words(read, left):
    """Why the build stops for the owner at a step still open after a session started again for it, and the one thing to do."""
    n = left["step"]
    return (f"step {n} is still open after {left['again']} session{'s' * (left['again'] > 1)} started again for it (the last {left['ended']}): "
            f"{len(left['held'])} of {len(left['rows'])} rows held; it lacks {lacks(left)}. No session is started again on its own: what its sessions "
            f"printed is in {start.made_in(read)}/{SESSIONS}/step-{n}/. One more session for it is started only at the owner's word: `steer.py next "
            f"--again` on the owner's machine (in the VM: `python3 -I {_HERE.as_posix()}/conduct.py run {start.relative(read, read['folder'])} --command "
            "COMMAND --audit --again`)")


def gated_by_script(read, machine, step, left, said, audited, out):
    """A step left open with nothing lacking closed by its gate, run by this script with a message drawn from its rows (`message_of`): (the register,
    why the build stops or '', None) once committed and checked as a session's gate is; (the register, '', [what the gate refused]) where it refused."""
    message = message_of(left)
    print(f"step {step['step']} was left open with its work in it by a session that {left['ended']}, and nothing lacking can be seen without a run: its "
          f"gate is run by script, with the message \"{message}\"", file=out)
    given = io.StringIO()
    code = builder.main(["gate", str(read["folder"]), message], given, machine)
    print(given.getvalue().rstrip(), file=out)
    said["closed"] = {"by": "its gate, run by script", "message": message, "at": start.now(), "ended": code}
    if code != 0:
        refused = [line[len("- NO: "):] for line in given.getvalue().splitlines() if line.startswith("- NO: ")]
        return register.load(read["register"]), "", refused or [last(given.getvalue())]
    kept, wrong = gate_checked(read, machine, step, said, audited, out)
    return kept, wrong, None


def builder_session(read, machine, kept, command, out, audited, record, step, beside, left=None):
    """One builder session for a step: (what `conducted.json` keeps of it, the register, why the build stops or ''). Where `left` is a step left open
    with its work in it, the session is started again for it, told so (`open_words`), and the record of the sessions before it kept under `before`."""
    number = step["step"]
    model, minutes, more = of_kind("build", f"step-{number}")
    before = record["steps"].get(number) if left else None
    said = record["steps"][number] = {"rows": step["rows"], "began": start.now(), "model": model, "ceilings": {"minutes": minutes}}
    if left:
        said.update(again=left["again"] + 1, before=[*(before or {}).get("before", []), *([{k: v for k, v in before.items() if k != "before"}] if before else [])],
                    **({"stack asked": before["stack asked"]} if (before or {}).get("stack asked") else {}))      # asked once for the step, never again
    words = open_words(read, left) if left else ""
    principled = builder.way_of_build(record) == "principles"
    if principled and not (kept.get("steps") or {}).get(number):
        # The principles way's step is opened by script before its session: its builder calls no `step`, and is held to outcomes alone. Its journeys
        # step too (the owner's choice of 2026-12-19): opened as the journeys' step, marked built the principles way, its commit `principles.py`'s.
        opened = io.StringIO()
        builder.step(read, machine, kept, number, [builder.JOURNEYS] if step.get("journeys") else [*step["rows"], builder.PRINCIPLES], opened)
        kept = register.load(read["register"])
        if step.get("journeys"):
            kept["steps"][number]["principles"] = True
            register.save(read["register"], kept)
    try:
        fake_port, locks = a_port(kept, "the builder's fake of an outside system")
    except Refused as error:
        return said, kept, str(error)
    if beside is not None:
        beside.slots.lend(True)
    try:
        text = (filled("principles", principles_values(read, kept, step, fake_port)) + filled("principles journeys", {**principles_values(read, kept, step, fake_port),
                **journey_values(read, kept, step, fake_port, words)}) if principled and step.get("journeys") else
                filled("journey", journey_values(read, kept, step, fake_port, words)) if step.get("journeys") else
                filled("principles", principles_values(read, kept, step, fake_port)) if principled else filled("build", builder_values(read, kept, step, fake_port, words)))
        print(f"step {number} ({', '.join(step['rows'])}): a builder session is started" + (" again, for the step left open with its work in it" if left else "")
              + f" ({model}, {minutes:g} minutes at most, its fake's port {fake_port})", file=out)
        kept, wrong = conducted(read, machine, step, command, said, audited and beside is None, out, text,
                                {**more, "KD_FAKE_PORT": str(fake_port), "KD_OPEN_STEP": words, planner.COMMAND: command}, minutes)
    except Stop as error:
        return said, kept, str(error)
    finally:
        for lock in locks:
            lock.close()
        if beside is not None:
            beside.slots.lend(False)
    return said, kept, wrong


def step_closed(read, machine, kept, command, out, audited, record, step, beside, again=False):
    """One step of the cut not yet committed brought to its commit: (what `conducted.json` keeps of it, the register, why the build stops or '').
    A step a session left open with its work in it (`left_open`) is closed by its gate run by script where nothing lacks; else one session is started
    again for it, told so. A step not opened is given its session; where that session too leaves it open with its work in it, the same follows in the
    same run. A second session started again is never started on its own: the build stops for the owner, who may give their word for one more
    (`again`)."""
    number, started, said, wrong = step["step"], 0, record["steps"].get(step["step"]), ""
    while True:
        if kept is None:
            return said, kept, wrong
        left = left_open(read, machine, kept, record) if (kept.get("steps") or {}).get(number) else None
        if left and left["step"] != number:
            left = None
        if left and left["gaps alone"]:
            return said, kept, gap_words(left["waits"])
        if left and left["gate alone"]:
            said = record["steps"].setdefault(number, {"rows": step["rows"], "began": start.now()})
            kept, wrong, refused = gated_by_script(read, machine, step, left, said, audited and beside is None, out)
            if refused is None:
                return said, kept, wrong
            print(f"- its gate refused, and nothing is committed: {refused[0]}", file=out)
            left = {**left, "gate alone": False, "wrong": refused, "owner": left["again"] >= AGAIN}
        if started and not left:
            return said, kept, wrong
        if left and left["owner"]:
            if not again:
                return said, kept, owners_words(read, left)
            again = False                   # the owner's word: one session more
            print(f"- one more session for step {number}, at the owner's word", file=out)
        if left and left.get("walled"):
            said = record["steps"].setdefault(number, {"rows": step["rows"], "began": start.now()})
            kept, words = stack_asked(read, machine, kept, left, command, said, out)
            left = {**left, "stack said": words}
            keep(read, record)
        said, kept, wrong = builder_session(read, machine, kept, command, out, audited, record, step, beside, left)
        started += 1
        if not wrong or kept is None or ((kept.get("steps") or {}).get(number) or {}).get("commit"):
            return said, kept, wrong
        keep(read, record)


def run(read, machine, kept, command, out, audited=False, again=False):
    """Each step of the cut not yet committed, in order: its builder session, then its gate's result checked; with `audited`, the audit of each commit.
    Where the audit's commands are kept apart, the audit of step N runs beside step N+1's session (`Beside`), and every audit is finished and its
    findings counted before `run` says every step is committed and audited; else each audit runs before the next session, as before. A stop at a
    later step lets a running audit finish; the conductor itself stopped (an interrupt) lets each of its workers finish the change it is making, and
    the record kept after every change lets `run` called again finish it, as it finishes any audit begun and not finished."""
    if not command.strip():
        raise Refused("no builder session is named: run SLICE --command COMMAND, COMMAND the shell's line that starts one")
    if not (kept.get("step 0") or {}).get("commit"):         # none proven yet is `None` in the register (met in the 0.1.27 smoke run: a traceback)
        raise Refused("step 0 is not committed: the start's `step0` proves it and the builder's `gate` commits it, before any step is built "
                      "(`conduct.py step0 SLICE --command COMMAND`)")
    steps = the_cut(read, kept)
    record = conducting(read)
    beside, why = None, ""
    if audited:
        apart, why = builder.isolation({**machine.environ})
        beside = Beside(read, machine) if apart is not None else None
        if beside is None:
            print(f"- each audit runs before the next step's session, as before: its copies of the product cannot be kept apart from the builder's here ({why})", file=out)
    try:
        code = steps_run(read, machine, kept, command, out, audited, record, steps, beside, again)
    except BaseException:
        if beside is not None:
            beside.finish(record, out, halt=True)
            keep(read, record)
        raise
    if beside is not None:
        beside.finish(record, out)
        keep(read, record)
        refused = [each["step"] for each in steps if unfinished(record, each["step"])]
        if refused and code == 0:
            print(f"The build stops at step {refused[0]}: the audit of its commit could not be run: {record['steps'][refused[0]]['audit']['refused']}. "
                  "`run` called again runs it again", file=out)
            return 1
    if code == 0:
        print(f"Every step of the cut is committed{' and audited' if audited else ''}: {len(steps)} steps.", file=out)
    return code


def exceptions_said(kept):
    """'; exceptions counted: step 1: whole 2, entry points 1; ...' for the committed steps that count any (the principles way's), or ''."""
    found = [f"step {number}: " + ", ".join(f"{kind} {count}" for kind, count in held["counted"].items())
             for number, held in sorted((kept.get("steps") or {}).items(), key=lambda each: int(each[0])) if held.get("counted")]
    return f"; exceptions counted: {'; '.join(found)}" if found else ""


def kept_gaps(kept):
    """The rows of committed steps that wait on a gap, in the cut's order."""
    return [row for _number, held in sorted((kept.get("steps") or {}).items(), key=lambda each: int(each[0])) if held.get("commit")
            for row in held.get("waits", [])]


def steps_run(read, machine, kept, command, out, audited, record, steps, beside, again=False):
    # The principles way goes on past a step committed with rows waiting on a gap, the gap kept and said at every stop; the end refuses while a row
    # waits (met in the four arms' pass 1b: the run stopped at the first such step, and the later steps were never built). The protocol's way stops.
    onward = builder.way_of_build(record) == "principles"

    def stop(words):
        waits = kept_gaps(kept) if onward and kept else []
        kept_too = f"; and {gap_words(waits)}" if waits else ""
        print(f"The build stops at step {step['step']}: {words}{kept_too}", file=out)
        keep(read, record)
        return 1
    stale = builder.stale_step(read, machine, kept)
    if stale and stale["wrong"]:
        print(f"The build stops at step {stale['step']}: it {stale['why']}, and it cannot be opened again by script: " + "; and ".join(stale["wrong"]), file=out)
        keep(read, record)
        return 1
    if stale:
        said = io.StringIO()
        builder.reopen(read, machine, kept, stale["step"], said)
        kept = register.load(read["register"])
        print(f"- step {stale['step']} {stale['why']}: its record is set aside and it is opened again with the cut's rows from the branch's head, by script "
              "(`builder.py reopen`), before its session", file=out)
    for step in steps:
        held = kept.get("steps", {}).get(step["step"])
        if held and held.get("commit"):
            if audited and unfinished(record, step["step"]):        # begun and not finished: a stop, or a refusal, before this run
                said = record["steps"][step["step"]]
                if beside is not None:
                    beside.add(said, step["step"], kept)
                    keep(read, record)
                    continue
                print(f"- the audit of step {step['step']} was begun and not finished: it is run again", file=out)
                said["audit"] = audit_said(read, machine, kept, step["step"], out)
                keep(read, record)
                if "findings" not in said["audit"]:
                    return stop(f"the audit of its commit could not be run: {said['audit']['refused']}")
            continue
        if beside is not None and beside.slots.unkept.is_set():     # an audit runs not kept apart: no session beside it, as before
            beside.finish(record, out)
            keep(read, record)
        said, kept, wrong = step_closed(read, machine, kept, command, out, audited, record, step, beside, again)
        if beside is not None:
            beside.collect(record, out)
        if wrong:
            return stop(wrong)
        held = kept["steps"][step["step"]]
        if beside is not None:
            beside.add(said, step["step"], kept)
            print(f"- the audit of step {step['step']}'s commit runs beside what follows", file=out)
        keep(read, record)
        if held.get("waits") and not onward:
            return stop(gap_words(held["waits"]))
        if held.get("waits"):
            print(f"- step {step['step']} is committed with {', '.join(held['waits'])} waiting on a gap: the gap is kept, and the build goes on to the "
                  "next step (the end refuses while a row waits)", file=out)
    keep(read, record)
    waits = kept_gaps(kept) if onward else []
    if waits:
        print(f"The build stops after step {steps[-1]['step']}, every step of the cut committed: {gap_words(waits)}", file=out)
        return 1
    return 0


# --- step 0 and the cut, each by a session ------------------------------------------------------------------------------------

def one_session(read, machine, kept, kind, name, command, text_values, out, more=None):
    """One session of step 0 or of the cut, in the project's folder, its text filled from the build's records and handed on its standard input: (what
    was done, the folder its record is kept in). Its text, what it printed and its cost are kept in `sessions/NAME/K/`."""
    model, minutes, handed = of_kind(kind, name)
    folder = session_folder(read, name)
    text = filled(kind, text_values(folder))
    start.write(folder / "text.md", text)
    environ = {**machine.environ, "KD_SLICE": start.relative(read, read["folder"]), "KD_OUT": folder.resolve().as_posix(), builder.REGISTER_AT: str(read["register"]),
               **handed, **(more or {})}
    print(f"{name}: a session is started ({model})", file=out)
    said = {"began": start.now(), "model": model, "ceilings": {"minutes": minutes}}
    code, seconds = session(command, read["project"], environ, folder=folder, given=text, minutes=minutes)
    said.update(ended=start.now(), session={"ended": code, "seconds": seconds, **of_the_record(folder, code), "kept in": start.relative(read, folder)})
    if code is None:
        print(f"- the session was ended at its ceiling of {minutes} minutes: {start.relative(read, folder)} keeps what it printed", file=out)
    return said, folder


def zero_values(read, kept, port):
    """The places of step 0's text (`step0-text.md`, `steps/17-build/eval/README.md` lists them), each from the build's records."""
    document = read["stacked_"]["document"]
    return {**common_values(read, kept), "port": str(port), "stack document": start.relative(read, document) if document else "(none: the plan has no stack document)"}


def zero_wrong(read, machine, kept):
    """What step 0 lacks once its session has ended, a line each: none where it is proven by `start.py step0`, committed by the gate, the branch at that
    commit, nothing left in no commit, and `test-one` written and proven by `builder.py prove`, which every red leans on."""
    done = kept.get("step 0") or {}
    if kept.get(start.FOR_THE_OWNER):
        return [f"step 0 stops for the owner: {kept[start.FOR_THE_OWNER]['why']}"]
    if not done:
        unwritten = [name for name in ("start", "address") if not kept["entries"].get(name, {}).get("value")]
        refused = (kept.get(register.REFUSED) or {}).get("said") or []      # each proof that failed in its last run, all together (0.1.34)
        return [("the register's " + " and ".join(f"`{name}`" for name in unwritten) + " is not written, and " if unwritten else "")
                + "step 0 is not proven: `start.py step0 SLICE TEST OLD NEW` was not run to its end, or it refused"
                + (f"; its last run refused {len(refused)} proofs:" if refused else ""), *[f"  {each}" for each in refused]]
    wrong = []
    if not done.get("commit"):
        wrong.append("step 0 is proven and not committed: `builder.py gate SLICE MESSAGE` was not run to its end, or it refused")
    else:
        head = machine.git("rev-parse", "HEAD")[1].strip()
        if head != done["commit"]:
            wrong.append(f"the branch is at {head[:7]}, and the gate committed step 0 at {done['commit'][:7]}: something was committed or moved after the gate")
    loose = builder.not_committed(read, machine, kept)
    if loose:
        wrong.append(f"{len(loose)} files are changed and in no commit after step 0's gate (the first: {loose[0][3:]})")
    if start.journeys_of(read) and done.get("integration"):       # proven where the stack picks the client: the journeys with it
        journey = kept["entries"].get(start.JOURNEY_ONE, {})
        if not journey.get("value"):
            wrong.append(f"`{start.JOURNEY_ONE}` is not written: the stack picks the journeys, and one journey is run alone by it")
        elif not done.get("journey") or not journey.get("proven"):
            wrong.append("no trivial journey is proven: `start.py step0 SLICE TEST OLD NEW --integration TEST2 OLD2 NEW2 --journey TEST3 OLD3 NEW3`")
    one = kept["entries"].get(builder.ONE, {})
    if not one.get("value") or not one.get("proven"):
        wrong.append(f"`{builder.ONE}` is not " + ("proven as it stands" if one.get("value") else "written")
                     + ": the stack's command that runs one test file is written with `start.py set SLICE test-one COMMAND` and proven with `builder.py prove "
                       "SLICE TEST OLD NEW`; every red leans on it")
    return wrong


def conduct_zero(read, machine, kept, command, out):
    """Step 0 by one session: the manifest and its lockfile, the checks behind the one command, the workflow, one trivial test, a product that starts,
    the start's `step0` and the gate's commit; then checked from the records alone (`zero_wrong`)."""
    if not command.strip():
        raise Refused("no session is named: step0 SLICE --command COMMAND, COMMAND the shell's line that starts one, its text on its standard input")
    if (kept.get("step 0") or {}).get("commit") and not zero_wrong(read, machine, kept):
        print(f"Step 0 is committed already at {kept['step 0']['commit'][:7]}, and holds: no session is started. Next is the cut "
              "(`conduct.py cut SLICE --command COMMAND`).", file=out)
        return 0
    if kept.get("steps"):
        raise Refused("a step is opened already: step 0 is made before any step, and what it lacks now is put right by hand (`start.py next SLICE` says what)")
    record = conducting(read)
    port, locks = a_port(kept, "the product's address")
    try:
        said, folder = one_session(read, machine, kept, "step0", "step-0", command, lambda _folder: zero_values(read, kept, port), out,
                                   {"KD_STEP": "0", "KD_ROWS": "", "KD_PORT": str(port)})
    except Stop as error:
        raise Refused(str(error)) from None
    finally:
        for lock in locks:
            lock.close()
    record["step 0"] = said
    try:
        kept = register.load(read["register"])
    except register.Unreadable as error:
        said["holds"], said["wrong"] = False, [f"the register is not as the scripts wrote it ({error})"]
        keep(read, record)
        print(f"Step 0 stops: the register is not as the scripts wrote it ({error}): what the session did cannot be read", file=out)
        return 1
    wrong = zero_wrong(read, machine, kept)
    said.update(holds=not wrong, wrong=wrong, **({"commit": kept["step 0"]["commit"]} if not wrong else {}))
    keep(read, record)
    if wrong:
        print("Step 0 stops: what it lacks, from the records:\n" + "\n".join(f"- {each}" for each in wrong)
              + f"\nWhat the session printed is in {start.relative(read, folder)}; `start.py next SLICE` says what step 0 still lacks. No session is started again "
                "on its own: step 0 is put right by hand, or this command run again", file=out)
        return 1
    print(f"Step 0 is proven and committed at {kept['step 0']['commit'][:7]}: {kept['step 0']['how']}\nNext is the cut (`conduct.py cut SLICE --command COMMAND`).", file=out)
    return 0


def cut_values(read, kept, folder):
    """The places of the cut's text (`cut-text.md`, `steps/17-build/eval/README.md` lists them), each from the build's records."""
    parts = kept.get("parts") or {}
    stand, built = standing(read, kept)
    rows = [f"- `{row['name']}`: " + (", ".join(f"{part} ({parts[part]})" if parts.get(part) else part for part in row["homes"]) or f"no home: {row.get('no home', '')}")
            for row in register.criteria(kept) if row["name"] not in built]
    if stand:
        rows.insert(0, f"(Steps 1 to {len(stand)} are built and committed, and stand as they are; the rows below are the ones left, and are cut into the steps after them.)\n")
    slice_, written = start.relative(read, read["folder"]), start.relative(read, folder / CUT_WRITTEN)
    return {**common_values(read, kept), "rows": "\n".join(rows), "parts": "\n".join(f"- {name}: {title}" for name, title in parts.items()) or "(none: the design names no part)",
            "cut file": written, "fewest": str(room(stand)[0]), "most": str(room(stand)[1]), "form": CUT_FORM,
            "cut check": f"python3 -I {_HERE.as_posix()}/conduct.py cut {slice_} {written}"}


def conduct_cut(read, machine, kept, command, out):
    """The cut by one session: it writes the cut (`cut-text.md`'s `[[cut file]]`), and the cut is checked and kept as `cut FILE` checks one."""
    if not command.strip():
        raise Refused("no session is named: cut SLICE --command COMMAND, COMMAND the shell's line that starts one, its text on its standard input")
    if not (kept.get("step 0") or {}).get("commit"):
        raise Refused("step 0 is not committed: the cut comes after it (`conduct.py step0 SLICE --command COMMAND`)")
    try:
        held = the_cut(read, kept)
    except Refused:
        held = None
    if held is not None:
        raise Refused("the cut is kept already, for the plan as it stands: no session is started. A cut written by hand replaces it (`conduct.py cut SLICE FILE`)")
    stand, built = standing(read, kept)
    if stand and all(row["name"] in built for row in register.criteria(kept)):
        start.write(read["made"] / CUT, json.dumps({"cut": 1, "plan": kept["plan"], "at": start.now(), "steps": stand}, indent=2, ensure_ascii=False) + "\n")
        print(f"The cut is kept as it stands, for the plan as it is drawn now: {len(stand)} steps built, and no row is left to cut. No session is started.", file=out)
        return 0
    record = conducting(read)
    try:
        said, folder = one_session(read, machine, kept, "cut", "cut", command, lambda folder: cut_values(read, kept, folder), out)
    except Stop as error:
        raise Refused(str(error)) from None
    record["cut"] = said
    path = folder / CUT_WRITTEN
    if not path.is_file():
        said.update(holds=False, wrong=[f"the session wrote no {CUT_WRITTEN} in {start.relative(read, folder)}"])
        keep(read, record)
        print(f"The cut stops: the session wrote no {start.relative(read, path)}. No session is started again on its own: the cut is written by hand and kept with "
              "`conduct.py cut SLICE FILE`, or this command run again", file=out)
        return 1
    code = cut(read, kept, path, out)
    said.update(holds=code == 0, **({"wrong": ["the cut it wrote is refused, each line above"]} if code else {}))
    keep(read, record)
    return code


# --- where a build stands ---------------------------------------------------------------------------------------------------------

def stands(read, machine, kept):
    """[(the stage, done | next | not yet, what the records say)], and the exact command of the next, from the records alone: nothing is run."""
    folder, scripts = start.relative(read, read["folder"]), _HERE.as_posix()
    command = lambda name, *words: f"python3 -I {scripts}/{name} " + " ".join([*words[:1], folder, *words[1:]])   # noqa: E731
    found = []
    audit = " --audit" if builder.way_of_build(conducting(read)) == "protocol" else ""     # the principles way audits no step: its mutation is the slice's

    def said(stage, how, words, then=""):
        found.append((stage, how, words))
        return then

    if kept is None:
        said("the start", "next", "no register: the build has not started")
        return found, (f"on the owner's own machine, in the project's folder: `{command('start.py', 'next')}` says each check before the start, and "
                       f"`{command('start.py', 'start')}` starts the build")
    if start.state(read, kept).startswith("stale"):
        said("the start", "next", "the plan changed after the register was made")
        return found, f"inside the VM: `{command('start.py', 'register')}` makes the register again from the plan as it stands, keeping what the build wrote"
    said("the start", "done", f"the register made from the plan as it stands; the helper: {start.helper_said(kept)}")
    zero = kept.get("step 0") or {}
    if not zero.get("commit"):
        said("step 0", "next", "proven, and not committed" if zero else "not proven")
        return found, f"`{command('conduct.py', 'step0')} --command COMMAND`"
    said("step 0", "done", f"committed at {zero['commit'][:7]}")
    try:
        steps = the_cut(read, kept)
    except Refused as error:
        said("the cut", "next", str(error).split(":")[0])
        return found, f"`{command('conduct.py', 'cut')} --command COMMAND` (or a cut written by hand: `{command('conduct.py', 'cut')} FILE`)"
    said("the cut", "done", f"{len(steps)} steps")
    gaps = builder.standing_gaps(kept)
    left = left_open(read, machine, kept)
    if left:
        # Before the plan is brought in: a step left open with its work in it is closed first (met in the owner's real build, 2026-12-17).
        committed = sum(1 for step in steps if ((kept.get("steps") or {}).get(step["step"]) or {}).get("commit"))
        said("the steps", "next", f"{committed} of {len(steps)} committed; " + open_said(left))
        then = ", then the plan merged again on the code host is brought in" if gaps and newer_plan(read, machine) else ""
        if left["owner"]:
            return found, (f"what step {left['step']} lacks is looked at (its sessions' records are in {start.made_in(read)}/{SESSIONS}/step-{left['step']}/); one "
                           f"more session for it only at the owner's word: `steer.py next --again` on the owner's machine, or here `{command('conduct.py', 'run')} "
                           f"--command COMMAND{audit} --again`")
        return found, (f"`{command('conduct.py', 'run')} --command COMMAND{audit}`, which closes step {left['step']} first ("
                       + ("its gate run by script" if left["gate alone"] else "one session started again to finish it and gate it")
                       + f") and goes on with the steps{then}; on the owner's machine `steer.py next --do` does it")
    held = kept.get("steps") or {}
    onward = builder.way_of_build(conducting(read)) == "principles" and any(not (held.get(step["step"]) or {}).get("commit") for step in steps)
    excepted = exceptions_said(kept)
    waiting = "".join(f"; {row} waits on a gap that went to the {each['stage']} stage ({each['missing']}), kept while the steps go on, and the end refuses "
                      "while it waits" for row, each in gaps) if onward else ""
    if gaps and newer_plan(read, machine):
        row, each = gaps[0]
        said("the steps", "next", f"{row} waits on a gap that went to the {each['stage']} stage, and the plan on the code host is newer than the branch's")
        return found, (f"inside the VM: `{command('conduct.py', 'bring')}` brings the default branch in, then `{command('start.py', 'register')}` makes the register "
                       f"again and the cut is made again (`{command('conduct.py', 'cut')} --command COMMAND`)")
    if gaps and not onward:
        row, each = gaps[0]
        said("the steps", "next", f"{row} waits on a gap that went to the {each['stage']} stage ({each['missing']})")
        return found, (f"the gap is settled at the {each['stage']} stage and the plan merged again; then inside the VM `{command('start.py', 'register')}`, the cut made "
                       f"again (`{command('conduct.py', 'cut')} --command COMMAND`) and `{command('conduct.py', 'run')} --command COMMAND{audit}`")
    held = kept.get("steps") or {}
    left = [step["step"] for step in steps if not (held.get(step["step"]) or {}).get("commit")]
    audits = audits_left(read, kept, steps)
    stale = builder.stale_step(read, machine, kept, draw=False) if left else None
    if stale and stale["wrong"]:
        said("the steps", "next", f"{len(steps) - len(left)} of {len(steps)} committed; step {stale['step']} {stale['why']}, and it cannot be opened again by script: "
             + "; and ".join(stale["wrong"]))
        return found, (f"what is in the way is put right, then `{command('conduct.py', 'run')} --command COMMAND{audit}`, which opens step {stale['step']} again "
                       f"(`{command('builder.py', 'reopen')} {stale['step']}` alone)")
    if left:
        said("the steps", "next", f"{len(steps) - len(left)} of {len(steps)} committed; " + "".join(f"{each}; " for each in audits) + f"next: step {left[0]}"
             + (f" (it {stale['why']}: `run` sets its record aside and opens it again with the cut's rows, by script, before its session)" if stale else "")
             + waiting + excepted)
        return found, f"`{command('conduct.py', 'run')} --command COMMAND{audit}`"
    if audits:
        said("the steps", "next", f"every step of the cut committed ({len(steps)}); " + "; ".join(audits))
        return found, f"`{command('conduct.py', 'run')} --command COMMAND{audit}`, which finishes every audit begun" + (
            " (one running now is finished by the `run` that runs it)" if any("running now" in each for each in audits) else "")
    said("the steps", "done", f"every step of the cut committed ({len(steps)})" + excepted)
    ended = the_record(read)
    ready = ended.get("ready") or {}
    head = machine.git("rev-parse", "HEAD")[1].strip()
    not_read = "".join(f"; {each}" for each in [*requesting.unread(read), *requesting.end_said(read, machine)])
    # The checks run since the end held and saying no (`request.py ready`, met in two real builds, 2026-12-22: an item no walk lists, after a mend) are
    # the end's again: it walks late what no walk lists, and mends what a builder can.
    if ended.get("stopped") or not ready.get("holds") or requesting.ready_failed(read):
        failed = requesting.ready_failed(read) if ready else []
        mended = [each["check"] for each in failed if each.get("mend")]
        said("the end", "next", (f"it stopped: {ended['stopped']['why'][:600]}" if ended.get("stopped") else "not conducted" if not ended["sessions"] else
                                 "conducted, and the checks before the pull request said no" + "".join(
                                     f"; {each['check']}: {each['says'][:200]}" for each in failed[:4]) + (
                                     f"; {', '.join(mended)} {'is' if len(mended) == 1 else 'are'} mended by the end run again, a fixer for it" if mended else ""))
             + not_read)
        if (ended.get("stopped") or {}).get("unmended"):
            return found, (f"the owner's word: `{command('conduct.py', 'end')} --command COMMAND --again` tries two more mends (`steer.py next --again` on the "
                           "owner's machine); nothing is mended by hand")
        return found, f"`{command('conduct.py', 'end')} --command COMMAND`" + (" (once what it said is put right)" if ended.get("stopped") else "")
    said("the end", "done", f"conducted, every check before the pull request held ({ready['at']})" + not_read)
    what = requesting.load_json(read["made"] / requesting.WHAT)
    if not what or what.get("head") != head:
        said("the pull request", "next", "not written" if not what else f"written of {str(what.get('head'))[:7]}, and the branch is at {head[:7]}")
        return found, f"`{command('request.py', 'write')}`"
    said("the pull request", "done", f"written in {start.made_in(read)}/{requesting.TEXT}, of {head[:7]}")
    return found, (f"on the owner's own machine: `{command('request.py', 'out')} DEST` copies the build's records out of the VM, then "
                   f"`{command('request.py', 'open')} DEST` opens the pull request")


def audit_running(read, number):
    """Whether the audit of a step runs now: its lock is held (`audit-N.lock`, in the build's folder). Nothing is made where there is none."""
    name = AUDITING.format(number=number)
    if not (read["made"] / f"{name}.lock").is_file():
        return False
    held = sessions.hold(name, read["made"])
    if held is None:
        return True
    held.close()
    return False


def audits_left(read, kept, steps):
    """A line for each committed step whose audit was begun and has not counted its findings, from `conducted.json`, the step's audit record and its lock:
    running now, or begun and not finished, and how many of its changes are made so far."""
    record, found = conducting(read), []
    for step in steps:
        commit = ((kept.get("steps") or {}).get(step["step"]) or {}).get("commit")
        if not commit or not unfinished(record, step["step"]):
            continue
        audit = builder.audited(read, step["step"], commit)
        found.append(f"the audit of step {step['step']}'s commit " + ("running now" if audit_running(read, step["step"]) else "begun and not finished")
                     + f" ({len(audit['changes'])} of its changes made so far)"
                     + (f", ONE CHANGE AT A TIME: commands could not be kept apart ({audit['one at a time']})" if audit.get("one at a time") else ""))
    return found


def newer_plan(read, machine):
    """Whether the plan on the code host's default branch, as the VM's copy last fetched it, is newer than the build's branch holds: that branch is not
    in the build's, and the planning folder differs between them."""
    default = start.default_branch(read, machine)
    there = f"refs/remotes/origin/{default}" if default else ""
    if not there or machine.git("rev-parse", "-q", "--verify", there)[0] != 0:
        return False
    if machine.git("merge-base", "--is-ancestor", there, "HEAD")[0] == 0:
        return False
    return machine.git("diff", "--quiet", "HEAD", there, "--", start.relative(read, read["planning"]))[0] == 1


def bring(read, machine, kept, out):
    """The default branch brought into the build's branch from the code host, after the plan was merged again there."""
    loose = builder.not_committed(read, machine, kept)
    opened = [number for number, held in (kept.get("steps") or {}).items() if not held.get("commit")]
    if opened:
        # Met in the owner's real build (2026-12-17): refused twice with only why, and nothing said what comes first or did it.
        raise Refused(f"step {opened[0]} is open" + (f", with its work in it ({len(loose)} files changed and in no commit, the first: {loose[0][3:]})" if loose else "")
                      + ": it is closed first, then the plan brought in. `python3 -I "
                      f"{_HERE.as_posix()}/conduct.py run {start.relative(read, read['folder'])} --command COMMAND --audit` closes it (its gate run by script where "
                      "nothing lacks, else one session started again to finish it and gate it) and goes on with the steps; on the owner's machine `steer.py next "
                      "--do` does it, then brings the plan in")
    if loose:
        raise Refused(f"{len(loose)} files are changed and in no commit (the first: {loose[0][3:]}), and no step is open: they are committed with the step they "
                      "belong to, or removed, then this is run again")
    default = start.default_branch(read, machine)
    if not default:
        raise Refused("no default branch is known in the VM's copy: it is named by the stack's `Branch:`, and fetched from the code host")
    code, said = machine.git("fetch", "-q", "origin", default)
    if code != 0:
        raise Refused(f"{default} could not be fetched from the code host ({last(said)}): the VM reaches it over https (`gh auth status` there), and this is run again")
    there = f"refs/remotes/origin/{default}"
    if machine.git("merge-base", "--is-ancestor", there, "HEAD")[0] == 0:
        print(f"The build's branch holds {default} as the code host has it already: nothing is brought in.", file=out)
        return 0
    code, said = machine.git("merge", "--no-edit", "-q", "-m", f"Bring in {default}: the plan as merged again", there)
    if code != 0:
        machine.git("merge", "--abort")
        raise Refused(f"{default} does not merge into the build's branch on its own ({last(said)}): the merge is taken back, and the conflict is looked at by hand")
    print(f"{default} is brought into the build's branch from the code host ({machine.git('rev-parse', 'HEAD')[1].strip()[:7]}). Next, in the VM: "
          f"`python3 -I {_HERE.as_posix()}/start.py register {start.relative(read, read['folder'])}` makes the register again from the plan as merged.", file=out)
    return 0


def said_next(read, machine, out):
    """`next`: where the build stands and the command that comes next, from the records alone. Outside the VM only the register can be asked of it,
    so the rest is asked inside."""
    try:
        kept = start.kept_register(read, machine)
    except register.Unreadable as error:
        raise Refused(f"{error}") from None
    except start.Unasked as error:
        raise Refused(f"the VM could not be asked for the register ({error}): it is asked again once the VM answers") from None
    if machine.where() != "inside" and kept is not None:
        print(f"The build of {read['folder'].name} has started ({start.state(read, kept)}): every record after the register is in the VM's copy of the project, "
              f"so where it stands is asked there: `python3 -I {_HERE.as_posix()}/conduct.py next {start.relative(read, read['folder'])}`, inside the VM.", file=out)
        return 0
    return where_it_stands(read, machine, kept, out)


def where_it_stands(read, machine, kept, out):
    found, next_ = stands(read, machine, kept)
    print(f"Where the build of {read['folder'].name} stands, from its records alone (nothing was run):", file=out)
    for stage, how, words in found:
        print(f"- {stage}: {how}: {words}", file=out)
    running = running_now(read, kept)
    if running:
        print("Running now, or left running:", file=out)
        for each in running:
            print(f"- {each}", file=out)
    print(f"Next: {next_}", file=out)
    return 0


AGAIN_WORDS = "`steer.py next --do` (in the VM, `conduct.py run SLICE --command COMMAND --audit`, or `conduct.py end` at the end) runs it again"


def session_named(name):
    """What a session's folder holds, by its name in `sessions/`: a step's builder, step 0's, the cut's, a fixer's, or a reader of the end's."""
    if name == "step-0":
        return "step 0's session"
    if name.startswith("step-"):
        return f"step {name[5:]}'s builder session"
    if name == "cut":
        return "the cut's session"
    if name.startswith("fix"):
        return f"the fixer's session ({name})"
    return f"the end's reader {name}"


def minutes_since(stamp):
    try:
        began = datetime.datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        return None
    return max(0, round((datetime.datetime.now(datetime.timezone.utc) - began).total_seconds() / 60))


def running_now(read, kept):
    """What runs now, or was left running, from the records alone, a line each (met in the owner's real build, 2026-12-17: "stuck on step 7 with no
    way to check the status", its audit running and nothing saying so): each session begun and not ended (`sessions/NAME/K/began.json` without
    `ended.json`), with its minutes of its ceiling and its turns (`record.jsonl`); each audit begun and not done (`audit-N.json`'s `running since`
    without `done at`), with its changes tried of all, its findings so far and how many at a time. Alive or not by its lock (`session.lock`,
    `audit-N.lock`), held while its process lives: one whose lock nothing holds (the VM was stopped) is said as left running, not alive."""
    found = []
    folder = read["made"] / SESSIONS
    for each in sorted(folder.glob("*/*/" + sessions.BEGAN)) if folder.is_dir() else []:
        there = each.parent
        if (there / sessions.ENDED).is_file():
            continue
        try:
            began = json.loads(each.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        what, turns = session_named(there.parent.name), sessions.turns(there / "record.jsonl")
        if sessions.is_alive(there):
            ceiling = f" of its {began['minutes']:g}" if began.get("minutes") else ""
            found.append(f"{what}: running since {began.get('began')}, {minutes_since(began.get('began'))}{ceiling} minutes, {turns} turns so far; alive "
                         f"(its process holds {start.relative(read, there)}/{sessions.LIVE}.lock)")
        else:
            found.append(f"{what}: left running, not alive (begun {began.get('began')}, {turns} turns, and nothing holds its lock: the VM was stopped, or its "
                         f"process ended unrecorded): {AGAIN_WORDS}")
    for number, held in sorted((kept or {}).get("steps", {}).items(), key=lambda each: int(each[0])):
        if not held.get("commit"):
            continue
        audit = builder.audited(read, number, held["commit"])
        if not audit.get("running since") or audit.get("done at"):
            continue
        made, total, count = len(audit["changes"]), audit.get("to make", 0), len(builder.findings(audit))
        how = (f"side by side, {audit['at a time']} at a time" if audit.get("at a time", 1) > 1 else
               "ONE CHANGE AT A TIME" + (f" ({audit['one at a time']})" if audit.get("one at a time") else ""))
        far = f"{made} of {total} changes tried, {count} findings so far, {how}"
        if audit_running(read, number):
            found.append(f"the audit of step {number}: running since {audit['running since']}, {minutes_since(audit['running since'])} minutes: {far}; alive "
                         f"(its process holds {start.made_in(read)}/{AUDITING.format(number=number)}.lock)")
        else:
            found.append(f"the audit of step {number}: left running, not alive (begun {audit['running since']}; {far}): {AGAIN_WORDS}, and it goes on "
                         "where it stopped")
    return found


# --- the end of a slice (stages 18 to 22) -------------------------------------------------------------------------------------

TEXTS = _HERE.parent / "steps"
TEXT_OF = {**{kind: TEXTS / "20-readers" / "eval" / f"{kind}-text.md" for kind in ("cold", "walk", "tests", "code", "structure", "security", "reliability",
                                                                                   "accessibility", "matching")},
           **{kind: TEXTS / "22-fix" / "eval" / f"{kind}-text.md" for kind in ("lead", "sorting", "grave", "fix", "fix-read")},
           "build": TEXTS / "17-build" / "eval" / "shape-text.md", "step0": TEXTS / "17-build" / "eval" / "step0-text.md", "cut": TEXTS / "17-build" / "eval" / "cut-text.md",
           "journey": TEXTS / "17-build" / "eval" / "journey-text.md", "principles": TEXTS / "17-build" / "eval" / "principles-text.md",
           "principles journeys": TEXTS / "17-build" / "eval" / "principles-journeys-text.md",
           "planner": planner.TEXT, "planner against": planner.AGAINST,
           "principles fix": TEXTS / "22-fix" / "eval" / "principles-fix-text.md"}       # the plan's planner's, which `planner.py` fills: carried with the rest
ANGLES = ("tests", "code", "structure", "security", "reliability")      # and accessibility, where the slice has a screen
RUNNING = ("walk", "security", "reliability", "accessibility", "lead")   # the product started for them in their room, emptied, at their own port
UNINSTALLED = ("cold", "matching", "sorting", "grave")                   # no install in their room: the cold reader follows the README, the others run no code
WRITES = {"walk": "walk.jsonl", "matching": "groups.json", "lead": "leads.jsonl", "sorting": "sorted.jsonl", "grave": "grave.jsonl"}      # every other kind writes findings.jsonl
HEAD_READ = fixing.HEAD_READ                  # the cold read of the delivered head, kept as read/cold-head.jsonl
TRIES = 2                                     # a session whose file does not pass is run once more, then said as failed
ROOMS = None                                  # where the rooms are laid, outside the project: the machine's temporary folder, or the unit tests' own


def away(folder):
    """A room taken away whole: git keeps its objects read-only, and Windows removes no read-only file until it is made writable."""
    def writable(function, path, _):
        try:
            os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
            function(path)
        except OSError:
            pass
    for _ in range(3):
        if sys.version_info >= (3, 12):
            shutil.rmtree(folder, onexc=writable)
        else:
            shutil.rmtree(folder, onerror=writable)
        if not os.path.exists(folder):
            return
        time.sleep(0.5)                          # a product just stopped may hold a file a moment longer

APART = []                                    # (whether a session can be kept apart here, why not), asked once
Stop = type("Stop", (Exception,), {"__doc__": "The end stops here: the words say why, and what to do next."})
Unmended = type("Unmended", (Stop,), {"__doc__": "A check of the end's own still says no after its mends: the owner's, with the check's words."})
MENDS = 2                   # mends of the end's own checks that said no before the pull request, at most, before it is the owner's (`TheEnd.ready`)
MEND = "mend-{number}.jsonl"     # in the build's folder: the checks a mend is handed, one finding a line, `mend-N:K` (`builder.is_mend`)


def kind_of(name):
    return "cold" if name.startswith("cold-") else "walk" if reading.LATE_WALK.fullmatch(name) else name


# The principles way's end by default (the owner's choice of 2026-12-19); the rest only by `--readers`. The walk among them: every other reader read
# as a stranger, with no plan, and none could see a requirement built wrongly (met in the four arms' passes 2 to 4: A938's price on an old renewal
# in three builds of four, and a card form's link that went nowhere).
LEAN = ("cold-1", "cold-3", "structure", "walk")
ROOM_FAULT = "a fault of the room"         # how a session ended whose room started none (`sessions.ended`): no try of it
NOTES = "notes.md"           # in the build's folder: what the principles way's end found and did not fix
SLICE_AUDIT = "slice"                           # the one mutation of the slice's unit tests at the principles way's end, its record `audit-slice.json`


def security_asked(read):
    """Whether the slice's plan asks for the security reader: its security pass (`007_questions/security.md`) holds a thing someone who means harm
    would want that was asked (`yes`), or it was skipped, or it is not there. Read from the pass's own table, which `draw` checks; the pass names
    classes of sensitive values (credentials, a card's token, her details), not money, sign-in and personal data as such."""
    path = read["folder"] / "007_questions" / "security.md"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return True
    if re.search(r"^Skipped at the user's word", text, re.M):
        return True
    part = text.split("## What someone who means harm would want", 1)
    rows = [line.strip().strip("|").split("|") for line in (part[1].split("\n## ", 1)[0] if len(part) > 1 else "").splitlines() if line.strip().startswith("|")]
    return any(len(cells) >= 4 and cells[3].strip().lower().startswith("yes") for cells in rows[2:])


GROUP_MOST = 6         # findings one fix session takes, at most: a larger group is split


def groups_of(names, found, parts):
    """The findings to fix, grouped by the part of the design their file is in (`builder.part_of`), else by the folder that holds the file below the
    source's own (`src/pay`), else by the file at the project's root; each group split to at most `GROUP_MOST`, in the order the findings come."""
    keyed = {}
    for name in names:
        path = str(found[name].get("place") or found[name].get("item") or name).split(":")[0].strip()
        part = builder.part_of(path, parts) if parts and path else None
        folders = pathlib.PurePosixPath(path).parts[:-1]
        below = folders[1:2] if folders and folders[0] in ("src", "lib", "app", "source", "pkg") else ()
        key = part or "/".join(folders[:1] + below) or path
        keyed.setdefault(key, []).append(name)
    return [group[at:at + GROUP_MOST] for group in keyed.values() for at in range(0, len(group), GROUP_MOST)]


def lean_readers(read):
    """The principles way's end by default: two cold readers, the structure reader and the walk, and the security reader where the plan asks for it."""
    return [*LEAN, *(["security"] if security_asked(read) else [])]


def readers_of(read, light):
    """The readers of the slice, by name: three cold readers (two for a light slice), the walk, the angles, and accessibility where there is a screen."""
    return [f"cold-{number}" for number in range(1, (2 if light else 3) + 1)] + ["walk", *ANGLES] + (["accessibility"] if start.has_screens(read) else [])


def the_record(read):
    path = read["made"] / THE_END
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"end": 1, "sessions": [], "fixes": []}


def kept_apart(environ):
    if not APART:
        APART.extend(sessions.apart(environ))
    return APART[0], APART[1]


def reading_session(spec, environ, given, minutes, folder):
    """The seam of the end's sessions: one session in its room (`sessions.py room`: the product started where the spec names one, the session's command
    run on its text, the product stopped), inside a namespace of processes of its own where the machine can make one, ended at `minutes`. (how its
    command ended, or None at the minutes' ceiling; its seconds). What it printed is kept in `folder`. The unit tests put a stand-in here."""
    path = pathlib.Path(folder) / "room.json"
    path.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")
    line = [sys.executable, "-I", str(_HERE / "sessions.py"), "room", str(path)]
    if kept_apart(environ)[0]:
        line = [*sessions.ON_ITS_OWN, *line]
    code, seconds, _wall = sessions.session(line, spec["folder"], environ, pathlib.Path(folder), minutes, given)
    return code, seconds


def own_port(kept):
    """The port of the register's address; Stop where it names none."""
    address = (kept["entries"].get("address") or {}).get("value", "")
    port = urllib.parse.urlsplit(address).port if address else None
    if not port:
        raise Stop(f"the register's address (`{address or 'none'}`) names no port: each reader's product is started at a port of its own, so the address "
                   "names the one it is moved from (`start.py set SLICE address http://127.0.0.1:PORT`)")
    return port


def fakes_of(read, own, kept=None):
    """The ports the register's made-up settings name, the product's own left out: each moved to one of the room's own in the settings the room's
    product is given. A port the tests write fixed is not moved: the end's scripts say it (`end.py ports`), as rooms side by side cannot both run it."""
    kept = kept if kept is not None else register.load(read["register"])
    found = {int(number) for value in (start.made_up_settings(kept) or {}).values() for number in re.findall(r"(?::|^)(\d{4,5})(?![\d.])", str(value))}
    return sorted(port for port in found if 1024 <= port <= 65535 and port != own)


def port_setting(kept, own):
    """The made-up setting that holds the address's port, or None: where there is one, the room moves the product by it alone."""
    return next((name for name, value in (start.made_up_settings(kept) or {}).items() if str(value).strip() == str(own)), None)


def moved_records(copy, read, moves):
    """In the copy's records alone (the register's and the committed entries' `address` and `made-up-settings`), each port of `moves` ({the
    project's: the room's}) written anew: what the room's product is given, and where its readers find it."""
    def anew(value):
        for was, now in moves.items():
            value = re.sub(rf"(?<![\d.]){was}(?![\d.])", str(now), value)
        return value
    for path in (copy / start.made_in(read) / "register.json", copy / start.ENTRIES):
        try:
            held = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for name in ("address", "made-up-settings"):
            entry = (held.get("entries") or {}).get(name)
            if isinstance(entry, dict) and isinstance(entry.get("value"), str):
                entry["value"] = anew(entry["value"])
        path.write_text(json.dumps(held, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def laid(read, machine, kind, place, port, own, fakes=()):
    """The place a session starts from, laid at `place` outside the project: a copy of the project as it stands (its `.git` among it, the build's
    `sessions/` and installed folders not), its port moved to the room's, and each port its made-up settings name (`fakes`: {the project's: the
    room's}) moved too, in the records alone and in no commit; for a cold reader, the cold copy of that (`read.py cold`). The rooms share the machine's network (a session reaches its
    model's service through it), so each holds ports of its own: met in the first real build, two cold readers found "the tests fail when PayRight's
    made-up port is held", and the fixer made the tests' fake fall back to a free port, all of it the rooms meeting at one port.
    The stack's install is run there for every kind that runs code but the cold reader, who follows the README. The plan's folder is left byte for
    byte. (the place's slice, read as the scripts read it, or None for a cold copy)."""
    planning = start.relative(read, read["planning"])
    apart_ = {(read["made"] / SESSIONS).resolve(), (read["made"] / fixing.READ).resolve()}      # no session is shown another's record or a reader's file
    project = read["project"].resolve()

    def left_out(where, names):
        return [name for name in names if name in sessions.SKIPPED - {".git"} or (pathlib.Path(where).resolve() / name) in apart_
                or (name.startswith("fix-read-") and pathlib.Path(where).resolve() == read["made"].resolve())]

    copy = place.with_name(place.name + "-whole") if kind == "cold" else place
    shutil.copytree(project, copy, symlinks=True, ignore=left_out)
    # Only the records are written anew, never a number of the code or its tests (met in the four arms' pass 2: every standalone 18000 in a copy was
    # written anew, prices among them, and the room's tests failed). The product is moved by the made-up setting that holds its port; where none
    # does, as in the protocol's builds, whose step 0 asks for no such setting, the port is written anew where the text writes it as a port, and
    # nowhere else. A port the tests write fixed is said by the end's scripts (`end.py ports`), not moved.
    if port_setting(register.load(read["register"]), own) is None:
        sessions.move_written_port(copy, own, port, skipped=sessions.SKIPPED | {planning.split("/")[0]})
    moved_records(copy, read, {own: port, **dict(fakes)})
    copied = start.load(str(copy / start.relative(read, read["folder"])))
    if kind == "cold":
        reading.cold(copied, place)
        away(copy)
        return None
    if kind not in UNINSTALLED:
        install = start.command_of(read, "install")
        code, said = machine.vm(install, timeout=600, at=place)
        if code != 0:
            raise Stop(f"the stack's install (`{install}`) failed in a copy of the project made for a session ({last(said)}): the copy is the project as it "
                       "stands, so the project's own install is put right first")
    return copied


def outside_said(read, machine, kept, room=None, entries=None):
    """The paragraph `[[outside]]` of a real build: there is no stand-in of ours, so it says so, names the fakes the build's tests use and the made-up
    settings, and, where the room started the product, how it was started, where what it prints goes, and how it is started again. `entries`, where
    given, are the register's entries as the session's place holds them (its port moved), in place of `kept`'s."""
    entries = kept["entries"] if entries is None else entries
    settings = start.made_up_settings({"entries": entries}) or {}
    try:
        found, _allowed = builder.fakes(read, machine, kept)
    except (Refused, start.Refused):
        found = None
    wire = list(dict.fromkeys(f"{stands} (`{path}:{line}`)" for path, line, _says, stands, why in found or [] if stands and not why))
    said = ["No stand-in of an outside system is running here, and there is none to steer: this is a real build, and the only fakes of an outside system "
            "are those its own tests use" + (f": {'; '.join(wire)}." if wire else (", and its tests use none." if found is not None else
                                                                                    ", and which they are could not be read here."))]
    if settings:
        said.append("The product reaches outside only through its made-up settings, " + ", ".join(f"`{name}={value}`" for name, value in settings.items())
                    + ": nothing real answers at a made-up address, so an outside system cannot be made to answer, refuse or fail here but through those fakes, "
                      "driven from a script of your own. What cannot be made to happen so is kept with `ran` false and the command that would show it.")
    else:
        said.append("The build records no setting that reaches outside (the register's `made-up-settings` holds none).")
    if room:
        load_ = (entries.get("load") or {}).get("value", "")
        data = (entries.get("data") or {}).get("value", "")
        said.append(f"The product is running at {start.page_at({'entries': entries})}, started in this folder by `{entries['start']['value']}` "
                    + ("with those settings" if settings else "with no setting of its own")
                    + (f", after what it keeps (`{data}`) was taken away, so that it began empty" if data else "")
                    + f". Its process id is in `{room['pid']}`, and what it prints goes to `{room['printed']}`. To start it afresh, that process is ended by its id, "
                      "and it is started again the same way, in this folder" + (", with the same settings. " if settings else ". ")
                    + (f"What is needed there first is loaded by the register's `load` command, `{load_}`, on made-up files of your own."
                       if load_ else "The register holds no `load` command: what is needed there first is made through the product."))
    return " ".join(said)


def given_files(files, folder, keep=None):
    """The readers' files copied into `folder`, each under its own name; where `keep` is given, each finding not in it is put out as an empty line, so
    that every finding keeps its name (its file's name and its line). [the copies]."""
    folder.mkdir(parents=True, exist_ok=True)
    copied = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        if keep is not None:
            text = "".join(("" if line.strip() and f"{path.stem}:{at}" not in keep else line.rstrip("\r\n")) + "\n"
                           for at, line in enumerate(text.splitlines(), 1))
        (folder / path.name).write_text(text, encoding="utf-8", newline="\n")
        copied.append(folder / path.name)
    return copied


END_CHECK = ("A finding named `mend-N:K` is no reader's: it is a check the end runs before the pull request, which said no in the words above, and "
             "those words are the task. What it names is mended where it is (a journey's step, a file the branch lacks, what fails on a clean clone), and no "
             "test is written for it: the end runs that check again after the commit, and that is what holds it.")


def reproductions(names, found, tried, principled=True):
    """Each finding's reproduction, one a line, for the fixer's `[[reproductions]]`: its lead reproduced, or the command its reader ran, or what the walk did;
    for a check of the end's own (`mend-N:K`), that check, and on the protocol's way how its red is recorded."""
    lines = []
    for name in names:
        each, lead = found[name], tried.get(name)
        if builder.is_mend(name):
            lines.append(f"- `{name}`: `{each['command']}` said no ({each['place']}), as above; the end runs it again after the commit" + (
                "" if principled else f". `python3 -I {_HERE.as_posix()}/builder.py red SLICE --check {name}` records its words as the red where the "
                f"stack's check passes; then the mend, and `green SLICE --check {name}`"))
        elif lead and lead["result"] == "reproduced":
            lines.append(f"- `{name}`: `{lead['command']}` gave: {lead['gave']}")
        elif builder.RED_ROUND.fullmatch(name.rsplit(":", 1)[0]):
            lines.append(f"- `{name}`: the pull request's check failed on the code host ({each['place']}), on what may run nowhere in the VM (a step of the "
                         f"workflow, a setting of the host): its failing lines are above. `python3 -I {_HERE.as_posix()}/builder.py red SLICE --check {name}` "
                         "records the code host's red where the stack's check passes here; then the least change that mends what failed there, and `green "
                         f"SLICE --check {name}`")
        elif "item" in each:
            lines.append(f"- `{name}`: the walk's item {each['item']}, which did not hold: {each['did']}")
        else:
            lines.append(f"- `{name}`: `{each['command']}`, as its reader ran it")
    return "\n".join(lines)


READERS_HELPER = ("cold", "walk", "accessibility", "lead")       # the kinds that drive the product's pages to read it, and write none of its tests


def readers_helper(read, kind):
    """The helper a reader's text names (`[[helper]]`): the one the start laid in the project, where it laid one; else, for a reader that drives the
    product's pages and writes none of its tests, the build's own copy outside the project (`helper/drive.py` of this plugin, run by the session's
    own `python3`), which drives any product over HTTP whatever the stack's language: no `(none: ...)` in the middle of its sentence."""
    kept = register.load(read["register"])
    laid = ((kept or {}).get("helper") or {}).get("uses", "")
    if kind in READERS_HELPER and not laid:
        return (start.HELPER_FROM / start.HELPER[0]).as_posix()
    return laid or start.helper_said(kept)


def values_of(read, place, kind, out_folder, room, given):
    """What a text marks, filled for a real build, by the name it marks it with. `given` is what the kind is handed: {findings, leads, confirmed, fix}."""
    scripts = _HERE.as_posix()
    values = {"out": out_folder.resolve().as_posix(), "scripts": scripts, "helper": readers_helper(read, kind)}
    entries = json.loads((place / start.ENTRIES).read_text(encoding="utf-8")).get("entries", {}) if (place / start.ENTRIES).is_file() else {}
    values["address"] = ((entries.get("address") or {}).get("value") or "").rstrip("/")
    copied = start.load(str(place / start.relative(read, read["folder"]))) if kind != "cold" else None
    machine = start.Machine(place)
    if copied is not None:
        kept = register.load(copied["register"])
        values.update(start.stack_values(copied))
        slice_ = start.relative(read, read["folder"])
        values.update({"slice": slice_, "made": start.made_in(read), "items": f"python3 -I {scripts}/read.py items {slice_}"})
        if kind in ("tests", "code"):
            values["handed"] = "\n".join(reading.handed(copied, machine, kept, tests=kind == "tests"))
        values["outside"] = outside_said(copied, machine, kept, room)
        if kind == "walk":
            values["kept in mind"] = kept_in_mind_said(copied)
    else:       # a cold copy holds no plan and no register: the fakes are read in the project, the settings as the copy's drawn entries hold them
        values["outside"] = outside_said(read, start.Machine(read["project"]), register.load(read["register"]), entries=entries)
    if given.get("findings") is not None:
        values["findings"] = " ".join(sessions.quoted(path.resolve().as_posix()) for path in given["findings"])
        values["readers"] = "\n".join(f"- `{path.resolve().as_posix()}` ({path.stem})" for path in given["findings"])
    if given.get("leads") is not None:
        values["leads"] = sessions.listed(given["leads"])
    if given.get("confirmed") is not None:
        values["confirmed"] = sessions.listed(given["confirmed"]) if given["confirmed"] else "(none handed: what each said a person met is read in the fix's message and its tests)"
    if kind == "sorting":
        values["stages"] = ", ".join(builder.STAGES)
    if kind == "grave":
        values["defects"] = fixing.defects_listed(given["defects"], given["found"], given["tried"])
        values["pages"] = fixing.pages_said(given["pages"])
    if given.get("fix"):
        base, commit = given["fix"]
        machine_ = start.Machine(place)
        moved = sorted(start.changed(machine_, base, commit))
        values["fix"] = (f"the commit {commit} on {base}: `git diff {base} {commit}` in the project shows what it changed, in "
                         + ", ".join(f"`{path}`" for path in moved) + f"; its message: {machine_.git('log', '-1', '--format=%s', commit)[1].strip()}")
    return values


def filled(kind, values):
    if not TEXT_OF[kind].is_file():
        raise Stop(f"the text a {kind} session is handed, {TEXT_OF[kind].name}, is not in this plugin: it comes with a later "
                   "release, and no session is started without its text. The build stops here for the owner")
    text = TEXT_OF[kind].read_text(encoding="utf-8")
    unknown, text = sessions.fill(text, values)
    if unknown:
        raise Stop(f"the text {TEXT_OF[kind].name} marks a place this script has no value for ({', '.join('[[' + each + ']]' for each in unknown)}): the mark is "
                   "written as one of " + ", ".join(f"[[{each}]]" for each in sorted(values)) + ", or its value is added to `values_of` of build/conduct.py")
    return text


def checked(kind, path, given):
    """(whether the session's file holds, what its script said), read by `read.py` or `fix.py` as each kind's file is."""
    if not path.is_file():
        return False, f"the session wrote no {path.name} in its folder"
    try:
        if kind == "walk":
            found = reading.read_walk(path, given["items"])
            return True, ", ".join(f"{sum(1 for _at, step in found if step['result'] == result)} {result}" for result in reading.RESULTS)
        if kind == "matching":
            lines, _defects = reading.match(path, given["findings"])
            return True, lines[0]
        if kind == "lead":
            tried = fixing.read_leads(path, given["all"])
            return True, f"{len(tried)} leads tried, {sum(1 for each in tried.values() if each['result'] == 'reproduced')} reproduced"
        if kind == "sorting":
            sorted_ = fixing.read_sorted(path, list(given["confirmed"]))
            return True, ", ".join(f"{way} {sum(1 for _at, each in sorted_ if each['goes'] == way)}" for way in fixing.WAYS)
        if kind == "grave":
            held = fixing.read_grave(path, given["grave given"])
            return True, ", ".join(f"{harm} {sum(1 for _at, each in held if each['harm'] == harm)}" for harm in fixing.HARMS)
        found = reading.read_findings(path)
        return True, f"{len(found)} findings, {sum(1 for _at, each in found if each['grave'])} grave, {sum(1 for _at, each in found if each['ran'])} run"
    except (reading.Refused, fixing.Refused, start.Refused, Refused) as error:
        return False, str(error)[:1000]


class TheEnd:
    """One conducting of a slice's end: what it was given, its record (`end-conducted.json`), and what it says."""

    def __init__(self, read, machine, command, out, light=False, options=()):
        self.read, self.machine, self.command, self.out, self.light, self.options = read, machine, command, out, light, list(options)
        self.record, self.lock = the_record(read), threading.Lock()
        self.folder = start.relative(read, read["folder"])
        # A reading alone, for a comparison (`e2e/arms.py`): the readers named (`--readers`), and no fixer (`--no-fix`): after the readers the end
        # stops, and the scripts' refusals are said and read past, as nothing is to be fixed or sent.
        self.chosen, self.fixing, self.stop_at = None, True, None
        # A stop in dollars (`--stop-at`, the four arms' runner's): checked before each session, and the readers then started one after another, so that
        # the stop is passed by one session at most (met in the four arms' pass 3: each end passed a stop of $10 by $1.30 to $1.75, between the runner's checks).

    def keep(self):
        with self.lock:
            start.write(self.read["made"] / THE_END, json.dumps(self.record, indent=2, ensure_ascii=False) + "\n")

    def say(self, words):
        with self.lock:
            print(words, file=self.out)

    def kept(self):
        try:
            return register.load(self.read["register"])
        except register.Unreadable as error:
            raise Stop(f"the register is not as the builder's script wrote it ({error})") from None

    def tries(self, name):
        """The tries of a session so far: not one whose room started none (the product gave no answer at its port), which is no try of the session."""
        return [each for each in self.record["sessions"] if each["name"] == name and each.get("how") != ROOM_FAULT]

    # --- one session --------------------------------------------------------------------------------------------------------

    def one(self, name, kind, given, keep_as):
        """One session of `kind`, tried up to twice where its file does not pass: (whether its file held, what its script said). Its file is kept as
        `keep_as`; each try is kept in the record with its cost, minutes and how it ended."""
        held, said = False, "not run"
        while not held and len(self.tries(name)) < TRIES:
            held, said = self.tried(name, kind, given, keep_as)
        return held, said

    def stopped_at(self, name):
        """Stop where the build's sessions have spent the stop given, before `name` is started."""
        if self.stop_at is not None:
            spent = spent_so_far(self.read)
            if spent >= self.stop_at:
                raise Stop(f"the stop given is reached: ${spent:.2f} spent by the build's sessions, at or past ${self.stop_at:g}, before {name} was started")

    def tried(self, name, kind, given, keep_as, head=None):
        self.stopped_at(name)
        read, kept = self.read, self.kept()
        attempt = len(self.tries(name)) + 1
        model = sessions.MODELS[kind]
        minutes = sessions.STALL_MINUTES
        folder = read["made"] / SESSIONS / name / str(attempt)
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir(parents=True)
        room_at = pathlib.Path(tempfile.mkdtemp(prefix=f"kd-end-{name}-", dir=ROOMS))
        with self.lock:
            self.rooms = [*getattr(self, "rooms", []), room_at.resolve().as_posix()]
        out_folder, place = room_at / "out", room_at / "project"
        (out_folder / "work").mkdir(parents=True)
        own = own_port(kept)
        bound = fakes_of(read, own, kept)
        try:
            ports, locks = sessions.claim(count=1 + len(bound), never=(own, *bound))
        except sessions.Taken as error:
            away(room_at)
            raise Stop(f"{error}: no port could be held for {name}'s product; runs that are over are left to end, and the end is run again") from None
        try:
            self.say(f"- {name} ({kind}, {model}, try {attempt}): its room is laid")
            laid(read, self.machine, kind, place, ports[0], own, dict(zip(bound, ports[1:])))
            if given.get("walk left") is not None:        # a late walk: `read.py items` and `walk` in its room keep to the items no walk lists
                start.write(place / start.made_in(read) / reading.WALK_LEFT, json.dumps(given["walk left"], indent=1) + "\n")
            if kind in ("matching", "lead", "sorting"):
                files = given_files(given["files"], out_folder / "findings", given.get("keep"))
                given = {**given, "findings": files}
            if kind == "grave":           # what its file is held against, beside it, for `fix.py grave` in its room and for the check after it
                held_against = {"defects": [each["key"] for each in given["defects"]], "pages": given["pages"], "project": place.resolve().as_posix()}
                start.write(out_folder / fixing.GRAVE_GIVEN, json.dumps(held_against, indent=1, ensure_ascii=False) + "\n")
                given = {**given, "grave given": held_against}
            room = {"pid": (room_at / "product.pid").as_posix(), "printed": (room_at / "product-output.txt").as_posix()} if kind in RUNNING else None
            text = filled(kind, values_of(read, place, kind, out_folder, room, given))
            start.write(folder / "text.md", text)
            spec = {"folder": str(place), "command": self.command}
            if room:
                copied = register.load(start.load(str(place / self.folder))["register"])
                data = (copied["entries"].get("data") or {}).get("value", "")
                if data:
                    target = place / data.strip("/")
                    shutil.rmtree(target, ignore_errors=True) if target.is_dir() else target.unlink(missing_ok=True)
                spec.update(start=copied["entries"]["start"]["value"], settings=start.made_up_settings(copied) or {}, port=ports[0], **room)
            can, why = kept_apart(self.machine.environ)
            environ = {**self.machine.environ, "KD_SESSION": name, "KD_KIND": kind, "KD_MODEL": model, "KD_MAX_MINUTES": f"{minutes:g}",
                       "KD_SLICE": self.folder, "KD_OUT": out_folder.resolve().as_posix(), builder.REGISTER_AT: str(read["register"]),
                       sessions.END_MARK: room_at.resolve().as_posix(),
                       "BASH_DEFAULT_TIMEOUT_MS": str(sessions.READER_SHELL_WAIT), "BASH_MAX_TIMEOUT_MS": str(sessions.READER_SHELL_WAIT)}
            began = start.now()
            code, seconds = reading_session(spec, environ, text, minutes, folder)
            left = sessions.left_from(sessions.END_MARK, room_at.resolve().as_posix())
            if left:
                self.say(f"- {name}: {len(left)} processes it started outlived its session, and are ended now")
            path = out_folder / WRITES.get(kind, "findings.jsonl")
            held, said = checked(kind, path, given)
            if held:
                start.write(keep_as, path.read_text(encoding="utf-8"))
            for each in ("product-output.txt",):
                if (room_at / each).is_file():
                    shutil.copyfile(room_at / each, folder / each)
            entry = {"name": name, "kind": kind, "try": attempt, "model": model, "began": began, "ended": code, "seconds": seconds,
                     **of_the_record(folder, code), "ceilings": {"minutes": minutes},
                     "apart": "yes" if can else f"no: {why}", "file": {"held": held, "said": said}, "kept in": start.relative(read, folder),
                     **({"kept as": start.relative(read, keep_as)} if held else {}), **({"head": head} if head else {})}
            with self.lock:
                self.record["sessions"].append(entry)
            self.keep()
            if entry["how"] == ROOM_FAULT:
                # Met in the owner's build on 0.1.27: a fix made the product need a setting the register did not have, the rooms' product gave no
                # answer, and sessions that never began were counted as the tries. No try is counted, and the end says why none started.
                printed = (folder / "product-output.txt").read_text(encoding="utf-8", errors="replace").strip().splitlines() if (folder / "product-output.txt").is_file() else []
                raise Stop(f"{name}'s room started no session: the product, started with the register's made-up settings, gave no answer at its port "
                           f"({printed[-1].strip() if printed else 'it printed nothing'}). Where it needs a setting the register lacks, it is written with "
                           "`start.py set SLICE made-up-settings \"NAME=VALUE ...\"` (every setting the product reads, each made up), and the end run again")
            self.say(f"- {name}: {entry['how']} ({entry['why']}); {round(seconds / 60, 1)} minutes"
                     + ("" if can else f"; not kept apart from the other sessions here ({why})")
                     + f"; its file {'holds' if held else 'does not hold'}: {said[:400]}")
            return held, said
        finally:
            for lock in locks:
                lock.close()
            away(room_at)

    # --- the order --------------------------------------------------------------------------------------------------------

    def scripts(self, halt=True):
        """Stages 18 and 19: `end.py all` on the slice as it stands, where its record is not of the head or holds what stopped the end; a grave finding
        of the scripts or a check refused stops the end before any reader is paid for. After a mend (`halt` false), a grave finding a builder can mend
        does not stop it: the checks before the pull request say it, and the next mend takes it (a secret or the owner's own data in a commit, and a
        refusal, still stop it)."""
        head = self.machine.git("rev-parse", "HEAD")[1].strip()
        held = requesting.end_record(self.read)
        if not held or held.get("commit") != head or troubled(held):
            self.say(f"The end's scripts (`end.py all`) on the slice at {head[:7]}:")
            scripts_run(self.folder, self.options, self.out, self.machine)
            held = requesting.end_record(self.read)
        if not held or held.get("commit") != head:
            raise Stop(f"`end.py all` left no record of the slice at {head[:7]} ({start.made_in(self.read)}/{ending.RECORD}): what it said above is put right, and the end run again")
        grave = [(each["check"], one) for each in held["checks"] for one in each.get("findings", []) if one.get("grave")]
        refused = [each for each in held["checks"] if each.get("refused")]
        if refused and not grave and not self.fixing:
            self.say("- the end's scripts refused, and the reading goes on (--no-fix): " + "; ".join(f"{each['check']}: {each['refused'][:200]}" for each in refused))
            refused = []
        if grave and not halt and not refused and all(check != "scans" for check, _one in grave):
            self.say(f"- the end's scripts at {head[:7]} found {len(grave)} grave, which the checks before the pull request say, and a mend takes: "
                     + "; ".join(f"{check}: {one['place']}: {one['says'][:200]}" for check, one in grave))
            return
        if grave or refused:
            raise Stop("before any session is started, the end's scripts stand in the way:\n"
                       + "\n".join(f"- grave: {check}: {one['place']}: {one['says'][:300]}" for check, one in grave)
                       + ("\n" if grave and refused else "") + "\n".join(f"- refused: {each['check']}: {each['refused'][:300]}" for each in refused)
                       + "\nA secret or the owner's own data in a commit is taken out of the branch's history, anything else grave is fixed by a fix step, and a "
                         "refusal is put right as it says; then the end is run again, which runs the scripts again first")
        self.say(f"- the end's scripts at {head[:7]}: {sum(len(each.get('findings', [])) for each in held['checks'])} findings, none grave, none refused")

    def readers(self):
        """Stages 20 and 21: each reader not yet run, side by side, each in its room; a reader whose file did not pass twice is said as failed."""
        read = self.read
        kept = self.kept()
        items = [name for name, _what in reading.items(read, kept)]
        folder = read["made"] / fixing.READ
        names = self.chosen or readers_of(read, self.light)
        waiting = [name for name in names if not (folder / f"{name}.jsonl").is_file() and len(self.tries(name)) < TRIES]
        if waiting and not self.record.get("readers at"):       # the head the readers read: the cold read of the delivered head is made where it moved
            self.record["readers at"] = self.machine.git("rev-parse", "HEAD")[1].strip()
            self.keep()
        if waiting:
            can, why = kept_apart(self.machine.environ)
            self.say(f"The readers, side by side ({', '.join(waiting)})" + ("" if can else f"; not kept apart from each other here: {why}")
                     + "; the rooms share the machine's network, so each holds ports of its own, its product's and its tests' fakes':")
        stops, threads = [], []

        def run_one(name):
            try:
                self.one(name, kind_of(name), {"items": items}, folder / f"{name}.jsonl")
            except Stop as error:
                stops.append(f"{name}: {error}")
            except (Refused, start.Refused, reading.Refused, fixing.Refused, register.Unreadable, OSError) as error:
                stops.append(f"{name}: {error}")

        for name in waiting:
            self.stopped_at(name)
            thread = threading.Thread(target=run_one, args=(name,))
            thread.start()
            threads.append(thread)
            if self.stop_at is not None:      # one after another under a stop, so that it is passed by one session at most
                thread.join()
        for thread in threads:
            thread.join()
        if stops:
            raise Stop("the room of a reader could not be laid or run:\n" + "\n".join(f"- {each}" for each in stops))
        failed = [name for name in names if not (folder / f"{name}.jsonl").is_file()]
        for name in failed:
            self.say(f"- {name} failed: its file did not pass twice ({self.tries(name)[-1]['file']['said'][:300]}); the end goes on without it")
        self.say(f"- the readers: {len(names) - len(failed)} of {len(names)} kept in {start.made_in(read)}/{fixing.READ}/" + (f"; failed: {', '.join(failed)}" if failed else ""))

    def matching(self):
        read = self.read
        files, groups = requesting.readers_files(read), read["made"] / fixing.READ / "groups.json"
        if groups.is_file():
            return
        found, _readers = reading.leads(files)
        if not found:
            start.write(groups, "[]\n")
            self.say("- the matching: no reader found anything, so no session: its groups are none")
            return
        held, said = self.one("matching", "matching", {"files": files}, groups)
        if not held:
            raise Stop(f"the matching's file did not pass twice ({said[:400]}): the readers' findings are put in groups by hand as `read.py match` takes them, kept as "
                       f"{start.made_in(read)}/{fixing.READ}/groups.json, and the end run again")
        self.say(f"- the matching: {said}")

    def leads(self):
        read = self.read
        folder = read["made"] / fixing.READ
        files = requesting.readers_files(read)
        found, _readers = reading.leads(files)
        path = folder / "leads.jsonl"
        to_try = {name: each for name, each in found.items() if fixing.to_try(name, each)}
        if not path.is_file() and to_try:
            head = self.machine.git("rev-parse", "HEAD")[1].strip()
            held, said = self.one("lead", "lead", {"files": files, "leads": to_try, "all": found}, path)
            if held:
                self.record["leads at"] = head
                self.keep()
            if not held:
                raise Stop(f"the leads' file did not pass twice ({said[:400]}): each lead is tried by hand and kept as `fix.py leads` takes them, in "
                           f"{start.made_in(read)}/{fixing.READ}/leads.jsonl, and the end run again")
            self.say(f"- the leads: {said}")
        tried = fixing.read_leads(path, found) if path.is_file() else {}
        sure = fixing.confirmed(found, tried)
        sorted_path = folder / "sorted.jsonl"
        if not sorted_path.is_file():
            if not sure:
                start.write(sorted_path, "")
                self.say("- the sorting: no finding is confirmed, so no session")
            else:
                held, said = self.one("sorting", "sorting", {"files": files, "keep": set(sure), "confirmed": {name: found[name] for name in sure}}, sorted_path)
                if not held:
                    raise Stop(f"the sorting's file did not pass twice ({said[:400]}): each confirmed finding is sent one of the five ways by hand, as `fix.py sort` "
                               f"takes them, in {start.made_in(read)}/{fixing.READ}/sorted.jsonl, and the end run again")
                self.say(f"- the sorting: {said}")
        return found, tried, sure

    def fixer(self, names, found, tried, which, rows_too=()):
        """One fixer (`fix`, the step's gate checked and the audit run on its lines): Stop where its step is not committed, or a finding waits on a gap."""
        self.stopped_at(f"the fixer of {which}")
        read, kept = self.read, self.kept()
        model = sessions.MODELS["fix"]
        minutes = sessions.STALL_MINUTES
        step = str(max(map(int, kept.get("steps") or {"0": None})) + 1)
        with self.lock:
            self.record["fixes"].append({"for": which, "step": step, "findings": list(names), "began": start.now()})
        self.keep()

        def text(number):
            values = {"step": number, "step arguments": f"{number} {builder.FIX} " + " ".join(names), "slice": self.folder, "made": start.made_in(read),
                      "scripts": _HERE.as_posix(), "helper": start.helper_said(kept),
                      "confirmed": sessions.listed({name: found[name] for name in names}) + (
                          f"\n\nThe plan's planner answered these findings in the plan, in {', '.join(rows_too)} (`{start.relative(read, read['folder'])}`): "
                          "the fix builds what that answer says, and its step holds it." if rows_too else ""),
                      "reproductions": reproductions(names, found, tried, principled=builder.way_of_build(conducting(read)) == "principles"),
                      "end check": END_CHECK if any(builder.is_mend(name) for name in names) else "",
                      "outside": outside_said(read, self.machine, kept), **journey_places(read, kept), **method_places(read, kept)}
            if builder.way_of_build(conducting(read)) == "principles":
                return filled("principles fix", {**principles_values(read, kept, {"step": number, "rows": list(names)}, 0), **values})
            return filled("fix", values)

        more = {"KD_SESSION": f"fix-{step}", "KD_KIND": "fix", "KD_MODEL": model, "KD_MAX_MINUTES": f"{minutes:g}",
                "BASH_DEFAULT_TIMEOUT_MS": str(sessions.SHELL_WAIT_DEFAULT), "BASH_MAX_TIMEOUT_MS": str(sessions.SHELL_WAIT)}
        self.say(f"The fix ({which}, {model}): {', '.join(names)}")
        if fix(read, self.machine, kept, list(names), self.command, self.out, audited=True, text=text, more=more, minutes=minutes,
               rows_too=rows_too) != 0:
            if step in self.left():
                return None
            raise Stop(f"the {which} did not end in a commit of its gate, as said above: fix step {step} is put right by hand (`builder.py next SLICE` says what it "
                       "lacks), or its findings written down for the owner; a fixer is never started again on its own")
        return step

    def committed(self, step):
        """The fix step as its gate committed it, each finding in it whose fixer met a gap left for an issue first (`left`); None where it held only such
        findings and was taken out, or where no step was made. Stop where it was never opened, or is open and not committed."""
        if step is None:
            return None
        self.left()
        held = (self.kept().get("steps") or {}).get(step) or {}
        if not held and step in self.record.get("left steps", []):
            return None
        if not held:
            raise Stop(f"fix step {step} was never opened by its fixer: its findings are fixed by hand in a step of that number (`conduct.py fix SLICE FINDING ... "
                       "--command COMMAND --audit`), or written down for the owner; a fixer is never started again on its own")
        if not held.get("commit"):
            raise Stop(f"fix step {step} is open and not committed: its gate comes first (`builder.py next SLICE` says what it lacks); a fixer is never started "
                       "again on its own, and the end run again once it is committed")
        if held.get(builder.BROKE):
            self.say(f"- fix step {step} broke on its way, and mended before its commit: " + "; ".join(builder.said_broken(each["tests"]) for each in held[builder.BROKE]))
        return held

    def slice_mutation(self):
        """The principles way's one mutation (the owner's choice of 2026-12-19): the audit over the slice's unit tests, from step 0's commit to the head,
        under a step of its own name so that no step's record is touched; what no test noticed goes to the pull request as questions, and refuses
        nothing. Not run again on a head it has run on."""
        kept, head = self.kept(), self.machine.git("rev-parse", "HEAD")[1].strip()
        held = builder.audited(self.read, SLICE_AUDIT, head)
        if held.get("changes") and (self.record.get("mutation") or {}).get("commit") == head:
            return
        base = (kept.get("step 0") or {}).get("commit")
        if not base:
            return
        trial = copy.deepcopy(kept)
        trial["steps"][SLICE_AUDIT] = {"rows": [row["name"] for row in register.criteria(kept)], "way": "principles", "base": base, "commit": head}
        said = io.StringIO()
        self.say(f"The mutation of the slice's unit tests, from step 0's commit to {head[:7]} (questions for the pull request, no gate):")
        try:
            builder.audit(self.read, self.machine, trial, SLICE_AUDIT, said)
        except (Refused, start.Refused) as error:
            self.record["mutation"] = {"commit": head, "refused": str(error), "at": start.now()}
            self.keep()
            self.say(f"- it could not be run: {error}")
            return
        found = builder.audited(self.read, SLICE_AUDIT, head).get("findings") or []
        self.record["mutation"] = {"commit": head, "findings": len(found), "kept in": start.relative(self.read, builder.audit_file(self.read, SLICE_AUDIT)), "at": start.now()}
        self.keep()
        self.say(f"- {len(found)} changes no unit test noticed, each a question about the tests in the pull request")

    def fix_read(self, step, first=None):
        """The fix read once by a fresh reader, in a copy of its own: its file kept as `fix-read-N.jsonl` in the build's folder, beside the readers'.
        With `first`, the fix steps from that one to `step` read together, from the first's base."""
        read = self.read
        path = read["made"] / f"fix-read-{step}.jsonl"
        name = f"fix-read-{step}"
        if path.is_file() or len(self.tries(name)) >= TRIES:
            return path
        held = self.committed(step)
        if held is None:
            return path
        steps = self.kept().get("steps") or {}
        among = sorted((number for number in steps if first is not None and int(first) <= int(number) <= int(step) and steps[number].get("commit")), key=int) or [step]
        rows = {row for number in among for row in steps[number].get("rows", [])}
        fixed = {name_: each for name_, each in reading.leads(requesting.readers_files(read))[0].items() if name_ in rows}
        ok, said = self.one(name, "fix-read", {"confirmed": fixed, "fix": (steps[among[0]]["base"] if first is not None else held["base"], held["commit"])}, path)
        self.say(f"- the fix read once ({name}): " + (said if ok else f"its file did not pass twice ({said[:300]}); the end goes on without it"))
        return path

    def the_fix(self, found, tried, sure):
        """Stage 22's fix: one fixer for what went to the fix, its fix read once, the scripts again; a second fix only for what the first broke, which the
        fix's reader ran (or the first fix's gate recorded and did not mend); then it stops."""
        read = self.read
        if builder.way_of_build(conducting(read)) == "principles":
            return self.lean_fix(found, tried, sure)
        sorted_ = {each["finding"]: each for _at, each in fixing.read_sorted(read["made"] / fixing.READ / "sorted.jsonl", sure)}
        fixes = {each["for"]: each for each in self.record["fixes"]}
        first = fixes.get("the first fix")
        if first is None:
            names = [name for name in sure if sorted_[name]["goes"] == "the fix" and name not in requesting.fixed_findings(self.kept())]
            if not names:
                return
            step = self.fixer(names, found, tried, "the first fix")
        else:
            step = first["step"]
        held = self.committed(step)
        self.after_planning(found, tried)
        if held is None:            # every finding of the first fix met a gap: nothing was changed, so nothing is read
            return
        path = self.fix_read(step)
        self.scripts(halt=False)
        if fixes.get("the second fix") is None:
            broke = {f"{path.stem}:{at}": each for at, each in reading.read_findings(path) if each["ran"]} if path.is_file() else {}
            broke = {name: each for name, each in broke.items() if name not in requesting.fixed_findings(self.kept())}
            if broke:
                second = self.fixer(list(broke), broke, {}, "the second fix")
                if self.committed(second) is not None:
                    self.scripts(halt=False)
                    self.say("- the second fix is committed and audited, and not read again: then it stops (`design/build-phase.md`, section 7)")
        else:
            self.committed(fixes["the second fix"]["step"])

    def lean_fix(self, found, tried, sure):
        """The principles way's fix (the owner's choice of 2026-12-19; met in the four arms' pass 3, where one fixer took 18 findings and its mend of
        one made another grave; and in the owner's build on 0.1.27, where 38 fixers ran one after another): only what went to the fix and is grave is
        fixed; the rest are notes, each filed as an issue with the pull request. A part of the design at a time (`groups_of`, six findings at most): a
        fixer of its own, each finding's test seen failing first, one fix step and one commit, whose gate runs the whole suite. Then one fix's reader
        over them all, whose findings stand: one round, then it stops."""
        read, kept = self.read, self.kept()
        sorted_ = {each["finding"]: each for _at, each in fixing.read_sorted(read["made"] / fixing.READ / "sorted.jsonl", sure)}
        rows = {row["name"] for row in register.criteria(kept)}
        done = requesting.fixed_findings(kept)
        bound = [name for name in sure if sorted_[name]["goes"] == "the fix" and name not in done]
        walked = lambda name: bool(name.rsplit(":", 1)[0] == "walk" or reading.LATE_WALK.fullmatch(name.rsplit(":", 1)[0]))   # noqa: E731 - a requirement not met
        # Only what is grave (the owner's word for 0.1.29, met in their build on 0.1.27: 38 fix sessions one after another, nine hours): a finding that
        # is not grave, whatever requirement it touches, is filed as an issue with the pull request.
        chosen = [name for name in bound if found[name].get("grave")]
        # What the sorting sent to planning or research goes to the plan's planner, as a builder's gap does; what comes back as a real change of the
        # plan is fixed in the same pass, as a finding that breaks a requirement (the owner's choice of 2026-12-19).
        asked = self.record.setdefault("asked", {})
        # And what the sorting sent to the owner: no flow ends in the owner reading a list; the planner marks what is truly theirs decided for them.
        for name in [name for name in sure if sorted_[name]["goes"] in ("planning", "research", "the owner") and name not in done]:
            if name not in asked:
                stage = "research" if sorted_[name]["goes"] == "research" else (sorted_[name].get("stage") or "answers").strip().lower()
                asked[name] = planner.ask(read, self.machine, self.kept(), name, stage, found[name].get("meets") or found[name].get("did", ""),
                                          [found[name].get("place", "")] if found[name].get("place") else [], "the end", self.out, self.command, stamped=False)
                if asked[name].get("says") == "later":      # placed for a later slice: filed with the pull request, labelled with that slice
                    planner.place(read, name, found[name].get("meets") or found[name].get("did", ""), asked[name], "a finding of the end")
                self.keep()
                self.say(f"- {name} went to {sorted_[name]['goes']}: the planner " + (
                    f"did not return ({asked[name]['unanswered']})" if "unanswered" in asked[name] else
                    f"placed it for {asked[name]['slice']}: not built in this slice" if asked[name].get("says") == "later" else
                    f"{asked[name]['says']} ({asked[name]['where']})"))
            # What the plan says is a defect of this slice; an answer into it names the criterion that needs it: either is fixed where grave (0.1.30)
            if asked[name].get("says") in ("the plan says", "answered", "decided for the owner") and found[name].get("grave"):
                chosen.append(name)
        notes = [name for name in sure if name not in chosen and name not in done]       # everything not fixed (met in the 0.1.27 smoke run: none)
        left_rows = {row: name for name in notes for row in ((asked.get(name) or {}).get("rows") or [])}   # an answer no fixer builds: said in the notes
        if notes != self.record.get("notes") or left_rows != self.record.get("answer rows left", {}):
            self.record["notes"], self.record["answer rows left"] = notes, left_rows
            self.keep()
        start.write(read["made"] / NOTES, "# Notes: what the end found and did not fix\n\n" + "".join(
            f"- {name} ({sorted_[name]['goes']}{', grave' if found[name].get('grave') else ''}), at {found[name].get('place') or found[name].get('item', '')}: "
            f"{(found[name].get('meets') or found[name].get('did', '')).strip()}\n" for name in notes)
            + "".join(f"- {row}, the plan's answer to {name}, is built by no step of this slice\n" for row, name in left_rows.items())
            + "".join(f"- {each['row']}: placed for {each['slice']}, not built in this slice ({each['why']}): {each['question']}\n"      # the planner's (0.1.30)
                      for each in planner.placed(read)))
        if notes:
            self.say(f"- {len(notes)} findings are not fixed in this slice: notes, kept in {start.made_in(read)}/{NOTES} "
                     f"({', '.join(notes[:8])}{' ...' if len(notes) > 8 else ''})")
        units = groups_of(chosen, found, builder.parts_of(read))       # a part of the design at a time, one session and one commit each
        steps = self.one_at_a_time(units, found, tried, "the fix of")
        self.after_planning(found, tried)
        if not steps:
            return
        self.fix_read(steps[-1], first=steps[0])
        self.scripts(halt=False)
        # One round (the owner's word for 0.1.29): what the fix's reader finds is fixed in no further round; it stands, a grave one counted in
        # `grave-standing.md`, every one filed as an issue with the pull request.
        self.say("- the fixes are read once, and what that read finds is not fixed in a further round: it stands, and is filed as an issue")

    def one_at_a_time(self, units, found, tried, which):
        """Each unit of findings (one defect's) fixed by a fixer of its own, in its own step: [the steps committed]. Picked up where the record left it."""
        fixes, steps = {each["for"]: each for each in self.record["fixes"]}, []
        asked = self.record.get("asked") or {}
        for names in units:
            label = f"{which} {names[0]}"
            rows_too = [row for name in names for row in ((asked.get(name) or {}).get("rows") or [])]
            step = fixes[label]["step"] if label in fixes else self.fixer(names, found, tried, label, rows_too)
            if self.committed(step) is not None:
                steps.append(step)
        return steps

    def after_planning(self, found, tried):
        """One fixer more for the findings left on a gap a fixer met, once the plan has been drawn again since they were left and the register made again:
        the owner held the slice and went back to that stage for a grave one, and what the plan now says is built. A finding left again on the plan as it
        stands is not taken up (met on 2026-12-14: the end run again after planning settled a gap stopped at it, and no fixer took the finding up)."""
        kept = self.kept()
        fixes = [held for _number, held in sorted((kept.get("steps") or {}).items(), key=lambda each: int(each[0])) if held.get("way") == "fix" and held.get("commit")]
        done = requesting.fixed_findings(kept)
        standing = {row for row, _each in builder.standing_gaps(kept)}
        settled = {row["name"] for row in kept["rows"] if row.get("fix") and [each for each in row["stamps"] if each.get("what") == "left"]
                   and [each for each in row["stamps"] if each.get("what") == "left"][-1].get("plan") != kept["plan"]}
        waited = {name for held in fixes for name in held.get("waits", []) if not any(each.get("what") == "left" for each in (register.row(kept, name) or {}).get("stamps", []))}
        left = [name for name in dict.fromkeys([*sorted(waited), *sorted(settled)]) if name not in done | standing and name in found]
        if left:
            before = sum(each["for"].startswith("the fix after planning") for each in self.record["fixes"])
            self.committed(self.fixer(left, found, tried, f"the fix after planning, {before + 1}"))
            return True
        return False

    def walk_late(self):
        """Where the walks kept leave items of the register unlisted (the plan drawn again during the end added them, and fix steps built them), one walk
        more handed only those, its file kept beside the first as `read/walk-N.jsonl` so that no finding already named is named again; checked as a walk
        is. What it finds stands as a fix's reader's finding does (`request.py`, `late_found`). None where no item is unlisted (met on 2026-12-14: five
        states planning added during the end were walked by no one, and the readers' check could never pass)."""
        read = self.read
        folder = read["made"] / fixing.READ
        first = folder / "walk.jsonl"
        if not first.is_file():
            return
        names = [name for name, _what in reading.items(read, self.kept())]
        walks = [first, *requesting.late_walks(read)]
        listed = {step["item"] for path in walks for _at, step in reading.read_walk(path, names, whole=False)}
        left = [name for name in names if name not in listed]
        if not left:
            return
        name = f"walk-{len(walks) + 1}"
        self.say(f"A late walk ({name}) of the {len(left)} items no walk lists: {', '.join(left[:10])}" + (" ..." if len(left) > 10 else ""))
        held, said = self.one(name, "walk", {"items": left, "walk left": left}, folder / f"{name}.jsonl")
        if not held:
            raise Stop(f"the late walk's file did not pass twice ({said[:400]}): the items no walk lists ({', '.join(left[:10])}) are walked by hand, kept as "
                       f"`read.py walk` takes a walk, in {start.made_in(read)}/{fixing.READ}/{name}.jsonl, and the end run again")
        self.say(f"- {name}: {said}")

    def mended_since(self):
        """Whether a fix step was committed after the leads were tried: by git, from the head they were tried at where the record keeps it, else any fix
        step committed (the end's fixes come after its leads)."""
        kept = self.kept()
        fixes = [held["commit"] for held in (kept.get("steps") or {}).values() if builder.way_of(held) == "fix" and held.get("commit")]
        at = self.record.get("leads at")
        if not at:
            return bool(fixes)
        return any(self.machine.git("merge-base", "--is-ancestor", commit, at)[0] != 0 for commit in fixes)

    def again(self):
        """Nothing stale is carried: where a fix step was committed after the leads were tried, every finding still standing but those that went to a line
        is tried once more on the product as it stands, by one session of the kind `lead`, its file checked by `fix.py leads` and kept beside the first
        as `read/leads-again.jsonl`. One not reproduced is gone since the fixes (`request.py`, `findings_of`). Not started again for the head it was
        tried at; tried again where the head has moved on (met on 2026-12-14: a finding read before a fix round was carried to the owner, and a later
        fix had mended it)."""
        read = self.read
        if not self.mended_since():
            return
        head = self.machine.git("rev-parse", "HEAD")[1].strip()
        path = read["made"] / fixing.READ / requesting.AGAIN
        if path.is_file() and (self.record.get("again") or {}).get("commit") == head:
            return
        path.unlink(missing_ok=True)
        held = requesting.findings_of(read, self.kept())
        standing = [each for each in requesting.carried(held) if not builder.RED_ROUND.fullmatch(each["finding"].rsplit(":", 1)[0])]   # a red check runs nowhere here
        if not standing:
            self.say("- the leads tried again: nothing stands but lines, so no session")
            return
        known = {**held["found"], **requesting.fix_read(read), **requesting.late_found(read), **held["head"]}
        leads = {each["finding"]: known[each["finding"]] for each in standing}
        files = [*held["files"], *(path_ for path_ in [*sorted(read["made"].glob("fix-read-*.jsonl")), *sorted(read["made"].glob("red-*.jsonl")), *requesting.late_walks(read),
                                                      read["made"] / fixing.READ / f"{HEAD_READ}.jsonl"]
                                   if any(name.startswith(path_.stem + ":") for name in leads))]
        name = "lead-again"
        tries = [each for each in self.tries(name) if each.get("head") == head]
        ok, said = False, "not run"
        while not ok and len(tries) < TRIES:
            ok, said = self.tried(name, "lead", {"files": files, "keep": set(leads), "leads": leads, "all": leads}, path, head)
            tries.append(said)
        if not ok:
            raise Stop(f"the leads tried again did not pass twice ({said[:400]}): each finding still standing is tried by hand on the product as it stands and kept "
                       f"as `fix.py leads` takes them, in {start.made_in(read)}/{fixing.READ}/{requesting.AGAIN}, and the end run again")
        self.record["again"] = {"commit": head, "findings": list(leads), "at": start.now()}
        self.keep()
        gone = requesting.findings_of(read, self.kept())["gone"]
        self.say(f"- the leads tried again on the product as it stands: {said}; gone since the fixes: {', '.join(each['finding'] for each in gone) or 'none'}")

    def readers_head(self):
        """The head the readers read: as the record keeps it since the readers were first started, else where the leads were tried (nothing is committed
        between), else the base of the end's first fix step; None where none of these is kept (no fix was made, so the head is the readers')."""
        at = self.record.get("readers at") or self.record.get("leads at")
        if at:
            return at
        steps = self.kept().get("steps") or {}
        return next((steps[each["step"]]["base"] for each in self.record.get("fixes") or [] if (steps.get(each["step"]) or {}).get("base")), None)

    def head_read(self):
        """The delivered head read cold once: where a commit after the head the readers read changed a file of the product's code or its tests, one more
        cold reader (`cold-head`, its file `read/cold-head.jsonl`), in a room as the other cold readers'; then what it found matched once more with every
        finding still standing (`head_matching`). Not made where nothing changed, said in a line; decided again only where the head has moved since, and
        never read twice. Met in both builds of the second plugin: fix steps after the readers changed much of the code, read only by the fix's narrow
        reader, and an audit of the delivered head found eleven defects in one and five in the other."""
        read = self.read
        head = self.machine.git("rev-parse", "HEAD")[1].strip()
        held = self.record.get("head read") or {}
        if held.get("made"):
            self.head_matching()
            return
        if held.get("head") == head:
            return
        base = self.readers_head() or head
        moved = sorted(path for path in start.changed(self.machine, base, head) if builder.among_tests(path) or not builder.no_code(read, path))
        if not moved:
            why = ("the delivered head is the one the cold readers read" if base == head else
                   f"no commit after the head the cold readers read ({base[:7]}) changed a file of the product's code or its tests")
            self.record["head read"] = {"head": head, "readers at": base, "made": False, "why": why, "at": start.now()}
            self.keep()
            self.say(f"- the cold read of the delivered head: no session: {why}")
            return
        self.record["head read"] = {"head": head, "readers at": base, "made": True, "changed": len(moved), "first changed": moved[:5], "at": start.now()}
        self.keep()
        self.say(f"The cold read of the delivered head ({head[:7]}): {len(moved)} files of the product's code or its tests changed since the cold readers read "
                 f"{base[:7]} (the first: {moved[0]})")
        items = [name for name, _what in reading.items(read, self.kept())]
        ok, said = self.one(HEAD_READ, "cold", {"items": items}, read["made"] / fixing.READ / f"{HEAD_READ}.jsonl")
        self.record["head read"]["held"] = ok
        self.keep()
        self.say(f"- {HEAD_READ}: " + (said if ok else f"its file did not pass twice ({said[:300]}): the delivered head was read by no one, and it is said so"))
        if ok:
            self.head_matching()

    def head_matching(self):
        """What the cold read of the delivered head found, matched once more with every finding still standing that is more than a line (the matching's
        kind, handed only those; its groups kept as `read/groups-head.json`, which `request.py`'s defects read first): one defect is one issue, not a
        second beside one already standing. None where it found nothing that stands, or where one finding stands in all."""
        read = self.read
        held_read = self.record.get("head read") or {}
        path = read["made"] / fixing.READ / f"{HEAD_READ}.jsonl"
        groups = read["made"] / fixing.READ / requesting.GROUPS_HEAD
        if not path.is_file() or groups.is_file() or held_read.get("matched"):
            return
        held = requesting.findings_of(read, self.kept())
        names = [each["finding"] for each in requesting.carried(held)]
        mark = lambda words: (held_read.update(matched=words), self.keep(), self.say(f"- the head's findings matched with those standing: {words}"))   # noqa: E731
        if not any(name.startswith(HEAD_READ + ":") for name in names):
            mark("it found nothing that stands, so no session")
            return
        if len(names) == 1:
            mark("one finding stands in all, so no session: it is a defect of its own")
            return
        files = [each for each in [*held["files"], *sorted(read["made"].glob("fix-read-*.jsonl")), *sorted(read["made"].glob("red-*.jsonl")),
                                   *requesting.late_walks(read), path] if any(name.startswith(each.stem + ":") for name in names)]
        ok, said = self.one("matching-head", "matching", {"files": files, "keep": set(names)}, groups)
        mark(said if ok else f"its file did not pass twice ({said[:300]}): each finding of the head's read is a defect of its own, unless the first matching grouped it")

    def grave(self):
        """Each grave defect standing without the owner's word, held against the plan's kept pages before it reaches them: one session of the kind `grave`
        (Sonnet), in a room as the sorting's, handed each such defect with its findings and every file of the plan that holds what research found of an
        outside system; its file checked by `fix.py grave`, run once more where it does not pass, then said as failed. Each verdict kept in the record
        (`grave`) is advice shown beside the defect, which goes to the owner whatever it says (the owner, 2026-12-16: the check's first trial said
        `stopped` for a truly grave defect in one run of three; a verdict is never a reason to keep a defect from them). A defect held once is not held again; a session that failed twice at a head is not started again
        there. Met in a real build: the owner was put a "grave" defect (a second press of Refund after a lost reply sends a second refund) that the
        plan's own kept page of the provider shows cannot do harm (it refuses a refund of a payment no longer settled)."""
        read = self.read
        held = requesting.findings_of(read, self.kept())
        theirs = requesting.owners_defects(read, held)
        head = self.machine.git("rev-parse", "HEAD")[1].strip()
        kept = self.record.setdefault("grave", {"verdicts": [], "failed": []})
        failed = {name for each in kept["failed"] if each.get("head") == head for name in each.get("findings", [])}
        waiting = [defect for defect in theirs if defect["verdict"] is None and not {each["finding"] for each in defect["findings"]} <= failed]
        if not waiting:
            self.say("- the grave defects held against the plan's pages: " + ("none stands without the owner's word, so no session" if not theirs else
                                                                              "each standing was held already, so no session"))
            return
        found = {**held["found"], **requesting.fix_read(read), **requesting.late_found(read), **requesting.head_found(read)}
        pages = fixing.research_pages(read)
        path = read["made"] / fixing.READ / "grave.jsonl"
        self.say(f"The grave defects held against the plan's pages ({len(waiting)}: {', '.join(each['key'] for each in waiting)}), against "
                 + (", ".join(pages) if pages else "no page: the plan keeps none"))
        tries = [each for each in self.tries("grave") if each.get("head") == head]
        ok, said = False, "not run"
        while not ok and len(tries) < TRIES:
            ok, said = self.tried("grave", "grave", {"defects": waiting, "found": found, "tried": held["tried"], "pages": pages}, path, head)
            tries.append(said)
        if not ok:
            kept["failed"].append({"head": head, "findings": [each["finding"] for defect in waiting for each in defect["findings"]], "said": said[:400], "at": start.now()})
            self.keep()
            self.say(f"- the grave defects' file did not pass twice ({said[:300]}): each goes to the owner, said as not checked against the plan's pages")
            return
        of = {defect["key"]: defect for defect in waiting}
        for _at, each in reading.lines_of(path, fixing.GRAVE):
            kept["verdicts"].append({**each, "findings": [one["finding"] for one in of[each["defect"]]["findings"]], "head": head, "at": start.now()})
            self.say(f"- {each['defect']}: " + {"stopped": f"the outside system stops the harm, by the plan's page {each['page']}",
                                                 "reaches": "the harm can happen as claimed",
                                                 "not said": "the plan's pages do not say what the outside system does here"}[each["harm"]]
                     + ": it goes to the owner, this beside it")
        self.keep()

    def owners(self):
        """A grave defect still standing, without the owner's word kept on any of its findings: Stop with the list, a defect at a time. Nothing else is
        theirs: what can wait is an issue opened with the pull request, and what belongs in the slice was fixed in it (the owner, 2026-12-14: 24 findings
        were put to them, and they were 9 defects, one of them grave)."""
        held = requesting.findings_of(self.read, self.kept())
        theirs = requesting.owners_defects(self.read, held)
        if not theirs:
            return
        lines = [f"{len(theirs)} grave defects still stand, each the owner's to decide before the pull request, one at a time:"]
        for number, defect in enumerate(theirs, 1):
            lines.append(f"{number}. {defect['defect']}")
            lines += [f"   - {each['finding']}{' (grave)' if each['grave'] else ''}, at {each['place']}: {requesting.short(each['meets'], 300)}" for each in defect["findings"]]
            page = requesting.page_said(defect)
            if page:
                lines.append(f"   {page}")
            lines.append(f"   Your choice: hold the slice and go back to {requesting.back_to(defect)}; or ship with it as an issue to be taken next.")
        lines.append(f"Their word is kept with `python3 -I {_HERE.as_posix()}/request.py owner {self.folder} FINDING \"WORDS\"`, FINDING any one of the defect's; once each "
                     "is kept, the end run again goes on to the checks before the pull request.")
        raise Stop("\n".join(lines))

    def left(self):
        """At the end, a finding whose fixer met a gap is not sent back to planning: what cannot be resolved in this slice without the plan is a follow-up
        issue, opened with the pull request, and a grave one is the owner's (`owners`). Its gap is kept as `left`, said in a line with the fixer's words
        and the stage that would have to decide it, and a fix step left open holding only such findings is taken out; the numbers of the steps taken out are returned (met on
        2026-12-14: each gap a fixer met sent the slice back to planning, four rounds at the end, for findings that could wait for a later pull request).
        A builder's gap during the steps is no finding's, and still goes to planning."""
        kept = self.kept()
        found = []
        for row in kept["rows"]:
            if not row.get("fix"):
                continue
            for each in row["stamps"]:
                if each.get("what") == "gap" and each.get("plan") == kept["plan"]:
                    each["what"] = "left"
                    found.append((row["name"], each))
        names = {row["name"] for row in kept["rows"] if row.get("fix") and any(each.get("what") == "left" for each in row["stamps"])}
        removed = set()
        for number, held in list((kept.get("steps") or {}).items()):
            if held.get("way") == "fix" and not held.get("commit") and held.get("rows") and set(held["rows"]) <= names:
                del kept["steps"][number]
                removed.add(number)
        if not found and not removed:
            return removed
        register.save(self.read["register"], kept)
        self.record.setdefault("left", []).extend({"finding": name, "stage": each.get("stage"), "missing": each.get("missing"), "at": start.now()} for name, each in found)
        self.record.setdefault("left steps", []).extend(sorted(removed))
        self.keep()
        for name, each in found:
            self.say(f"- {name}: its fixer met a gap the {each.get('stage')} stage of the plan would have to decide (\"{each.get('missing')}\"): it is not sent back to "
                     "planning, and is left as a follow-up issue, opened with the pull request")
        for number in sorted(removed):
            self.say(f"- fix step {number} held nothing but findings left on a gap, and is taken out")
        return removed

    def conduct(self):
        self.left()
        kept = self.kept()
        steps = kept.get("steps") or {}
        open_ = [number for number, held in steps.items() if not held.get("commit")]
        gaps = builder.standing_gaps(kept)
        if gaps and not self.fixing:
            self.say(f"- {', '.join(row for row, _each in gaps)} {'waits' if len(gaps) == 1 else 'wait'} on a gap: read as built, as nothing is fixed or sent (--no-fix)")
        elif gaps:
            row, each = gaps[0]
            raise Stop(f"{row} waits on a gap that went to the {each['stage']} stage ({each['missing']}): it is settled there, the register made again and built, "
                       "and the end run again")
        if not steps or open_:
            raise Stop(f"step {open_[0]} is open and not committed: its gate comes first" if open_ else "no step is committed: the slice is built first (`conduct.py run`)")
        own_port(kept)
        principled = builder.way_of_build(conducting(self.read)) == "principles"
        if principled and self.record.get("reviewed"):
            return self.after_review()
        self.scripts(halt=not self.record.get("sessions"))       # once a reader is paid for, a grave finding a builder can mend goes to a mend
        self.readers()
        if builder.way_of_build(conducting(self.read)) == "principles":
            # Made at once after the readers, before anything that may stop the end (met in the four arms' pass 3, where the owner's stop came first,
            # and in the 0.1.27 smoke run, where the money's stop came during the fixes: it never ran). Its questions are of the head the readers read.
            self.slice_mutation()
        if not self.fixing:
            self.keep()
            self.say(f"The readers have read, and no fixer is started (--no-fix): their files are in {start.made_in(self.read)}/{fixing.READ}/. Nothing is "
                     "matched, fixed or checked before a pull request; `end` run again without --no-fix goes on from here.")
            return 0
        self.matching()
        found, tried, sure = self.leads()
        self.the_fix(found, tried, sure)
        self.walk_late()
        self.again()
        self.head_read()
        self.grave()
        if builder.way_of_build(conducting(self.read)) != "principles":
            self.owners()          # the principles way asks no owner to read and decide (the owner's rule): its grave findings are counted in a file
        else:
            # The review is done at this commit (the owner's word for 0.1.29, met in their build on 0.1.27: each small commit after the fixes started
            # the whole end again, about 50 minutes a pass, four passes): a later commit is held by the checks before the pull request alone.
            self.record["reviewed"] = {"commit": self.machine.git("rev-parse", "HEAD")[1].strip(), "at": start.now()}
        return self.ready()

    def after_review(self):
        """The principles way's end after its review is done (`reviewed`): the readers, the one round of fixes, the mutation and the fresh read are of the
        commit they were made at, and are not made again; the head as it stands has the scans (`end.py scans`, kept in the end's record as `after review`)
        and the checks before the pull request."""
        head = self.machine.git("rev-parse", "HEAD")[1].strip()
        at = self.record["reviewed"]["commit"]
        self.say(f"The review was done at {at[:7]}" + (f"; the branch is at {head[:7]}, and only the checks before the pull request are run on it: no reader, no "
                                                       "mutation, no lead tried again, no fresh read" if head != at else ""))
        if head != at:
            held = requesting.end_record(self.read) or {}
            later = held.get("after review") or {}
            if later.get("commit") != head:
                kept = self.kept()
                with builder.settings_given(self.machine, kept):
                    each = scans_run(self.read, self.machine, kept, self.options)
                ending.say(each, self.out)
                held["after review"] = {"commit": head, "at": start.now(), "checks": [each]}
                start.write(self.read["made"] / ending.RECORD, json.dumps(held, indent=2, ensure_ascii=False) + "\n")
        return self.ready()

    def ready(self):
        """`request.py ready`, its result said. Where a check of the end's own says no for what a builder can mend (`request.py`'s `mendable`), a mend
        follows (`mend`): no dead end, and nothing done by hand (met in a real build, 2026-12-21: a row with no frame stopped the end, no script named a
        next thing, and the session edited a test and the build's register by hand). Two mends at most; then the owner's, with the check's words. Before
        each run of the checks, the late walk of any item no walk lists (`walk_late`)."""
        while True:
            self.walk_late()        # an item a mend or a late commit added, which no walk lists: walked late here, never by hand (two real builds, 2026-12-22)
            self.say("The checks before the pull request (`request.py ready`):")
            code = requesting.main(["ready", str(self.read["folder"])], self.out, self.machine)
            self.record["ready"] = {"at": start.now(), "holds": code == 0}
            self.record.pop("stopped", None)
            self.keep()
            if code == 0:
                self.say(f"The end is conducted, and every check holds: `python3 -I {_HERE.as_posix()}/request.py write {self.folder}` writes what is to be opened.")
                return 0
            failed = [each for each in requesting.ready_failed(self.read) if each.get("mend")]
            if not failed or not self.fixing:
                self.say("The end is conducted, and the checks above say no: each is put right as it says, and `request.py ready` run again.")
                return 1
            mends = self.record.setdefault("mends", [])
            tries = len(mends) - self.record.get("mends from", 0)
            if tries >= MENDS:
                raise Unmended(f"the checks before the pull request still say no after {tries} mends: " + "; ".join(
                    f"{each['check']}: {each['says'][:400]}" for each in failed) + ". Whether to try two more mends is the owner's word "
                    "(`steer.py next --again`); nothing is mended by hand")
            self.mend(failed, len(mends) + 1, tries + 1)

    def mend(self, failed, number, attempt):
        """One mend of the checks before the pull request that said no for what a builder can mend: their words a finding each (`mend-N:K`, kept as
        `mend-N.jsonl` in the build's folder), handed to one fixer as any finding is, its step a fix of those findings, committed through its gate as a mend
        (held by the check that said no, never by a test of its own: `builder.is_mend`); then the end's scripts again on the head. The checks are run
        again by `ready`."""
        read, ready = self.read, f"python3 -I {_HERE.as_posix()}/request.py ready {self.folder}"
        lines = [{"place": f"the check before the pull request: {each['check']}", "meets": each["says"], "command": ready, "ran": True, "grave": False}
                 for each in failed]
        name = MEND.format(number=number)
        start.write(read["made"] / name, "".join(json.dumps(each, ensure_ascii=False) + "\n" for each in lines))
        found = {f"{name[:-len('.jsonl')]}:{at}": each for at, each in enumerate(lines, 1)}
        self.record["mends"].append({"mend": number, "try": attempt, "checks": [each["check"] for each in failed], "findings": list(found), "at": start.now()})
        self.keep()
        self.say(f"- a mend of the checks that said no ({', '.join(each['check'] for each in failed)}), try {attempt} of {MENDS}: one fixer, its words the checks'")
        step = self.fixer(list(found), found, {}, f"mend {number}")
        held = self.committed(step)
        self.record["mends"][-1].update(step=step, committed=bool(held and held.get("commit")))
        self.keep()
        self.scripts(halt=False)

    def nothing_left(self):
        """The end's last act: nothing it started is left running, a room's product, a reader's own, a fixer's (`sessions.left_from`, by the mark each of
        its sessions carries); each ended, and said."""
        left = [pid for room in getattr(self, "rooms", []) for pid in sessions.left_from(sessions.END_MARK, room)]     # its own rooms only: another
        if left:                                                                                                        # build's end may run beside it
            self.say(f"- {len(left)} processes the end's sessions started were still running at its close, and are ended now ({', '.join(map(str, left[:8]))})")


def troubled(held):
    """Whether the end's record holds what stops the end: a grave finding, or a check refused."""
    return any(each.get("refused") or any(one.get("grave") for one in each.get("findings", [])) for each in held.get("checks", []))


def scans_run(read, machine, kept, options):
    """The seam of the scans on a head after the review (`end.py scans`): its result. The unit tests put a stand-in here."""
    advisories = options[options.index("--advisories") + 1] if "--advisories" in options[:-1] else None
    try:
        return ending.scans(read, machine, kept, advisories)
    except (ending.Refused, start.Refused) as error:
        return ending.result("scans", [], "nothing", [f"refused: {error}"], refused=str(error))


def scripts_run(folder, options, out, machine):
    """The seam of the end's scripts: `end.py all SLICE [--kept KEPT] [--advisories FILE]`, run here. The unit tests put a stand-in here."""
    return ending.main(["all", str(folder), *options], out, machine)


def dollars_of(words):
    """A stop in dollars, as `--stop-at` gives it, or None."""
    if words is None:
        return None
    try:
        return float(words)
    except ValueError:
        raise Refused(f"'{words}' is no sum of dollars: --stop-at DOLLARS, as 10 or 12.5") from None


def spent_so_far(read):
    """The dollars every session of the build has cost so far, from each record kept in `sessions/` (one cut off at its ceiling counts nothing: its
    tool says no cost)."""
    folder = read["made"] / SESSIONS
    return round(sum(sessions.spent(path.read_text(encoding="utf-8", errors="replace"))[0] or 0.0 for path in folder.glob("*/*/record.jsonl")), 2) if folder.is_dir() else 0.0


def conduct_end(read, machine, command, out, light=False, options=(), readers=None, fixing_=True, stop_at=None, again=False):
    if not command.strip():
        raise Refused("no session is named: end SLICE --command COMMAND, COMMAND the shell's line that starts one, its text on its standard input")
    every = readers_of(read, light)
    if readers is None and builder.way_of_build(conducting(read)) == "principles":
        readers = lean_readers(read)          # lean by default: the others only where `--readers` names them
        every = list(dict.fromkeys([*every, *readers]))
    wrong = [name for name in readers or () if name not in every]
    if readers is not None and (wrong or not readers):
        raise Refused(f"{', '.join(wrong) or 'nothing'} is no reader of this slice: --readers names some of {', '.join(every)}, a comma between")
    the_end = TheEnd(read, machine, command, out, light, options)
    the_end.chosen, the_end.fixing, the_end.stop_at = readers, fixing_, stop_at
    if again:           # the owner's word for two more mends of the checks before the pull request
        the_end.record["mends from"] = len(the_end.record.get("mends", []))
        the_end.keep()
    try:
        try:
            return the_end.conduct()
        finally:
            the_end.nothing_left()
    except (Stop, Refused, start.Refused, reading.Refused, register.Unreadable, OSError) as error:
        error = error if not isinstance(error, OSError) else f"a file of the end could not be laid or read ({error}): it is put right, and the end run again"
        the_end.record["stopped"] = {"at": start.now(), "why": str(error), **({"unmended": True} if isinstance(error, Unmended) else {})}
        the_end.keep()
        print(f"The end stops: {error}", file=out)
        return 1


def conduct_fix(read, machine, kept, findings, command, out):
    """A further fix round asked for alone, once the end's readers have read: one fixer for the findings named, handed the fixer's text as the end
    fills it, its gate checked and its lines audited as the end's own fixes are (met on 2026-12-14: `fix` alone handed its session no text, so the
    round the end tells the owner to ask for could start nothing that knew what to fix). A finding whose fixer met a gap is left as an issue, as at the end:
    the round says what it fixed and what it left, and its exit is 0."""
    the_end = TheEnd(read, machine, command, out)
    try:
        held = requesting.findings_of(read, kept)
        found = {**held["found"], **requesting.fix_read(read), **requesting.late_found(read), **held["head"]}
        wrong = [name for name in findings if name not in found]
        if wrong:
            raise Refused(f"{', '.join(wrong)} is no finding the readers kept: a finding is named by its reader's file, a colon and its line (`cold-1:3`)")
        step = the_end.fixer(findings, found, held["tried"], "a further fix")
        committed = the_end.committed(step)
    except (Stop, reading.Refused) as error:
        print(f"The fix stops: {error}", file=out)
        return 1
    left = [name for name in findings if name in requesting.left_findings(the_end.kept()) and name not in requesting.fixed_findings(the_end.kept())]
    fixed = [name for name in findings if name not in left]
    print((f"The fix is committed and audited: step {step}, fixing {', '.join(fixed)}." if committed is not None else "No fix step was committed: every finding met a gap.")
          + (f" Left as follow-up issues, a gap of the plan each, opened with the pull request: {', '.join(left)}." if left else ""), file=out)
    return 0


RED_FILE = re.compile(r"red-([1-9]\d*)\.txt")      # a red round's failing lines, as `request.py watch` keeps them on the owner's machine
RED_MOST = 4000                                    # characters of the failing lines a red round's finding keeps: the end of each check's, where a failure is said


def red_finding(text):
    """The one finding of a red round, from the failing lines `watch` kept (`## NAME (failed)` and its lines, a check each): its place the checks' names,
    what it met the end of each check's lines, cut to `RED_MOST` characters in all."""
    parts = re.split(r"^## (.+?) \((?:failed|cancelled)\)\s*$", text, flags=re.M)
    checks = [(parts[at].strip(), parts[at + 1].strip()) for at in range(1, len(parts) - 1, 2)]
    if not checks:
        raise Refused("the file holds no failed check (`## NAME (failed)` and its lines, as `request.py watch` keeps a red round): it is the `red-R.txt` "
                      "that `watch` wrote, copied as it is")
    each_most = RED_MOST // len(checks)
    meets = "\n\n".join(f"{name}: " + (said[-each_most:] if said else "it printed nothing the code host kept") for name, said in checks)
    names = ", ".join(name for name, _said in checks)
    return {"place": f"the pull request's check: {names}", "meets": meets, "command": f"the pull request's check ({names}), on the code host", "ran": True, "grave": False}


def conduct_red(read, machine, kept, path, command, out):
    """A red round of the pull request's check, fixed in the VM: the failing lines `watch` kept on the owner's machine (`red-R.txt`, copied into the VM)
    made one finding, `red-R:1`, kept as `red-R.jsonl` in the build's folder beside a fix's reader's files; one fixer for it, through the end's own
    (`TheEnd.fixer`: its text filled, its gate checked, its lines audited); then what it did that weakens a test or a check, read by the gate's own
    functions (`request.py`, `weakened`), said, and a no where it did. A fixer that meets a gap leaves the finding as an issue, as at the end (met on
    2026-12-14: the pull request's check was red on a step of its workflow, and no command started the fixer `watch` names)."""
    source = pathlib.Path(path)
    named = RED_FILE.fullmatch(source.name)
    if not named:
        raise Refused(f"{source.name} is no red round's file: it is `red-R.txt` as `request.py watch` wrote it on the owner's machine, copied into the VM as it is")
    try:
        text = source.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"{source} cannot be read ({type(error).__name__}): it is copied into the VM again") from None
    name = f"red-{named.group(1)}"
    finding = f"{name}:1"
    kept_at = read["made"] / f"{name}.jsonl"
    if not kept_at.is_file():
        start.write(kept_at, json.dumps(red_finding(text), ensure_ascii=False) + "\n")
    the_end = TheEnd(read, machine, command, out)
    try:
        found = {finding: requesting.fix_read(read)[finding]}
        if finding in requesting.fixed_findings(the_end.kept()):
            step = next(number for number, held in (the_end.kept().get("steps") or {}).items() if finding in held.get("rows", []) and held.get("commit"))
            print(f"{finding} is fixed already, by step {step}: no fixer is started.", file=out)
        else:
            step = the_end.fixer([finding], found, {}, f"fix of the red check, round {named.group(1)}")
            if the_end.committed(step) is None:
                print(f"No fix step was committed: its fixer met a gap. {finding} is left as a follow-up issue, opened with the pull request.", file=out)
                return 0
    except (Stop, reading.Refused) as error:
        print(f"The fix of the red check stops: {error}", file=out)
        return 1
    held = the_end.kept()["steps"][step]
    weak = requesting.weakened(read, machine, the_end.kept(), held["base"], step)
    lines = [f"- {what}: {each}" for what, found_ in weak.items() for each in found_]
    if lines:
        print(f"What the fix of the red check did, from its base ({held['base'][:7]}), weakens a test or a check:\n" + "\n".join(lines)
              + "\nNothing is sent: each is put back by a fix step of its own, or the owner is told, before `write` is run again.", file=out)
        return 1
    print(f"The fix of the red check is committed and audited: step {step}, holding {finding}. Nothing it did weakens a test or a check (none deleted, none "
          f"asserting less, nothing loosened). Next, in the VM: `request.py ready SLICE` and `request.py write SLICE`; on the owner's machine: `request.py out "
          "SLICE NEW` into a new folder, `request.py open SLICE NEW`, and `request.py watch SLICE NEW`.", file=out)
    return 0


COMMANDS = {"next": 2, "step0": 4, "cut": 3, "run": 2, "fix": 5, "end": 4, "red": 4, "bring": 2}
END_OPTIONS = {"--command": 1, "--kept": 1, "--advisories": 1, "--light": 0, "--readers": 1, "--no-fix": 0, "--stop-at": 1, "--again": 0}


def end_options(rest):
    """{an option of `end`: its word, or True}, or None where the words are not as `end` takes them."""
    given = {}
    while rest:
        if rest[0] not in END_OPTIONS or rest[0] in given or len(rest) <= END_OPTIONS[rest[0]]:
            return None
        given[rest[0]] = rest[1] if END_OPTIONS[rest[0]] else True
        rest = rest[1 + END_OPTIONS[rest[0]]:]
    return given if "--command" in given else None


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in COMMANDS or len(arguments) < COMMANDS[arguments[0]]:
        print(__doc__, file=out)
        return 2
    command, folder, rest = arguments[0], arguments[1], arguments[2:]
    way = None
    if command == "run" and "--way" in rest[:-1]:           # `--way principles`: the steps built the principles way (`principles.py`), kept for the slice
        at = rest.index("--way")
        way, rest = rest[at + 1], rest[:at] + rest[at + 2:]
        if way not in WAYS:
            print(__doc__, file=out)
            return 2
    findings = rest[:rest.index("--command")] if command == "fix" and "--command" in rest else []
    if command == "fix":
        rest = rest[len(findings):]
    options = ([], ["--audit"]) + ((["--again"], ["--audit", "--again"]) if command == "run" else ())
    if (command in ("run", "fix") and (rest[:1] != ["--command"] or len(rest) < 2 or rest[2:] not in options)) or (command == "fix" and not findings):
        print(__doc__, file=out)
        return 2
    if command == "red" and not (len(rest) == 3 and rest[1] == "--command" or len(rest) == 2 and rest[0] == "--command"):
        print(__doc__, file=out)
        return 2
    if (command in ("next", "bring") and rest) or (command == "step0" and (rest[:1] != ["--command"] or len(rest) != 2)) or (
            command == "cut" and not (len(rest) == 1 and rest[0] != "--command" or len(rest) == 2 and rest[0] == "--command")):
        print(__doc__, file=out)
        return 2
    given = end_options(rest) if command == "end" else {}
    if given is None:
        print(__doc__, file=out)
        return 2
    if start.questions.absent(folder):
        print(start.questions.absent(folder), file=out)
        return 1
    read = start.load(folder)
    machine = machine or start.Machine(read["project"])
    try:
        if command == "next":
            return said_next(read, machine, out)
        if machine.where() != "inside":
            raise Refused(start.INSIDE_ONLY)
        try:
            kept = register.load(read["register"])
        except register.Unreadable as error:
            raise Refused(str(error)) from None
        if kept is None:
            raise Refused(f"the build of {read['folder'].name} has not started: there is no register yet. The start's `start` command makes it")
        kept = start.healed(read, machine, kept, out)        # stale only by the planner's answers: made again, keeping what the build wrote
        if start.state(read, kept).startswith("stale"):
            raise Refused("the plan changed after the register was made: the register is made again first, with the start's `register` command")
        machine.environ = {**machine.environ, builder.REGISTER_AT: str(read["register"])}
        if command == "step0":
            return conduct_zero(read, machine, kept, rest[1], out)
        if command == "cut":
            return conduct_cut(read, machine, kept, rest[1], out) if rest[0] == "--command" else cut(read, kept, rest[0], out)
        if command == "fix":
            if (read["made"] / fixing.READ).is_dir() and rest[2:] == ["--audit"]:
                return conduct_fix(read, machine, kept, findings, rest[1], out)
            return fix(read, machine, kept, findings, rest[1], out, audited=rest[2:] == ["--audit"])
        if command == "red":
            if len(rest) == 2:
                rounds = sorted((int(found.group(1)), path) for path in read["made"].glob("red-*.txt") for found in [RED_FILE.fullmatch(path.name)] if found)
                if not rounds:
                    raise Refused(f"no red round's file is in {start.made_in(read)}: `request.py watch SLICE` keeps one there where the VM reaches the code host; "
                                  "else FILE is named, copied in from the owner's machine")
                return conduct_red(read, machine, kept, str(rounds[-1][1]), rest[1], out)
            return conduct_red(read, machine, kept, rest[0], rest[2], out)
        if command == "bring":
            return bring(read, machine, kept, out)
        if command == "end":
            options = [word for name in ("--kept", "--advisories") if name in given for word in (name, given[name])]
            return conduct_end(read, machine, given["--command"], out, light=given.get("--light", False), options=options,
                               readers=[each.strip() for each in given["--readers"].split(",") if each.strip()] if "--readers" in given else None,
                               fixing_=not given.get("--no-fix"), stop_at=dollars_of(given.get("--stop-at")), again=bool(given.get("--again")))
        record = conducting(read)
        if way or not record.get("way"):          # the way kept for the slice: given, or the default where a build begins (`builder.way_of_build`)
            record["way"] = way or builder.way_of_build(record)
            keep(read, record)
        return run(read, machine, kept, rest[1], out, audited="--audit" in rest[2:], again="--again" in rest[2:])
    except (Refused, start.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
