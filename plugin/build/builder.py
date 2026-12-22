#!/usr/bin/env python3
"""The builder's script: what a builder calls while it builds one step of a slice, test first, and the gate at the step's commit.

It makes "red, then green" and "nothing of the slice is faked" facts a script recorded, and not lines of a session's report. Every
command is run in the build's worktree, and nowhere else; each refusal says what to do next, in one line.

    python3 -I builder.py step SLICE N ROW...           open step N, which holds these rows of the register (a row's name, as the register has it),
                                                        built a criterion at a time; no order of reds is refused: a test may be seen red at any
                                                        time in the open step, for any row it holds
    python3 -I builder.py step SLICE N --batch ROW...   the same step, recorded as built the batch way (every test first, then the code in one pass);
                                                        nothing is refused for its order
    python3 -I builder.py step SLICE N --fix FINDING... a fix (stage 22): step N holds confirmed findings in place of rows, each named as the matching
                                                        names one (`READER:LINE`) and kept as a row of the register marked `fix` (no plan's row, and
                                                        kept when the register is made again). Each finding's reproduction is a test marked
                                                        `kd-fixes: FINDING`, seen `red` on the build before the fix, then the fix, then `green`, or,
                                                        for what only the stack's check shows, the check itself (`red SLICE --check FINDING`); a
                                                        criterion's own test that should have caught it may be corrected in the step and seen `red`
                                                        too. The step's gate is every step's gate, with nothing left out; it names the
                                                        earlier fixes' reproductions its tests ran again, and where the tests fail, each test that
                                                        passed when the step began is run alone and named (an earlier fix's reproduction as its
                                                        finding come back), and kept in the step's record (`broke`) as what the fix broke on the way
    python3 -I builder.py step SLICE N --journeys       the journeys step (where the stack picks the journeys, appended by `conduct.py cut`): it holds
                                                        every journey `.kd/journeys.json` draws, each a row of the register marked `journey`
                                                        (`J1`, no criterion of the plan); each journey one file of the journey tool under
                                                        `journeys-at`, marked `kd-journey: J1`, every row its states show one named step
                                                        (`test.step('ROW: ...')`, or the binding's `tracing.group`), shown able to fail by words (it passes as written and fails with OLD turned to NEW) and
                                                        green as any test, run alone by `journey-one`
    python3 -I builder.py whole SLICE FILE WHY          a file of the product the open step adds or changes whose lines only the product whole reaches (the file
                                                        that starts and wires it): recorded with WHY, eight words or more, and left out of the floor of the
                                                        lines unit tests run, counted, in the step's record and in the pull request's text
    python3 -I builder.py prove SLICE TEST OLD NEW      prove `test-one` (how one test file is run alone) and, where the register has them, `asserted`
                                                        and `errored` (what the runner prints when a test fails on what it asserts, and when it fails
                                                        otherwise). TEST is step 0's trivial test, OLD the words in it to change and NEW what they
                                                        become, so that it fails
    python3 -I builder.py red SLICE TEST                run the one test file; record that it failed, and how: on what it asserts (told by the proven
                                                        signs) or by an error (the error's own last line, and a class's or a module's set-up where
                                                        it was raised in one), which is listed at the slice's end as not seen failing
                                                        on what it asserts. One that passes is recorded `held already`, with its green, and run once on
                                                        the project as the step found it: failing there, it was written after its code; passing there
                                                        too, it is listed at the slice's end as never seen failing. Refuses, before it runs, one whose
                                                        code was taken out since the script last saw it not red. A test seen red in the step whose
                                                        content is as it was then (a helper, a mark's words or the format changed since) is not run
                                                        again: the red recorded stands, and nothing is recorded
    python3 -I builder.py red SLICE TEST OLD NEW ...    the same, shown by words and not by the signs: the test fails as written, and passes once
                                                        the words OLD in it are turned to NEW (a pair for each thing it asserts that fails); where it
                                                        still fails so turned, the red is by an error
    python3 -I builder.py red SLICE TEST --unreached    the older word for a red by an error, still taken: the run's failure is recorded as by an error
    python3 -I builder.py green SLICE TEST              run it again; record that it passes and what changed. Refuses one no longer the one seen red
    python3 -I builder.py red SLICE --check FINDING     in a fix step, a finding the stack's check shows and no test runs (a lint line, a type error): the
                                                        stack's `check` run from the project and recorded as the finding's red, which holds it in place of a
                                                        `kd-fixes` test. Refused where the check passes (there is nothing red to fix), and where a test fails
                                                        inside it (a failing test is fixed the ordinary way: a `kd-fixes` test, or the criterion's test corrected).
                                                        One allowance, for a red round of the pull request's check alone (a finding `red-R:1`, its file
                                                        `red-R.jsonl` in the build's folder, kept by `conduct.py red`): where the check passes here, the
                                                        code host's failing lines kept there are recorded as its red, since what failed (a step of the
                                                        workflow, a setting of the host) runs nowhere but there. Its green is the check here, after a change;
                                                        the pull request's check, watched again, is what shows it mended. In that step alone the gate lets
                                                        the workflow's lines change (never a workflow added or taken out whole, nor a line taken out that
                                                        runs the stack's check or test command). The same for a mend of the end's own checks (`mend-N:K`,
                                                        its file `mend-N.jsonl`, kept by `conduct.py end`): where the stack's check passes, the end's
                                                        check's words are its red, and the end runs that check again after the commit
    python3 -I builder.py green SLICE --check FINDING   the check run again after the mend: it passes, and what changed since its red is recorded
    python3 -I builder.py gap SLICE ROW STAGE WORDS     record that the plan does not say what this row needs, and the planning stage whose it is
                                                        (in a fix step, ROW is the finding's name, and `design` the stage of a mend that would move a part).
                                                        Met after the row's red, the row's tests are taken out: it holds up no other row's red,
                                                        and the step is committed without it. A setting's name is no gap: it is the build's own (`made-up-settings`)
    python3 -I builder.py audit SLICE N                 the audit of committed step N, for the script that conducts, after the step's gate, and never a
                                                        builder's: each line the step added changed in a copy of its commit, one small change at a time,
                                                        and run against the unit tests alone (`DECISIONS.md`, 140, the owner's): a test file that drives the
                                                        running product (it uses the register's helper, a library that drives a browser, the entries'
                                                        `start`, `address` or `load`, the file the register's `start` runs, what that file serves or makes
                                                        the product with, or a helper of the tests that does: `integration_tests`) is an integration test,
                                                        run by each step's gate and, once the slice is done, on a clean copy by `request.py ready`, and by
                                                        no change here; every other is a unit test.
                                                        First, once, a map of which unit test file runs which line, where the register has `test-one-covered`:
                                                        each unit test file run alone on the commit with line coverage, its lcov read. A change to a line the
                                                        map names runs only the test files that ran it, the fastest first, until one fails. A line no unit
                                                        test runs (by the map: one it names run by none, or a file no unit test's report names) is not tried
                                                        and is no finding: it is counted apart, in the record (`no unit test runs it`) and said beside the
                                                        findings, its lines by file. A line no report names (an import, a function's declaration line, a
                                                        statement's later lines) runs the tests of the statement named before it, then every other test
                                                        that ran its file; an import, or a line taken out, every test that ran its file. With no map, each
                                                        change is tried as before: the unit tests of the line's row run alone first, and all the unit tests
                                                        only where none of them fails on it. A fix step's lines the same: its own unit tests run alone first
                                                        (each finding's `kd-fixes` test, then each criterion's test it corrected), then all. All the tests
                                                        are each unit test file alone by `test-one`, the fastest first, until one fails: side by side and
                                                        each kept apart where runs can be kept apart (`apart.py`), else one after another; where the slice
                                                        has no integration test, kept apart, the same, and else the stack's test command whole. Each run on
                                                        a change is given four times what all the tests take with nothing changed, and ten seconds, at least 30.
                                                        What no test noticed is a finding, kept in the step's record in the build's folder. It changes
                                                        nothing in the project and refuses nothing of the step. Several changes at a time, each worker
                                                        in a copy of its own, where each run can be kept apart in a network namespace of its own
                                                        (`apart.py`); as many as `KD_AUDIT_WORKERS` says, else the processors less two, at most eight.
                                                        Each run of a test file holds one of those slots, whichever worker begins it, so no more test files
                                                        run at once than that, under the machine's processors. Else, or with KD_AUDIT_WORKERS=1, one at a
                                                        time. What it finds is the same either way
    python3 -I builder.py reopen SLICE N                the open step N opened again after the plan changed: refused unless it is open, the last opened, and
                                                        the register was made again since it was opened or its rows are not the cut's for it; refused too
                                                        where the tree holds changes of the product's code or tests that no commit does (each named: they
                                                        are kept first), a gap stands, or the cut is not made for the plan as it stands. Its record is set
                                                        aside (kept in the register under `steps set aside`, with when and why), every stamp recorded in it
                                                        marked set aside so that no gate counts it, and the step opened again with the cut's rows from the
                                                        branch's head, as `step` opens one. The script that conducts does it itself before the step's session
    python3 -I builder.py resolve SLICE CHANGE deleted  for whoever handles a finding: the line was not needed, and is deleted,
    python3 -I builder.py resolve SLICE CHANGE test TEST    or TEST, written since, fails on that change
    python3 -I builder.py check SLICE                   the stack's own check, run from the project with the register's made-up settings, and recorded
                                                        (when, whether it passed, a mark of the code, the limits its words name by the rules the stack's
                                                        rows give); each limit it refuses on told with its purpose and what a mend is. While the step's
                                                        tests are not all green, the limits of shape are said to be mended once they are
    python3 -I builder.py run SLICE -- COMMAND ...      any command (the stack's tests, run by hand), from the project, with the register's made-up
                                                        settings in its environment, as every run this script makes has them; its exit is the command's
    python3 -I builder.py unmet SLICE ROW LIMIT FILE WHY    the one exit from a limit of shape (a size limit, cognitive complexity, duplication) that
                                                        the stack's row names a rule for: recorded as knowingly not met in FILE, for ROW, with WHY in
                                                        eight words or more, only after `check` refused on it twice in the step with the code changed
                                                        between, and at most two a step. The gate then lets through one new mark of the tool's own in
                                                        FILE naming only that limit's rules; each is drawn in the register, said by `next` and the gate,
                                                        and listed by the end's `brought`
    python3 -I builder.py fakes SLICE                   every fake, stub and replaced module in the tests, and which the gate refuses
    python3 -I builder.py next SLICE                    what the open step still lacks that can be seen without a run. Nothing is recorded
    python3 -I builder.py still SLICE                   the owner's folder and the other worktrees kept as they are now, where the owner moved them during
                                                        a step: each step's commit is refused where they moved since the step opened (`start.moved_since`)
    python3 -I builder.py gate SLICE MESSAGE            every refusal of the gate; where none refuses, the step's commit, made by this script, with
                                                        MESSAGE, a sentence of three words or more, refused before anything is checked where shorter.
                                                        Before any step is opened it is step 0's gate: the plan unchanged, no secret, the fake list,
                                                        the tests, the product started, and step 0's commit, made and checked alone in a new folder

SLICE is the slice's folder, for example planning/slice-001. TEST is a file's path, taken from the project's folder.

Where the stack picks an integration client (`For: integration`, the owner's method of 2026-12-17), the gate holds the method too, each only on the
files the step adds, so that a build planned before keeps going: the row's own test goes through the product, and it or a helper it uses names
the client (`gate_outer`); after its tests, the unit test files, each run alone by `test-one-covered`, run at least 80% (or the stack's `unit N%`) of
the lines of product code the step adds or changes, whichever unit test reaches them, a file only the product whole reaches recorded with why by
`whole SLICE FILE WHY` and counted apart (`unit_lines`, decision 141); in the journeys step, every drawn journey has its file and every row a state shows is a named step of one (`gate_journeys`); in any
other step but a fix, a test that names a browser's driver or sits under `journeys-at` is refused (`gate_journeys_placed`). The journey tool's
settings (`playwright.config.*`) are no code the audit changes, and a loosened timeout there is a loosened check; no copy of the audit fetches a
browser (`PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1` at its install).

A test changed after code was written under its red (a long line or a name found at the tidy) is seen red again with the same command, `red SLICE TEST`,
and no code is taken out by hand: this script lays the project out as it stood at the test's first red, in a folder of its own, with the tests as they
are now, and the test must fail there on what it asserts; it must pass on the project as it stands; and it keeps the lines its first green was given.

No code is taken out to make a red, and this script holds it where it saw the code. Where a test was held already at its `red`, or its `green` was
refused because it was never seen red, the project as it stood then is kept in the open step's record (`seen not red`, by the test), until the test's red is
recorded. A `red` of that test is then refused, before it is run, where the code files of the step (not the tests, not the plan's, settings, data or
prose, and not the lines the audit leaves alone: blank, all comment, or a bare `pass`, `else`, `end` or bracket) hold more than three lines fewer
than they did there: in each file, the lines there then and gone now, less the lines written since. So a name changed, a line reworded or split while
the test's setup is put right, and an empty class or function filled, are no lines taken out; a body cut out, the file copied aside meanwhile, is.
A later refused call does not move what is kept while code is missing from it. The way out is the code put back and the red recorded `held already`.
The batch way is left alone. Met in the
pilot's second part: a session wrote a function's body before its test's red, had its `green` refused as never seen red, cut the body out, recorded
the red, and put the body back.

What a builder writes that this script reads, in any language, since it is read as text:

    a test is a file          one test (with as many rows as it needs) a file: no script finds where one test ends in every language
    kd-holds: ROW             one line of the test file, in a comment: the criterion it holds, by its name in the register
    kd-branch: ROW: WORDS     or: the branch of that criterion it holds, and what the branch is; also a test that imports the code beneath a
                              row's own test, and what it checks (`DECISIONS.md`, 99). What the branch is may be shortened after its red: it is no part
                              of the test's content; the kind and the row are
    kd-fixes: FINDING         or, in a fix step: the confirmed finding whose reproduction the test is, by its name (`READER:LINE`)
    kd-fake: WHAT             in the file among the tests that fakes something: what it stands in for, in the build's own words. A test file
                              that only loads that file needs no line of its own, and a name it binds to what it loads stands for the same thing.
                              Refused where it names one of the project's own parts (a part of the design by every word of its title, a module by
                              its path, or by its own name written as code), however the stand-in is handed to the code. Not seen: a mark that
                              does not name the part it stands in for
    a mark's words go on      on the comment lines after its own, where they are too long for the stack's line length: wrapped, never cut. Read as
                              one where a row is named only with them, after a branch's row, and where a fake's words end in a comma or a joining
                              word or the next line begins with one
    test-one, asserted,       entries of the register, written with `start.py set` and proven by `prove`:
    errored                   test-one    the stack's own test command with {file} ({folder}, {name}, {stem}) where one test file goes
                              asserted    a regular expression found in what that command prints when a test fails on an assertion,
                                          and not when it passes or cannot be run
                              errored     one found when a test fails otherwise (it cannot be run, or stops on a mistake), and not when it
                                          passes or fails on an assertion. A red is told by the two together: the first printed, the second not.
                              Both left out where the runner prints the same for a failed assertion and a mistake: each red is then shown by words
    test-one-covered          an entry step 0 writes and the audit alone reads: the stack's own command for one test file with line coverage
                              written as an lcov file, with {file} and {out} (the folder the lcov is written in); for vitest, `pnpm exec vitest run
                              {file} --coverage --coverage.reporter=lcov --coverage.reportsDirectory={out} --coverage.thresholds.lines=0
                              --coverage.thresholds.perFile=false`. Proven by the start's `step0` on the trivial test (it passes, and its lcov names a file
                              of the product with a line run), which refuses step 0 without it; `none: WHY` where the stack has no coverage tool.
                              Where it is not set (a build whose step 0 was committed before it was asked), is `none`, or a run of it fails or
                              writes no lcov, the audit says so in a line and tries every change as before
    made-up-settings          an entry a builder writes once the product needs a setting to start: NAME=VALUE for each, a space between, every
                              value made up. A setting's name is the build's own to choose and record here, and no gap. The gate starts the product
                              with them when it makes step 0's proof of `start` again

What it keeps, in `building/SLICE-NAME/` of the build's worktree and in no commit: the register's stamps and steps (`register.json`), and for each
audited step `audit-N.json`, the audit's own record of every change it made and its findings (a file apart: it is one step's, large, and written
whole as the audit goes). At each commit it makes the list of what exists again (`exists.md`), for the next step's builder.

What it puts in every commit, drawn by script (see `start.py`): `.kd/entries.json`, the register's entries as they stand, where a test that reaches
the product from outside reads `start` and `address`; and `.kd/shown-words.json`, what each state of a screen says, with a place for each example,
where a test reads a page's sentences. Neither is anyone's work left uncommitted, and the gate's checks of secrets, comments and examples leave the
second alone. It also hands every run it makes, the clean copy's among them, `KD_REGISTER`, the register's path, as before: a name of this script's
own choice, which no page of the plan gives.

How the audit ties a line to a row. A criterion at a time: a line sits under the row of the first test that went from red to green as the line was
added (a green carried over a red made again keeps the place of the first), and that row's tests are run alone on each of its changes first; a
line that is not one row's alone (two rows' tests red while it was written, or a test of another row written after its code meanwhile) sits under
no row (`rows_of`). The batch way: every red came before the code, so no line is tied by its green; each change is run against the step's own
tests one at a time, in the order of its rows, and sits under the first row whose test fails on it alone, on what it asserts (a change that only
stops the product starting ties nothing). Either way, where no test run alone fails on it, all the tests are run on it. Lost the batch way: which
criterion a line was written for; a line that many tests notice goes to the first row. A change tried by the map sits under the row of the test
file that noticed it, where that file carries a mark, and else as above.

Why the map does not weaken the audit. A change to a line can alter what a test sees only if that test runs the line, and the map is taken on the
step's commit unchanged, where everything a test runs up to that line is the same: so a test the map says does not run a line cannot notice a change
to it. A line the reports do not name (the tool counts statements, and an import, a function's declaration line or a statement's later lines are
none) is run by the tests of the statement named before it, then by every test that ran any line of its file: a test that runs nothing of a file
cannot notice a change in it but by one that breaks the module's loading, which every test that runs anything of it meets; so an import changed or
a line taken out runs every test of its file. A change is noticed only by a real run that failed on it; a test file the script cannot name as one
leaves a change unnoticed that all the tests might have noticed, and so a finding that fresh eyes judge, never a defect hidden. The same holds of all
the tests run as each test file alone: a test that fails only beside the others is missed, never invented, since every file passes alone on the
commit before any change is made.

What running unit tests alone gives up (`DECISIONS.md`, 140, the owner's): a line only an integration test runs, or one the coverage does not see
run (a child process, a page served to a browser), is not tried at all, and so no finding: it is counted apart, by file, for the readers. Where no
test of any kind runs it, that is not told from one only an integration test runs, since the integration tests are run with no coverage. With no
map, each change is still tried by the unit tests, and a line only an integration test reaches is then a finding.

Why the audit is no builder's (`DECISIONS.md`, 97): in the pilot it was most of a step's minutes, it pushed builders to delete code worth keeping,
and its file was within a session's reach. The gate no longer refuses a change no test noticed: such a change is a finding, judged with fresh eyes.

What no script can say in every language is said in the refusal or the answer that meets it, never passed over: see `LIMITS`.

What the gate refuses besides, at every step's commit and not at step 0's, read as text in any language (`DECISIONS.md`, 108); a line each:

    a check loosened        a line of a code file that carries a mark of `SILENCES` (`# noqa`, `# type: ignore`, `eslint-disable`, `@ts-ignore`,
                            `#[allow(`, `// nolint`, `@SuppressWarnings`, a test skipped, and the rest of the list), where the step did not take the same
                            line, or as many lines with that mark, out elsewhere: a mark there at the step's base and only moved is none. A line added
                            to an ignore file (`IGNORE_FILES`), but under the folder the register's `data` names. A line of a tool's settings added
                            or taken out: a file of `TOOL_FILES`, a file the stack's check command names (`check.sh`), a manifest's tool section
                            (`[tool.…]`, `[lints]` of a TOML manifest; `scripts`, `eslintConfig`, `jest` and the rest of `JSON_TOOLS` of a JSON one).
                            What step 0 committed is the base, and `.kd/`, which the scripts draw, is no tool's: neither is refused. Each
                            refusal says to mend the code so the check passes, and where the check is wrong for this code, a `gap` of the stack's. Still
                            slips: a mark the list does not know; a limit raised in a file of settings the list does not know, in a manifest that is
                            neither TOML nor JSON (a `pom.xml`'s plugin, a `build.gradle`'s block), or written where the text reading misses it (an
                            inline table, a JSON on one line); a check's command changed in a file the check command does not name. The pilot's
                            runner reads the same, by this script's `loosened`
    comments over the code  comment lines over `COMMENTS_AT_MOST` (5) in a hundred of the lines of code the step added: the code files as the
                            audit takes them, less those among the tests; a comment line is one that is all comment, and every line of a block
                            comment; a docstring, a licence header (the comments that open a file, up to the first blank line, where one names a
                            licence or a copyright), a first line's shebang and an encoding line are not counted, neither as comment nor as code;
                            blank lines are not counted. Only the step's own lines: a comment that predated it, taken out, changes nothing (met in
                            the paid runs: docstrings deleted to come under the limit). The refusal says the share, the limit, the files with the
                            most comment lines, and what a comment is for. The kinds of file whose comments are known are the endings of
                            `COMMENTS` (Python, JavaScript and TypeScript, the C family, Go, Rust, Java, Kotlin, Scala, Swift, C#, Dart, PHP, Ruby,
                            shell, SQL, Haskell, Elm, Lua, Elixir, Erlang, the Lisps, OCaml, F#, Visual Basic, Fortran, Nix, markup and styling, and
                            more); a file of another kind is left out of the count, and said. Still slips: a comment at a line's end, and a
                            comment of a kind the table does not know
    a test asserting less   a test file that carried a mark when the step began, changed by the step, that asserts fewer things now than then: a
                            test corrected keeps what it asserted (met at stage 22, where a fix may correct a criterion's test). Counted by
                            Python's syntax tree (`assert`, and a call whose name begins `assert` or `expect`), else by the usual words of an
                            assertion (`ASSERTS`): a pattern, and said to be one. Said with the tests' own refusals (`gate_tests`)

And at every step's commit, the inner loop of the build's method (`gate_inner`, `DECISIONS.md`, 140):

    a branch through the product   a `kd-branch` test file the step adds that drives the running product, as the audit reads it
                            (`integration_tests`): a branch's test imports the code it checks, and the product whole is the row's own
                            test's. A file an earlier step committed is never refused

And at every step's commit and at step 0's, the build's own import rule (`gate_imports`, the one `end.py imports` runs again once the slice stands):

    who may import whom     an import of the project's Python code that the design does not let its part make (a module is the part whose title
                            holds its name; a part may import itself, what it `Uses:`, and the parts that implement a boundary it uses)
    a cycle                 modules of the project that import each other, round, when the code runs: an import under `if TYPE_CHECKING:` is none.
                            Over the whole project, not the step's diff. Not read, and said: a module no part names, and code other than Python

And at every step's commit: a setting of the register's `made-up-settings` read with a default in the product's code (`environ.get(NAME, x)`,
`getenv(NAME, x)`, `... get(NAME) or x`, `process.env.NAME || x` or `?? x`), read as text. Still slips: a default given another way (a constant
beside the read, a settings object, a name built at run time).

And at the step that builds the last of the register's rows, and every step after it: a README and `assumed.md` at the project's top, which every pull
request holds (`gate_handover`); what they say is read by the cold readers and the walk, not here.

Not held by this script, and so by no script: that each reply of a fake names the research fact it was copied from, or what `assumed.md` says; that
nothing outside the step changed; which test notices which change
(so a branch's test that notices nothing new is not refused); that a branch's test asserts nothing a criterion's test asserts; and, in the
batch way, that no code was written out of sight before the last red (the record of a session's tool calls shows it). Nor that no code was taken
out to make a red where the script never saw it: code written before a test's first `red` or `green` and cut out before it, so that the first call
the script sees is the red on the code cut, leaves nothing in its record of calls to measure from (the record of a session's tool calls shows it);
nor a cut of three lines or fewer (`ALLOWED`).

No model, no cost.
"""
import ast
import collections
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import os
import pathlib
import posixpath
import queue
import re
import shlex
import sys
import tempfile
import threading
import time
import urllib.parse
import zlib

_HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("start", _HERE / "start.py")
start = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(start)
register, stack, last = start.register, start.stack, start.last

AUDIT, AUDITS, FORM = "audit.json", "audit-{number}.json", 2      # the audit's record of a step: `audit.json` was its name while a builder ran it, in the pilot's first part
ONE, ASSERTED, ERRORED = "test-one", "asserted", "errored"
COVERED, OUT = "test-one-covered", "{out}"      # how one test file is run alone with line coverage written as an lcov file in the folder {out}: the audit's map
RUN_BY_NONE, NOT_IN_MAP, NO_MAP = "run by none", "not in the map", "no map"      # how a change was tried, besides `covered by N`; the first two are no longer tried
SHOWN = 5                          # integration tests named in the audit's summary; the files whose lines no unit test runs, four times as many
NO_UNIT = "no unit test runs it"   # the audit's record of each change to a line no unit test runs, by the map: {id: {path, line, row}}, not tried and no finding
CUT = "cut.json"                   # the cut into steps, as the script that conducts keeps it in the build's folder (`conduct.py`)
SET_ASIDE = register.SET_ASIDE      # each open step set aside by `reopen`, kept in the register with when and why
REGISTER_AT = start.REGISTER_AT    # handed to every run this script makes: where the register is
BATCH, UNREACHED, FIX, CHECKED = "--batch", "--unreached", "--fix", "--check"
PRINCIPLES = "--principles"       # the principles way (`principles.py`): the step opened by the conductor, its builder held to outcomes alone
JOURNEYS = "--journeys"            # the journeys step (`conduct.py cut` appends it where the stack picks the journeys): each journey of `.kd/journeys.json` a row
NO_BROWSER = "PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD"     # set for an install in the audit's copies: no copy fetches a browser (they have no network either)
GAP_SHOWN = "gap shown its pages"   # the step's record of each row a `gap` of research or answers was first shown the plan's kept pages for
JOURNEY_RUN = "journey-run"        # in the build's folder: where `red` and `green` of a journey let the journey tool write its video and trace
BY_CHECK = "check"                 # the kind of a red and a green the stack's check shows, for a finding of a fix step that no test runs (a lint line, a type error)
BROKE = "broke"                    # a fix step's record of each gate refusal that named a test which passed when the step began: what the fix broke on the way
OWN = ("holds", "fixes", "journey")     # the marks of a test that is a row's own: a criterion's, a finding's reproduction in a fix step, a journey in the journeys step
FINDING = re.compile(r"[^\s:]+:[1-9]\d*")     # a finding's name, as the matching names it: its reader's file's name, a colon, its line
ASSERTS = re.compile(r"\bassert\w*\b|\bexpect\(|\.should\b")       # an assertion, by its usual words: a pattern, and said to be one
ALLOWED = 3                        # the most lines of code that may go, net, between a test seen not red and its red: lines merged, a guard or a print dropped while its
                                   # setup is put right. A name changed or a line reworded is gone and written again, and counts nothing; a body cut out is more
SEEN = "seen not red"              # the open step's record of where the script last saw each test not red: {test: {tree, at, why}}
BY_WORDS = ("red SLICE TEST OLD NEW, OLD the words in the test to turn round and NEW what they become, so that it passes on the code as it stands "
            "(as `assertEqual` and `assertNotEqual`), a pair for each thing it asserts that fails")
PLACES = ("{file}", "{folder}", "{name}", "{stem}")
MARK = re.compile(r"\bkd-(holds|branch|fake|fixes|journey):[ \t]*(.*)$")
CLOSES = re.compile(r"\s*(\*/|-->|\*\)|--\]\]|#>|%>|\}\}|-\}|\"{3}|'{3})\s*$")       # what ends a comment after a mark
NAMED = re.compile(r"(^|[_.-])(tests?|specs?)([_.-]|$)", re.I)             # a file whose own name says it is a test
CAMEL = re.compile(r"[a-z0-9](Tests?|Specs?|IT)\.[^.]+$|^Tests?[A-Z]")
PROSE = re.compile(r"\.(md|markdown|txt|rst|adoc)$|(^|/)(LICEN[CS]E|NOTICE|AUTHORS|CHANGELOG)[^/]*$", re.I)
LOCKS = re.compile(r"(^|/)([^/]*\.lock|[^/]*-lock\.[^/]+|go\.sum|[^/]*\.lockb)$")
SETTINGS = re.compile(r"\.(json|toml|ya?ml|cfg|ini|lock|csv|tsv|svg|sum|mod)$", re.I)      # settings or data, and no behaviour. Markup is not here: a line of a page is what a person meets
STAGES = ("problem", "scope map", "requirements", "slice", "approach", "research", "questions", "security", "answers", "open facts", "design", "screens", "stack")
BROKEN = ")]}\n"            # put first in a file, it stops the file being read as code in nearly every language
WAIT = 600                  # seconds a run of the tests is given where nothing measured says less
LIMITS = """What this script cannot say in every language, and says where it is met:
- where one test ends inside a file: a test is a file;
- that a file among the tests with no mark holds no test of its own: it is listed as a helper, and one the step added that the tests pass without is refused;
- that white space in a test says nothing: a test whose lines are only folded or set in another way is taken for the test seen red;
- that a line is a comment, for a kind of file not in its list: such a line is changed like any other;
- that a fake made with no word of faking (a second class written by hand) is one: the audit shows it, as a criterion held by nothing;
- that a made-up value is made up: a value written beside a secret's name is refused;
- which of a file's tests reached its assertion: a red by the signs is one where the sign of a failed assertion is printed and the sign of any other
  failure is not. That the second sign is printed for a mistake inside a test's own body is shown by no run of `prove`: it is proven on a file
  that cannot be read or is not there;
- that a bare word names a part of the project: a file's own name (`pages`, `load`) counts as a part only where a line reaches into it, loads it,
  quotes it whole or hands it over; a fake of it written another way is not refused here, and the audit shows it."""

# How a line that is all comment begins, by the file's ending, and the pairs that open and close a comment of many lines.
_HASH, _SLASH = (("#",), ()), (("//",), (("/*", "*/"),))
COMMENTS = {**dict.fromkeys("py pyi".split(), (("#",), (('"""', '"""'), ("'''", "'''")))),
            **dict.fromkeys("rb sh bash zsh yml yaml toml pl pm r ex exs tf nim cr jl mk ps1 cfg ini conf".split(), _HASH),
            **dict.fromkeys("js jsx mjs cjs ts tsx mts cts go rs java kt kts c h cc cpp cxx hpp cs swift scala dart groovy gradle zig m mm sol proto scss less".split(), _SLASH),
            "php": (("//", "#"), (("/*", "*/"),)), "css": ((), (("/*", "*/"),)),
            **dict.fromkeys("html htm xml svg vue svelte".split(), ((), (("<!--", "-->"),))),
            **dict.fromkeys("sql hs elm ada adb".split(), (("--",), (("/*", "*/"), ("{-", "-}")))), "lua": (("--",), (("--[[", "]]"),)),
            **dict.fromkeys("erl tex".split(), (("%",), ())), **dict.fromkeys("clj cljs lisp el scm rkt".split(), ((";",), ())),
            **dict.fromkeys("fs fsi fsx".split(), (("//",), (("(*", "*)"),))), **dict.fromkeys("ml mli".split(), ((), (("(*", "*)"),))),
            **dict.fromkeys("nix fish coffee graphql gql cmake awk tcl".split(), _HASH), **dict.fromkeys("v d".split(), _SLASH), "purs": (("--",), (("{-", "-}"),)),
            "vb": (("'",), ()), **dict.fromkeys("f90 f95".split(), (("!",), ()))}
STRING = re.compile(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|`(?:\\.|[^`\\\n])*`')
TURNED = {"===": "!==", "!==": "===", "==": "!=", "!=": "==", "<=": "<", ">=": ">", "&&": "||", "||": "&&", "+=": "-=", "-=": "+=", " and ": " or ", " or ": " and ",
          "true": "false", "false": "true", "True": "False", "False": "True", " < ": " <= ", " > ": " >= ", " + ": " - ", " - ": " + "}
TURN = re.compile(r"===|!==|==|!=|<=|>=|&&|\|\||\+=|-=| and | or |\b(?:true|false|True|False)\b| < | > | \+ | - ")
EQUALS = re.compile(r"===|!==|==|!=")
NUMBER = re.compile(r"(?<![\w.$#])\d+(?:\.\d+)?(?![\w.])")
NOTHING = re.compile(r"\W*(else|end|try|finally|do|begin|fi|done|esac|then|pass)?\W*\Z")
MARKUP = frozenset("html htm xml svg css scss less".split())      # a page or its styling: no test replaces one by its bare name
COMMENTS_AT_MOST = 5       # comment lines in a hundred lines of the code the step's commit holds (`DECISIONS.md`, 108)
ENCODING = re.compile(r"coding[:=]\s*[-\w.]+")
LICENCE = re.compile(r"licen[cs]e|copyright|SPDX-License-Identifier", re.I)
# A mark a tool reads as leave to pass over what it would refuse, by the words of the tools named here. A pattern, and said to be one: a mark it
# does not know slips. A test skipped is here, as the pilot's runner counted it; a test singled out or sleeping is not.
SILENCES = re.compile(r"#\s*(?i:noqa|ruff:\s*noqa|flake8:\s*noqa|type:\s*ignore|pyright:\s*ignore|mypy:\s*ignore|pyre-(ignore|fixme)|pragma:\s*no\s*(cover|branch)|"
                      r"fmt:\s*(off|skip)|pylint:\s*disable|nosec|noinspection|rubocop:\s*(disable|todo)|shellcheck\s+disable)\b|"
                      r"@(unittest\.)?skip|@pytest\.mark\.skip|\.skipTest\(|\b(it|test|describe)\.skip\b|\bx(it|describe)\(|\bt\.Skip(Now)?\(|@Disabled\b|@Ignore\b|"
                      r"eslint-disable|@ts-(ignore|nocheck|expect-error)|\b(istanbul|c8|v8)\s+ignore\b|biome-ignore|deno-lint-ignore|prettier-ignore|stylelint-disable|"
                      r"#!?\[allow\(|//\s*nolint\b|//\s*lint:ignore\b|@SuppressWarnings\b|@Suppress\(|@SuppressLint\b|\[SuppressMessage\(|#pragma\s+warning\s+disable|"
                      r"\bNOSONAR\b|swiftlint:disable|phpcs:(ignore|disable)|@phpstan-ignore|@psalm-suppress")
# A file that holds a tool's settings, by its name. The manifest is read for its tool sections instead (`tool_section`), and the stack's check
# command for the files it names.
JOURNEY_SETTINGS = re.compile(r"^playwright\.config\.[^/]+$")       # the journey tool's settings: no code the audit changes, and a loosened timeout there is a loosened check
TOOL_FILES = re.compile(r"(^|/)(playwright\.config\.[^/]+|setup\.cfg|tox\.ini|\.?ruff\.toml|\.flake8|\.?pylintrc|\.?mypy\.ini|pyrightconfig\.json|\.coveragerc|\.bandit|\.editorconfig|"
                        r"\.pre-commit-config\.ya?ml|[jt]sconfig[^/]*\.json|\.eslintrc[^/]*|eslint\.config\.[^/]+|\.prettierrc[^/]*|prettier\.config\.[^/]+|"
                        r"\.stylelintrc[^/]*|stylelint\.config\.[^/]+|jest\.config\.[^/]+|vitest\.config\.[^/]+|\.c8rc[^/]*|\.nycrc[^/]*|biome\.jsonc?|knip\.jsonc?|"
                        r"\.jscpd\.json|\.golangci\.(ya?ml|toml|json)|\.?clippy\.toml|\.?rustfmt\.toml|\.rubocop[^/]*\.ya?ml|phpstan\.neon(\.dist)?|phpcs\.xml(\.dist)?|"
                        r"psalm\.xml|\.swiftlint\.ya?ml|detekt[^/]*\.ya?ml|checkstyle[^/]*\.xml|\.scalafmt\.conf|\.scalafix\.conf|\.credo\.exs|\.shellcheckrc|"
                        r"\.semgrep[^/]*|\.markdownlint[^/]*)$|^\.github/")
IGNORE_FILES = re.compile(r"(^|/)\.(git|eslint|prettier|stylelint|semgrep|markdownlint|jscpd)ignore$")
PACKAGES = frozenset("dependencies dev-dependencies optional-dependencies group sources source index".split())       # a manifest's `[tool.…]` table of packages, no tool's settings
JSON_TOOLS = frozenset("scripts eslintConfig eslintIgnore prettier jest vitest stylelint c8 nyc ava mocha xo standard lint-staged knip typeCoverage lint fmt compilerOptions".split())
FAKING = re.compile(r"mock|stub|fake|monkeypatch|(?<![a-z])stand[-_ ]?ins?(?![a-z])|\bpatch(\.\w+)*\s*\(|\bspy(On)?\b|\bspies\b|test[-_ ]?double|\b(instance_|class_)?double\s*\(|"
                    r"sys\.modules\s*\[[^\]]*\]\s*=|\b(nock|sinon|proxyquire|rewire|freezegun|timecop|httpretty|wiremock|testdouble)\b|\btd\.replace", re.I)


class Refused(Exception):
    """A command refuses: the words say what is wrong and what to do next. What the start's script shares with this one (a tree, what changed, a commit
    checked alone, a secret looked for) refuses with its own `start.Refused`, and `main` says both the same way."""


class Passed(Refused):
    """A red refused because the test passes: a place where the script saw it not red."""


# What step 0's commit needs too is the start's (`start.py`), found there when it is called: one copy of each.
def text_of(read, path):
    return start.text_of(read, path)


def lines_in(text):
    return start.lines_in(text)


def tree(read, machine):
    return start.tree(read, machine)


def changed(machine, old, new):
    return start.changed(machine, old, new)


def added(machine, old, new, path):
    return start.added(machine, old, new, path)


def clean_check(read, machine, commit):
    return start.clean_check(read, machine, commit)


# --- what a file is, and what a test names -----------------------------------------------------------------------

def among_tests(path):
    return bool(start.TESTS.search(path))


def named_test(path):
    name = path.rsplit("/", 1)[-1]
    return bool(NAMED.search(name) or CAMEL.search(name))


def no_code(read, path):
    """Why a file is not code the audit changes, or '' where it is: the plan's and the build's own, a file under a dotted name (a tool's),
    the manifest and lockfile (the stack's, held by step 0's install), prose, and a kind of file that holds settings or data and no behaviour.
    Markup is code: a line of a page is what a person meets."""
    name = path.rsplit("/", 1)[-1]
    if path.startswith((start.relative(read, read["planning"]) + "/", start.BUILDING + "/")):
        return "the plan's"
    if any(part.startswith(".") for part in path.split("/")):
        return "a tool's"
    if name in stack.MANIFESTS or LOCKS.search(path):
        return "the stack's"
    if PROSE.search(path):
        return "prose"
    if JOURNEY_SETTINGS.search(name):
        return "the journey tool's settings"
    return "settings or data" if SETTINGS.search(name) else ""


def content(read, kept, path):
    """A test's content, as a mark: what it does, and not how it is written down. Python by its syntax tree (docstrings kept; comments, blank lines and
    format gone); another language by its text with its comments (as `COMMENTS` knows them) and all white space taken out. The kind of each mark it
    carries and the row it names are content; what a branch is, the words of a fake's mark and a comment are not: met in the builder's paid runs, a
    `kd-fake` mark added and the formatter run made every test of a step 'changed since its red'. A file that is not text is marked by its bytes."""
    held = (read["project"] / path).read_bytes()
    try:
        text = held.decode("utf-8")
    except UnicodeDecodeError:
        return hashlib.sha256(held).hexdigest()
    lines, found = text.splitlines(), marks(text, [row["name"] for row in kept["rows"]])
    for mark in found:
        line, closer = lines[mark["at"]], CLOSES.search(lines[mark["at"]])
        lines[mark["at"]] = line[:MARK.search(line).start()] + (closer.group(0) if closer else "")
        for each in mark["more"]:
            lines[each] = ""
    said = "".join(f"kd-{mark['kind']}: {mark['row'] if mark['row'] is not None else mark['said']}\n" for mark in found if mark["kind"] != "fake")
    return hashlib.sha256((said + body_of(path, lines)).encode("utf-8")).hexdigest()


def body_of(path, lines):
    """A file's code without its comments, blank lines or format: for Python its syntax tree, where it parses; else its text so taken."""
    if path.endswith((".py", ".pyi")):
        try:
            return ast.dump(ast.parse("\n".join(lines)), include_attributes=False)
        except (SyntaxError, ValueError):
            pass
    quiet, _known = comments(path, lines)
    return "".join("".join(without_comment(path, line).split()) for at, line in enumerate(lines) if at not in quiet)


def without_comment(path, line):
    """A line with a comment at its end taken off, where the comment's mark stands outside any quoted text and after white space."""
    spans = [found.span() for found in STRING.finditer(line)]
    cut = len(line)
    for mark in (COMMENTS.get(path.rsplit(".", 1)[-1].lower()) or ((), ()))[0]:
        for found in re.finditer(re.escape(mark), line):
            if not any(first <= found.start() < after for first, after in spans) and (found.start() == 0 or line[found.start() - 1].isspace()):
                cut = min(cut, found.start())
    return line[:cut]


def marks(text, names):
    """Every mark of a file's words: [{kind: holds | branch | fake, row, words, said, at, more}]. A row not in the register is None. `at` is the
    mark's line (from 0), `more` the comment lines after it that carry on its words (`continued`)."""
    found, lines = [], text.splitlines()
    for at, line in enumerate(lines):
        match = MARK.search(line)
        if not match:
            continue
        kind, said = match.group(1), CLOSES.sub("", match.group(2)).strip()
        more = continued(lines, at, match, kind, names)
        for each in more:
            said = joined(said, comment_words(lines[each]))
        said = said.rstrip(".")
        row, words = branch_of(said, names) if kind == "branch" else ((said if said in names else None), "")
        found.append({"kind": kind, "row": row, "words": words, "said": said, "at": at, "more": more})
    return found


def branch_of(said, names):
    """(the row, what the branch is) of a `kd-branch:` mark's words."""
    row = next((name for name in sorted(names, key=len, reverse=True) if said.startswith(name + ":")), None)
    return row, (said[len(row) + 1:].strip() if row else "")


OPENERS = ("//", "#", "--", ";", "%", "*")
UNFINISHED = re.compile(r"(?:[,;:&+/-]|\b(?:and|or|with|plus|of|the|a|an|at|in|on|to|for|by|from)\b)\s*$", re.I)
JOINING = re.compile(r"(?:[,;&+/]|(?:and|or|with|plus)\b)", re.I)


def opener(text):
    """The mark that opens a line comment, or a block comment's following line (`*`), at the start of the words given; '' where none does."""
    bare = text.lstrip()
    return "*" if bare.startswith("/*") else next((each for each in OPENERS if bare.startswith(each)), "")


def comment_words(line):
    """The words of a comment line, without its opener or a closer."""
    bare = line.lstrip()
    return CLOSES.sub("", bare[len(opener(bare)):]).strip().lstrip(opener(bare)[:1]).strip()


def joined(said, words):
    return said + words if said.endswith("-") else f"{said} {words}"


def continued(lines, at, match, kind, names):
    """The comment lines after a mark's own that carry on its words, so that a mark too long for the stack's line length is wrapped and not cut: each
    opens as the mark's line does, holds words and no mark of its own, and follows a mark not closed on its line. Taken where the words so far are
    unfinished (they end in a comma or a joining word, or the next begins with one), or where a row is named only with them."""
    mark = opener(lines[at][:match.start()])
    more, said = [], CLOSES.sub("", match.group(2)).strip()
    if not mark or CLOSES.search(match.group(2)):
        return more
    for after in range(at + 1, len(lines)):
        words = comment_words(lines[after])
        if opener(lines[after]) != mark or MARK.search(lines[after]) or not words or not wanted(kind, said, words, names):
            break
        said = joined(said, words)
        more.append(after)
        if CLOSES.search(lines[after]):
            break
    return more


def wanted(kind, said, words, names):
    """Whether a comment line's words carry on a mark's: a row named only with them; any comment line after a branch's row, since what the branch
    is is no part of the test; a fake's words left unfinished. Never a row named whole already."""
    if kind in OWN:
        return said not in names and joined(said, words) in names
    if kind == "branch":
        return bool(branch_of(said, names)[0] or branch_of(joined(said, words), names)[0])
    return bool(UNFINISHED.search(said) or JOINING.match(words))


def files(machine):
    """Every file of the project that is not ignored, committed yet or not."""
    code, said = machine.git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if code != 0:
        raise Refused(f"git could not list what the project holds ({last(said)}): it is put right in the build's worktree, and the command run again")
    return sorted(name for name in filter(None, said.split("\0")) if (machine.project / name).is_file())


def tests(read, machine, kept):
    """({a test file: its one mark, or why it has none that holds}, [the helpers]) of everything among the tests."""
    names, found, helpers = [row["name"] for row in kept["rows"]], {}, []
    for path in files(machine):
        if not among_tests(path) or no_code(read, path) == "the plan's":
            continue
        text = text_of(read, path)
        held = [mark for mark in marks(text or "", names) if mark["kind"] != "fake"]
        if not held and not named_test(path):
            helpers.append(path)
        elif len(held) != 1:
            found[path] = (f"it carries {len(held)} marks, and a test names one thing: one line `kd-holds: ROW` for a criterion, or `kd-branch: ROW: what the branch is`, in a comment"
                           + ("; a file of helpers is given a name that does not say test or spec" if not held else ""))
        elif held[0]["row"] is None or (held[0]["kind"] == "branch" and not held[0]["words"]):
            found[path] = f"its mark says '{held[0]['said']}', which is no row of the register" + (
                " followed by a colon and what the branch is" if held[0]["kind"] == "branch" else
                ": a finding is one once a fix step holds it (`step SLICE N --fix FINDING`)" if held[0]["kind"] == "fixes" else "")
        else:
            found[path] = held[0]
    return found, helpers


def the_mark(read, machine, kept, test):
    """The one mark of a test file, or the refusal that says what it lacks."""
    project = read["project"].resolve()
    path = (project / test).resolve()
    if project not in path.parents or not path.is_file():
        raise Refused(f"there is no file '{test}' in the project: a test is given as its file's path, taken from the project's folder")
    test = path.relative_to(project).as_posix()
    if not among_tests(test):
        raise Refused(f"{test} is not among the tests: the gate finds a test by its path (a folder or a name that says test or spec), so the file is put there")
    mark = tests(read, machine, kept)[0].get(test)
    if mark is None:
        raise Refused(f"{test} is ignored by the repository, or is the plan's: a test is a file the commit will hold")
    if isinstance(mark, str):
        raise Refused(f"{test}: {mark}. The register's rows: {', '.join(row['name'] for row in kept['rows'])}")
    return test, mark


# --- the step, and the stamps --------------------------------------------------------------------------------------

def open_step(kept):
    """(the number, the record) of the step being built."""
    for number, step in kept.get("steps", {}).items():
        if not step.get("commit"):
            return number, step
    raise Refused("no step is open: a step is opened first, with the `step` command, the rows it holds named")


def stamp(kept, row, what, **said):
    kept["stamped"] = kept.get("stamped", 0) + 1
    return register.stamp(kept, row, what, start.now(), n=kept["stamped"], **said)


def seen(kept, test, what):
    """The last stamp of one kind a test was given, with its row's name, or None. A stamp of a step set aside (`reopen`) is none: no gate counts it."""
    found = [{**each, "row": row["name"]} for row in kept["rows"] for each in row["stamps"]
             if each.get("what") == what and each.get("test") == test and not each.get("set aside")]
    return max(found, key=lambda each: each.get("n", 0)) if found else None


def standing_red(kept, number):
    """The criterion's tests of this step seen red and not yet green: [(the test, its row)]. A row that waits on a gap is none of them: its tests are
    taken out, and it holds up no other row's red."""
    waits = waiting(kept, number)
    reds = {each["test"]: row["name"] for row in kept["rows"] for each in row["stamps"]
            if each.get("what") == "red" and each.get("kind") in OWN and each.get("step") == number and row["name"] not in waits}
    return [(test, row) for test, row in reds.items() if (seen(kept, test, "green") or {}).get("n", 0) < seen(kept, test, "red")["n"]]


def standing_gaps(kept):
    """[(the row, its gap's stamp)] for each gap not settled: the plan is as it was when the gap was recorded, and was not drawn again since."""
    return [(row["name"], each) for row in kept["rows"] for each in row["stamps"] if each.get("what") == "gap" and each.get("plan") == kept["plan"]]


def waiting(kept, number):
    """The step's rows that wait on a gap."""
    return list(dict.fromkeys(row for row, each in standing_gaps(kept) if each.get("step") == number))


def standing(read, kept, test):
    """new | changed | red | green: where a test stands, as its file is now."""
    was, passed = seen(kept, test, "red"), seen(kept, test, "green")
    if was is None:
        return "new"
    if was["hash"] != content(read, kept, test):
        return "changed"
    return "green" if passed and passed["n"] > was["n"] else "red"


def key(path, line):
    """A number for a line of a file that stays when the line moves."""
    return zlib.crc32(f"{path}\x1f{line.strip()}".encode("utf-8"))


def code_lines(read, machine, old, new):
    """{a code file: [(its number, the line)] for each line it gained between two trees}, and {a file left alone: why}."""
    found, left = {}, {}
    for path, how in changed(machine, old, new).items():
        if how == "D" or among_tests(path):
            continue
        why, text = no_code(read, path), text_of(read, path)
        if why or text is None:
            left[path] = why or "no text"
            continue
        lines = lines_in(text)
        found[path] = [(number, lines[number - 1]) for number in added(machine, old, new, path) if number <= len(lines)]
    return found, left


# --- running one test ------------------------------------------------------------------------------------------------

def one_test(read, kept, test, proven=True):
    """The command that runs one test file alone, from the register's `test-one`; a journey (a file under the register's `journeys-at`) by
    `journey-one`, its video and trace written in the build's folder (`journey-run`), so that `red` and `green` work on journeys too."""
    at = (kept["entries"].get(start.JOURNEYS_AT) or {}).get("value", "").strip().strip("/")
    journey = (kept["entries"].get(start.JOURNEY_ONE) or {}).get("value", "")
    if at and journey and test.startswith(at + "/"):
        if proven and not kept["entries"][start.JOURNEY_ONE].get("proven"):
            raise Refused(f"`{start.JOURNEY_ONE}` is not proven as it stands: the start's `step0` proves it on the trivial journey, before any red leans on it")
        return placed(journey, test, read["made"] / JOURNEY_RUN)
    entry = kept["entries"].get(ONE, {})
    value, whole = entry.get("value", ""), start.command_of(read, "test")
    if not whole:
        raise Refused("the stack names no test command under `## Commands`: that goes back to the stack stage")
    if not value or not any(place in value for place in PLACES) or not start.same_runner(read, value, whole):
        raise Refused(f"the register's `{ONE}` does not say how one test file is run alone ('{value}'): it is the stack's own test command (`{whole}`) with {{file}} where the file goes "
                      f"(or {{folder}}, {{name}}, {{stem}}), written with: start.py set SLICE {ONE} \"...\"")
    if proven and not entry.get("proven"):
        raise Refused(f"`{ONE}` is not proven as it stands: the `prove` command proves it on step 0's trivial test, before any red leans on it")
    return placed(value, test)


def placed(value, test, out=None):
    """A command with a test file's places filled, and the folder `out` where it has {out}."""
    path = pathlib.PurePosixPath(test)
    for place, word in zip(PLACES, (test, path.parent.as_posix(), path.name, path.name.split(".")[0])):
        value = value.replace(place, start.quoted(word))
    return value if out is None else value.replace(OUT, start.quoted(pathlib.Path(out).as_posix()))


def asserted(kept, said):
    return bool(re.search(kept["entries"][ASSERTED]["value"], said, re.M))


class Altered:
    """A file changed for one run, or taken away where `text` is None, and put back as it was, whatever happens: kept in the build's folder
    meanwhile, as step 0's broken test is."""

    def __init__(self, read, path, text):
        self.read, self.path, self.text = read, read["project"] / path, text
        self.kept = start.relative(read, self.path) + "\n" + start.base64.b64encode(self.path.read_bytes()).decode("ascii")

    def __enter__(self):
        start.write(start.kept_test(self.read), self.kept)
        if self.text is None:
            self.path.unlink()
            return
        self.path.write_bytes(self.text.encode("utf-8"))
        start.moved_on(self.path)        # a change of the same length, made within a second of the last, is still read as a change

    def __exit__(self, *_error):
        start.put_back(self.read)


def prove(read, machine, kept, test, old, new, out):
    """`test-one`, proven on a test this script breaks three ways itself; and, where the register has them, `asserted` and `errored`, by what the same four runs print."""
    sign, other = (kept["entries"].get(name, {}).get("value", "") for name in (ASSERTED, ERRORED))
    both = "".join(f", nor `{name}`" for name, value in ((ASSERTED, sign), (ERRORED, other)) if value)
    refuse = lambda text: (print(f"- NO: {text}\n`{ONE}` is not proven{both}.", file=out), 1)[1]   # noqa: E731
    for name, value, example in ((ASSERTED, sign, "what the runner prints when a test fails on an assertion, as `^FAIL: `"),
                                 (ERRORED, other, "what it prints when a test fails otherwise, as `^ERROR: `")):
        try:
            re.compile(value)
        except re.error:
            return refuse(f"the register's `{name}` is not a regular expression ('{value}'): it is {example} for Python's own runner, written with: start.py set SLICE {name} \"...\"")
    project = read["project"].resolve()
    path = (project / test).resolve()
    if project not in path.parents or not path.is_file():
        return refuse(f"there is no file '{test}' in the project: step 0's trivial test is given as its path, taken from the project's folder")
    test = path.relative_to(project).as_posix()
    whole = text_of(read, test)
    if whole is None or old == new or whole.count(old) != 1:
        return refuse(f"the words to change (\"{old}\") are in {test} {0 if whole is None else whole.count(old)} times: they name one place in the trivial test, "
                      "and become something else there, so that what it asserts no longer holds")
    command = one_test(read, kept, test, proven=False)
    absent = pathlib.PurePosixPath(test)
    absent = absent.with_name("not-there-" + absent.name).as_posix()
    printed = lambda value, said: bool(value) and bool(re.search(value, said, re.M))   # noqa: E731
    wrong = {ASSERTED: [], ERRORED: []}          # what each sign said that it should not, where the command itself holds
    code, said = machine.shell(command, timeout=WAIT)
    if code != 0:
        return refuse(f"run as written (`{command}`), {test} fails: {last(said)}. `{ONE}` is put right with the `set` command")
    for name, value, what in ((ASSERTED, sign, "a failed assertion"), (ERRORED, other, "a test that failed otherwise")):
        if printed(value, said):
            wrong[name].append(f"run as written (`{command}`), {test} passes, and what is printed holds the sign of {what}")
    print(f"- yes: `{command}` passes on {test} as written", file=out)
    with Altered(read, test, whole.replace(old, new)):
        code, said = machine.shell(command, timeout=WAIT)
    if code == 0:
        return refuse(f"with what {test} asserts turned round, `{command}` still passes: it does not run that file. `{ONE}` is put right with the `set` command")
    if sign and not printed(sign, said):
        wrong[ASSERTED].append(f"with what {test} asserts turned round, `{command}` fails and prints no such sign (its last words: {last(said)})")
    if printed(other, said):
        wrong[ERRORED].append(f"with what {test} asserts turned round, `{command}` prints the sign of a test that failed otherwise: a failed assertion could not be told from a mistake")
    print("- yes: with what it asserts turned round, it fails", file=out)
    with Altered(read, test, BROKEN + whole):
        code, said = machine.shell(command, timeout=WAIT)
    if code == 0:
        return refuse(f"with {test} made unreadable (a line of closing brackets put first), `{command}` still passes: a mistake in a test would be taken for green. "
                      f"`{ONE}` is put right with the `set` command")
    if printed(sign, said):
        wrong[ASSERTED].append(f"with {test} made unreadable (a line of closing brackets put first), `{command}` prints the sign of a failed assertion: "
                               "a mistake in a test could not be told from a failure of what it asserts")
    mistaken, words = printed(other, said), last(said)
    print("- yes: made unreadable, it fails", file=out)
    code, said = machine.shell(one_test(read, kept, absent, proven=False), timeout=WAIT)
    if code == 0:
        return refuse(f"asked for a file that is not there ({absent}), the command passes: a test that ran nothing would be taken for green. "
                      f"`{ONE}` is put right with the `set` command, so that a file that is not there fails")
    if printed(sign, said):
        wrong[ASSERTED].append(f"asked for a file that is not there ({absent}), the command prints the sign of a failed assertion")
    if other and not mistaken and not printed(other, said):
        wrong[ERRORED].append(f"with {test} made unreadable, and asked for a file that is not there, `{command}` fails both times and prints no such sign at either "
                              f"(its last words: {words}; {last(said)})")
    print("- yes: asked for a file that is not there, it fails", file=out)
    at = start.now()
    kept["entries"][ONE].update(holds="how one test file is run alone: the stack's own test command, with {file} where the file goes", by="the builder, before the first red")
    register.proved(kept, ONE, at, f"it ran {test} alone: passed as written, failed with its assertion turned round, failed when unreadable and when not there")
    holds = {ASSERTED: ("a regular expression found in what that command prints when a test fails on what it asserts, and not when it cannot be run",
                        "printed when the trivial test's assertion was turned round, and not when it passed, was unreadable or was not there"),
             ERRORED: ("a regular expression found in what that command prints when a test fails otherwise than on what it asserts",
                       "printed when the trivial test was unreadable or was not there, and not when it passed or its assertion was turned round")}
    for name, value in ((ASSERTED, sign), (ERRORED, other)):
        if value:
            kept["entries"][name].update(holds=holds[name][0], by="the builder, before the first red", proven=None)
            if not wrong[name]:
                register.proved(kept, name, at, holds[name][1])
    register.save(read["register"], kept)
    failed = [(name, value, wrong[name][0]) for name, value in ((ASSERTED, sign), (ERRORED, other)) if wrong[name]]
    for name, value, why in failed:
        print(f"- NO: {why} ('{value}'). `{ONE}` is proven, and the register says so; `{name}` is not: it is made narrower with the `set` command and proven again, "
              f"or, where the runner prints the same for a failed assertion and a mistake, each red is shown by words: {BY_WORDS}", file=out)
    if failed:
        return 1
    if not sign:
        print(f"`{ONE}` is proven, and the register says so. The register has no `{ASSERTED}`, so each red is shown by words: {BY_WORDS}.", file=out)
        return 0
    print(f"- yes: the sign ('{sign}') is printed when what it asserts is turned round, and at no other of these runs", file=out)
    if not other:
        print(f"`{ONE}` and `{ASSERTED}` are proven, and the register says so. The register has no `{ERRORED}` (what the runner prints when a test fails otherwise than on what it "
              f"asserts, as `^ERROR: ` for Python's own runner): until it is written and proven, each red is shown by words: {BY_WORDS}.", file=out)
        return 0
    print(f"- yes: the sign of a test that failed otherwise ('{other}') is printed when it is unreadable or not there, and not when it passes or fails on what it asserts", file=out)
    print(f"`{ONE}`, `{ASSERTED}` and `{ERRORED}` are proven, and the register says so.", file=out)
    return 0


# --- step, red, green, gap ---------------------------------------------------------------------------------------------

def not_committed(read, machine, kept):
    """The files changed and in no commit, as git's status lists them, but what the scripts' own runs leave there, which is no one's work: what they draw
    into the commits (`.kd/`, drawn again here, and gone with the next commit), and what the product stored under the register's `data` (as the `load`
    command's proof leaves it). Met in the builder's paid runs: `start.py set` before `step` drew the entries, and a session got past the refusal with
    `git stash -u`."""
    return loose_files(read, machine, kept)


def loose_files(read, machine, kept, draw=True):
    """`not_committed`'s lines; with `draw` false, what the scripts draw is not drawn again first, and nothing is written."""
    if draw:
        start.keep_drawn(read, kept)
    data = kept["entries"].get("data", {}).get("value", "").strip().strip("/")
    path = lambda line: line[3:].strip().strip('"')         # noqa: E731
    return [line for line in machine.git("status", "--porcelain", "--untracked-files=all")[1].splitlines()
            if not path(line).startswith(start.DRAWN) and not (data and (path(line) == data or path(line).startswith(data + "/")))]


def way_of(held):
    """one | batch | fix | journeys: how a step is built. A step opened before there was a choice was built a criterion at a time."""
    return held.get("way", "one")


DEFAULT_WAY = "principles"        # how a slice is built where its conducting names no way (the owner's choice of 2026-12-19); `--way protocol` the other


def way_of_build(record):
    """principles | protocol: how the slice is built, from what `conducted.json` keeps (`record`): the way it names; else, for a build begun before
    there was a choice (its steps conducted and no way named), the protocol's; else the default (`KD_WAY_DEFAULT` where it is set: the unit tests')."""
    record = record or {}
    if record.get("way"):
        return record["way"]
    return "protocol" if record.get("steps") else (os.environ.get("KD_WAY_DEFAULT") or DEFAULT_WAY)


def principled(held):
    """Whether a step is built the principles way, its journeys step among them: its commit is `principles.py`'s."""
    return way_of(held) == "principles" or bool(held.get("principles"))


def is_fix(kept, name):
    """Whether a row of the register is a finding a fix step holds, and no row of the plan."""
    return bool((register.row(kept, name) or {}).get("fix"))


def may_name(kept, held, row):
    """Whether a test of the open step may name this row: a row the step holds; in a fix step also any criterion of the plan, whose test the fix
    corrects where it should have caught the finding."""
    return row in held["rows"] or (way_of(held) == "fix" and not is_fix(kept, row)) or row in built_earlier(kept)


def built_earlier(kept):
    """The rows a committed step built (not one that waited on a gap there). A later step may correct the test of one, where a row of its own makes what
    that test sets up no longer allowed (met on 2026-12-14: an earlier test asked for an invoice of a client no sheet has, to show a failed save; a later
    row refuses such a client, and three rows could not be built). The test keeps what it asserted (`asserting_less`), is seen again as it stands
    (`red`), and the gate names it in its answer."""
    return {row for held in (kept.get("steps") or {}).values() if held.get("commit") for row in held["rows"] if row not in held.get("waits", [])}


def found_rows(kept, number, findings):
    """The findings a fix step holds, each a row of the register marked `fix` (made where it is not one yet): their names."""
    names = {row["name"]: row for row in kept["rows"]}
    wrong = [name for name in findings if not FINDING.fullmatch(name) or (name in names and not names[name].get("fix"))]
    if wrong or not findings:
        raise Refused(f"{', '.join(wrong) or 'no finding'} is not a confirmed finding's name: a fix step holds findings, each named as the matching names it, "
                      "its reader's file's name, a colon and its line (`step SLICE N --fix cold-1:3 security:2`), and never a row of the plan")
    for name in findings:
        if name not in names:
            row = {"name": name, "criterion": f"the finding {name}: its reproduction, made a test", "from": f"a finding, fixed in step {number}", "under": "",
                   "homes": [], "no home": "a finding, and no row of the plan", "shown": [], "not shown": "a finding, and no row of the plan", "harm": "", "fix": number}
            kept["rows"].append({**row, "mark": register.row_mark(row), "stamps": []})
    return list(dict.fromkeys(findings))


def journeys_at(kept):
    """The register's `journeys-at`, the folder the journeys live in, or ''."""
    return (kept["entries"].get(start.JOURNEYS_AT) or {}).get("value", "").strip().strip("/")


def drawn_journeys(read):
    """{a journey: {states, rows}} of `.kd/journeys.json` as the commits hold it; Refused where it cannot be read."""
    try:
        held = json.loads((read["project"] / start.JOURNEYS).read_text(encoding="utf-8"))["journeys"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise Refused(f"{start.JOURNEYS} cannot be read ({type(error).__name__}): the start draws it where the stack picks the journeys, before every commit") from None
    if not isinstance(held, dict):
        raise Refused(f"{start.JOURNEYS} holds no journeys: it is drawn again by the start's `register`")
    return held


def journey_rows(read, kept, number, named):
    """The journeys the journeys step holds, each a row of the register marked `journey` (made where it is not one yet): their names. Every journey
    `.kd/journeys.json` draws, and nothing else: none is named on the command."""
    if named:
        raise Refused(f"the journeys step names no row: it holds every journey {start.JOURNEYS} draws (`step SLICE N {JOURNEYS}`)")
    if not start.journeys_of(read):
        raise Refused("the stack picks no journey tool (`For: journeys`), so there is no journeys step: a test that drives a browser is a journey's, and none is written")
    drawn = drawn_journeys(read)
    if not drawn:
        raise Refused(f"{start.JOURNEYS} draws no journey: no row of the register is shown on a screen, and there is nothing for a journey to show")
    names = {row["name"]: row for row in kept["rows"]}
    for name, held in drawn.items():
        criterion = (f"the journey {name}: through {', '.join(held.get('states', []))}; its steps: "
                     + "; ".join(f"{state}: {', '.join(rows)}" for state, rows in held.get("rows", {}).items()))
        row = {"name": name, "criterion": criterion, "from": f"the journeys, step {number}", "under": "", "homes": [], "no home": "a journey, and no row of the plan",
               "shown": [{"state": state, "title": ""} for state in held.get("rows", {})], "not shown": "", "harm": "", "journey": number}
        if name in names and not names[name].get("journey"):
            raise Refused(f"{name} is a row of the plan already, and a journey of {start.JOURNEYS} is named so too: the journeys are drawn again")
        if name in names:
            names[name].update({key: value for key, value in row.items() if key != "journey"})
        else:
            kept["rows"].append({**row, "mark": register.row_mark(row), "stamps": []})
    return list(drawn)


def step(read, machine, kept, number, rows, out):
    way = "journeys" if JOURNEYS in rows else "fix" if FIX in rows else "batch" if BATCH in rows else "principles" if PRINCIPLES in rows else "one"
    if sum(each in rows for each in (FIX, BATCH, JOURNEYS, PRINCIPLES)) > 1:
        raise Refused(f"a step is built the batch way or is a fix, and not both, and the journeys' step is neither: step SLICE N {FIX} FINDING ..., "
                      f"or step SLICE N {JOURNEYS}")
    rows = [row for row in rows if row not in (BATCH, FIX, JOURNEYS, PRINCIPLES)]
    steps = kept.setdefault("steps", {})
    if not re.fullmatch(r"[1-9]\d*", number) or number in steps:
        raise Refused(f"'{number}' is not the number of a new step: steps are numbered from 1, and {', '.join(steps) or 'none'} is opened already")
    for other, held in steps.items():
        if not held.get("commit"):
            raise Refused(f"step {other} is open and not committed: its gate comes first (the `gate` command), then the next step is opened")
    if not kept["step 0"].get("commit"):
        raise Refused("this build was begun before step 0's commit was this script's to make, and its register does not say which commit is step 0's: it is started again "
                      "from its plan, with the start's `start` command in a new copy" if steps else
                      "step 0 is proven and not committed: its commit is this script's to make, after checking it alone in a new folder and looking through it for a secret: "
                      "gate SLICE \"what step 0 holds, in a line\"")
    for row, each in standing_gaps(kept)[:1]:
        raise Refused(f"the build stopped at a gap ({row}: {each['missing']}), which went to the {each['stage']} stage: no step is opened until it is settled and drawn again there, "
                      "and the register made again with the start's `register` command")
    names = [row["name"] for row in kept["rows"] if not row.get("fix") and not row.get("journey")]
    unknown = [name for name in rows if name not in names] if way not in ("fix", "journeys") else []
    if unknown or (not rows and way not in ("fix", "journeys")):
        raise Refused(f"{', '.join(unknown) or 'no row'} is no row of the register: a step names the rows it holds, as the register names them: {', '.join(names)}")
    if way == "fix":
        rows = found_rows(kept, number, rows)
    if way == "journeys":
        rows = journey_rows(read, kept, number, rows)
    for name in rows:
        for other, held in steps.items():
            if name in held["rows"] and name not in held.get("waits", []) and (register.row(kept, name) or {}).get("stamps"):
                raise Refused(f"{name} is held by step {other} already: a row is in one step, and in a second only where it waited on a gap in the first "
                              "or the plan has said it differently since")
    dirty = not_committed(read, machine, kept)
    if dirty:
        raise Refused(f"{len(dirty)} files are changed and in no commit (the first: {dirty[0][3:]}): a step starts from a commit, so that what it added can be told. "
                      "They are committed with the step they belong to" + ("" if steps else " (before any step, what changed of step 0 is committed by `gate SLICE MESSAGE`)")
                      + ", or removed")
    code, head = machine.git("rev-parse", "HEAD")
    if code != 0:
        raise Refused(f"the build's worktree has no commit to start a step from ({last(head)}): step 0 is committed first, by the `gate` command")
    steps[number] = {"rows": list(dict.fromkeys(rows)), "way": way, "base": head.strip(), "opened": start.now(), "commit": "", "plan": kept["plan"]}
    register.save(read["register"], kept)
    start.keep_still(read, machine)
    print(f"step {number} is open, from {head.strip()[:7]}: it holds {', '.join(steps[number]['rows'])}. " + (
          "It is the journeys: for each journey of " + start.JOURNEYS + ", one file of the journey tool in `" + journeys_at(kept) + "`, marked `kd-journey: J1`, "
          "that goes through each state of its path as a person does, every row its states show one named step (`test.step('ROW: what she sees', ...)`, or "
          "the binding's `tracing.group`), and its `red` by words (`red SLICE TEST OLD NEW`): over the code that is there it passes as written, and fails "
          "with OLD turned to NEW; then `green`." if way == "journeys" else
          "It is a fix: for each finding, its reproduction made a test, one file marked `kd-fixes: FINDING`, and its `red` on the build as it stands, before any "
          "change of the fix; then the least change that passes it, and `green`. A criterion's own test that should have caught it is corrected, keeps what it "
          "asserted, and is seen `red` too. A change of structure is no fix: it goes back to the design." if way == "fix" else
          "It is built the batch way: every test of the step first, one file a row marked `kd-holds: ROW`, each seen `red` before any code of the step is written; "
          "then the code for the whole step in one pass; then `green` for each test." if way == "batch" else
          "Each is built a criterion at a time: its own test, one file marked `kd-holds: ROW`, and its `red`; beneath it, a test that imports the code for each "
          "piece of logic and each edge (`kd-branch: ROW: what it checks`), each `red`, its code, `green`; then `green` for the row's own test."), file=out)
    return 0


def cut_rows(read, kept, number):
    """(the rows the cut gives step `number`, '') or (None, why there are none): the cut as the script that conducts keeps it (`cut.json`), for the plan
    as it stands."""
    try:
        held = json.loads((read["made"] / CUT).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None, "there is no cut: the slice is cut into steps first (`conduct.py cut SLICE FILE`)"
    if not isinstance(held, dict) or held.get("plan") != kept["plan"]:
        return None, "the cut was made before the plan was drawn again: it is made again first (`conduct.py cut SLICE FILE`), its rows as the register names them now"
    rows = next((each.get("rows") for each in held.get("steps") or [] if isinstance(each, dict) and each.get("step") == number), None)
    return (list(rows), "") if rows else (None, f"the cut, made for the plan as it stands, has no step {number}: the cut is made again (`conduct.py cut SLICE FILE`)")


def stale_step(read, machine, kept, draw=True):
    """The open step where it was opened from the plan as it was: {step, rows, cut, why, wrong}, `why` what changed since and `wrong` each thing in the
    way of opening it again by script (`reopen`), a line each; None where no step but a fix is open, or the open one is as the plan and the cut say.
    Stale where the register was made again since it was opened (the plan's mark it was opened under is another, or, for a step opened before that
    was kept, the planning folder changed between its base and the branch's head), or where its rows are not the cut's for it. With `draw` false,
    nothing is written (`conduct.py next`)."""
    steps = kept.get("steps") or {}
    number, held = next(((number, held) for number, held in steps.items() if not held.get("commit")), (None, None))
    if number is None or way_of(held) == "fix":
        return None
    cut, why_not = cut_rows(read, kept, number)
    redrawn = held["plan"] != kept["plan"] if held.get("plan") else machine.git("diff", "--quiet", held["base"], "HEAD", "--", start.relative(read, read["planning"]))[0] == 1
    other = cut is not None and sorted(held["rows"]) != sorted(cut)
    if not redrawn and not other:
        return None
    why = (f"was opened from {held['base'][:7]} with {', '.join(held['rows'])}" + ("; the plan was drawn again since, and the register made again" if redrawn else "")
           + (f"; the cut gives it {', '.join(cut)}" if other else ""))
    wrong = [] if cut is not None else [why_not]
    later = max(int(each) for each in steps)
    if int(number) != later:
        wrong.append(f"step {number} is not the last step opened (step {later} is): only the last is opened again")
    wrong += [f"{row} waits on a gap that went to the {each['stage']} stage: it is settled there and the register made again first" for row, each in standing_gaps(kept)[:1]]
    loose = loose_files(read, machine, kept, draw)
    if loose:
        wrong.append(f"the tree holds changes of the product's code or tests that no commit does ({', '.join(line[3:] for line in loose[:8])}"
                     + (f", and {len(loose) - 8} more" if len(loose) > 8 else "") + "): they are kept first, committed or moved out of the project, as the "
                     "owner decides, since a step opened again starts from the branch's head")
    return {"step": number, "rows": list(held["rows"]), "cut": cut, "why": why, "wrong": wrong}


def reopen(read, machine, kept, number, out):
    """An open step opened again after the plan changed: its record set aside (kept in the register under `steps set aside`, with when and why), every
    stamp recorded in it marked set aside so that no gate counts it, and the step opened again with the cut's rows from the branch's head, as `step`
    opens one. Refused unless it is open, the last opened, and stale (`stale_step`), and where anything is in the way. Met in a real build
    (2026-12-16): step 2 was opened with two rows; the plan was merged again, the register made again and the steps cut again, step 2 now four rows;
    its gate refused whatever was built, and no command opened it again."""
    held = (kept.get("steps") or {}).get(number)
    if not held:
        raise Refused(f"'{number}' is no step of this build: the steps opened are {', '.join(kept.get('steps') or {}) or 'none'}")
    if held.get("commit"):
        raise Refused(f"step {number} is committed at {held['commit'][:7]}: what is committed stands, and only an open step is opened again")
    if way_of(held) == "fix":
        raise Refused(f"step {number} is a fix, which holds findings and is no step of the cut: it is never opened again by this command")
    found = stale_step(read, machine, kept)
    if found is None:
        raise Refused(f"step {number} was opened from the plan as it stands, with the rows the cut gives it: there is nothing to open again, and it is built as it is")
    if found["wrong"]:
        raise Refused(f"step {number} {found['why']}, and is not opened again: " + "; and ".join(found["wrong"]))
    at, again = start.now(), copy.deepcopy(kept)
    aside = again["steps"].pop(number)
    marked = 0
    for row in again["rows"]:
        for each in row["stamps"]:
            if each.get("step") == number:
                each["set aside"], each["step"] = {"step": number, "at": at}, None
                marked += 1
    again.setdefault(SET_ASIDE, []).append({"step": number, "at": at, "why": found["why"], "stamps": marked, "record": aside})
    said = io.StringIO()
    # Opened again the way it was opened: the principles way's step stays one (met in the owner's build on 0.1.27, a step reopened the protocol's way).
    way = [BATCH] if way_of(aside) == "batch" else [PRINCIPLES] if way_of(aside) == "principles" else []
    step(read, machine, again, number, [*way, *found["cut"]], said)
    print(f"step {number} {found['why']}: its record is set aside (kept in the register under `{SET_ASIDE}`, with when and why), with the {marked} stamps of "
          "its reds, greens and gaps, which no gate counts; its tests are seen red again in the step opened again.", file=out)
    print(said.getvalue().rstrip(), file=out)
    return 0


def signs(kept):
    """(the sign of a failed assertion, the sign of a test that failed otherwise), each the entry as the register has it, or {}."""
    return kept["entries"].get(ASSERTED, {}), kept["entries"].get(ERRORED, {})


def run_changed(read, machine, test, text, command, at):
    """One run of a test with its file changed, and the file put back: in the project (kept meanwhile in the build's folder), or in a copy laid out for one command."""
    if at is None:
        with Altered(read, test, text):
            return machine.shell(command, timeout=WAIT)
    path = at / test
    held = path.read_bytes()
    try:
        path.write_bytes(text.encode("utf-8"))
        start.moved_on(path)
        return machine.shell(command, timeout=WAIT, at=at)
    finally:
        path.write_bytes(held)
        start.moved_on(path)


def seen_failing(read, machine, kept, test, command, pairs, unreached, at=None, where=""):
    """One test file run and seen failing: (the runner's last words, how: by the sign of a failed assertion, by words turned round, or by an error, with
    its first line). A failure of any kind is a red: met in the paid runs, refusing one by an error had catch-alls and fillers written only to turn an
    error into a failed assertion. Raises `Passed` for a test that passes; refuses one whose command could not be run or gave no answer, and a red by
    the sign where the register's signs are not proven (then it is shown by words, or taken as by an error with `--unreached`)."""
    whole, (sign, other) = text_of(read, test), signs(kept)
    turned = turned_words(test, whole, pairs) if pairs else None
    if turned is None and not unreached:
        signs_proven(sign, other)
    code, said = machine.shell(command, timeout=WAIT) if at is None else machine.shell(command, timeout=WAIT, at=at)
    if code == 0:
        raise Passed(f"{test} passes{where} (`{command}`)")
    if code in (124, 127):
        raise Refused(f"{test} could not be run{where} or gave no answer ({last(said)}): `test-one` is put right, or what the test waits on, and `red` again")
    by_error = {"shown": "error", "error": first_error(said)}
    if unreached:
        return said, by_error
    if turned is None:
        return said, ({"shown": "sign"} if asserted(kept, said) and not re.search(other["value"], said, re.M) else by_error)
    passed, _again = run_changed(read, machine, test, turned, command, at)
    if passed != 0:
        return said, by_error
    words = "; ".join(f"\"{old}\" turned to \"{new}\"" for old, new in zip(pairs[::2], pairs[1::2]))
    return said, {"shown": "turned", "pairs": [list(each) for each in zip(pairs[::2], pairs[1::2])], "how": f": it passes with {words}, and is put back as written"}


def turned_words(test, whole, pairs):
    """The test's text with each pair's words turned round, or the refusal of pairs that do not name one place each."""
    if len(pairs) % 2 or whole is None:
        raise Refused(f"the words to turn round come in pairs after the test's file: {BY_WORDS}")
    turned = whole
    for old, new in zip(pairs[::2], pairs[1::2]):
        if old == new or whole.count(old) != 1:
            raise Refused(f"the words to turn round (\"{old}\") are in {test} {whole.count(old)} times and become \"{new}\": they name one place in the test, "
                          "and become something else there")
        turned = turned.replace(old, new, 1)
    return turned


def signs_proven(sign, other):
    """Refuses a red by the sign where the register's signs are not written and proven: a failed assertion could not be told from an error."""
    if not sign.get("value"):
        raise Refused(f"the register has no `{ASSERTED}`, so a failed assertion cannot be told from a mistake by what the runner prints: the red is shown by words: {BY_WORDS}")
    if not sign.get("proven"):
        raise Refused(f"`{ASSERTED}` is not proven as it stands: the `prove` command proves it on step 0's trivial test; or the red is shown by words: {BY_WORDS}")
    if not other.get("proven"):
        raise Refused(f"the register's `{ERRORED}` is not " + ("proven as it stands" if other.get("value") else "written") + ": it is what the runner prints when a test fails otherwise than "
                      f"on what it asserts (as `^ERROR: ` for Python's own runner), so that a failed assertion with errors beside it is not taken for a red. It is written with "
                      f"start.py set SLICE {ERRORED} \"...\" and proven with the `prove` command; or the red is shown by words: {BY_WORDS}")


RAISED, NEXT_HEADING = start.RAISED, start.NEXT_HEADING
# The heading the runner gives a test that erred: unittest's `ERROR: NAME (WHERE)`, pytest's `___ ERROR at setup of NAME ___`.
ERRED = re.compile(r"^(?:ERROR: (\w+) \(([\w.]+)\)|_+ ERROR at (setup|teardown) of (\S+) _+)\s*$", re.M)


def first_error(said):
    """The error a red failed by, as the traceback's own last line says it (`KeyError: 'X'`): of the first test the runner says erred, and never the
    assertion of another test of the file, which unittest prints after the errors; with where it was raised, where that was a class's or a module's
    set-up. Where the runner names no test that erred, the last line naming an error that is no assertion's, or the run's last words."""
    erred = ERRED.search(said)
    if erred:
        raised = RAISED.findall(NEXT_HEADING.split(said[erred.end():], maxsplit=1)[0])
        if raised:
            name, where, when, of = erred.groups(default="")
            place = {"setUpClass": f", raised in the set-up of the class {where.rpartition('.')[2]} ({where.rpartition('.')[0]})",
                     "setUpModule": f", raised in the set-up of the module {where}"}.get(name, f", raised in the set-up of {of}" if when == "setup" else "")
            return (raised[-1].strip() + place)[:240]
    found = RAISED.findall(said)
    found = [each for each in found if not each.startswith("AssertionError")] or found
    return found[-1].strip()[:200] if found else last(said)


@contextlib.contextmanager
def as_it_was(read, machine, was):
    """The project as it stood when a test was first seen red, laid out alone in a new folder, with the tests as they stand now (every file among the tests,
    and what the scripts draw into the commits, `.kd/`) and the stack's install run there: where a test changed after its green is seen red again, with
    no code taken out by hand."""
    install = start.command_of(read, "install")
    with tempfile.TemporaryDirectory(prefix="kd-red-") as folder:
        copy = pathlib.Path(folder).resolve() / "copy"
        copy.mkdir()
        index, environ = read["made"] / "index.red", machine.environ
        machine.environ = {**environ, "GIT_INDEX_FILE": str(index)}
        try:
            for arguments in (("read-tree", was), ("checkout-index", "-a", f"--prefix={copy.as_posix()}/")):
                code, said = machine.git(*arguments)
                if code != 0:
                    raise Refused(f"the project as it stood at the test's first red could not be laid out (`git {arguments[0]}`: {last(said)}): the test is seen red again by hand, "
                                  "with what passes it taken out, then put back")
        finally:
            machine.environ = environ
            index.unlink(missing_ok=True)
        mine = lambda path: (among_tests(path) and no_code(read, path) != "the plan's") or path.startswith(start.DRAWN)   # noqa: E731
        for path in sorted(copy.rglob("*")):
            if path.is_file() and mine(path.relative_to(copy).as_posix()):
                path.unlink()
        for path in files(machine):
            if mine(path):
                (copy / path).parent.mkdir(parents=True, exist_ok=True)
                (copy / path).write_bytes((read["project"] / path).read_bytes())
        if install:
            code, said = machine.shell(install, at=copy)
            if code != 0:
                raise Refused(f"`{install}` fails in the copy of the project as it stood at the test's first red ({last(said)}): the test is seen red again by hand, "
                              "with what passes it taken out, then put back")
        yield copy


def red(read, machine, kept, test, words, out):
    unreached, pairs = UNREACHED in words, [each for each in words if each != UNREACHED]
    number, held = open_step(kept)
    test, mark = the_mark(read, machine, kept, test)
    if mark["kind"] == "journey":
        return journey_red(read, machine, kept, number, held, test, mark, pairs, out)
    row, batch = mark["row"], way_of(held) == "batch"
    if not may_name(kept, held, row):
        raise Refused(f"{test} names {row}, which step {number} does not hold (it holds {', '.join(held['rows'])}): a step builds its own rows, and a fault met elsewhere is a line of the report")
    if unreached and pairs:
        raise Refused(f"a red is shown by words or recorded as not reached, and not both: red SLICE {test} {UNREACHED}, with no words after it")
    was, now = seen(kept, test, "red"), tree(read, machine)
    if was and was.get("step") == number and was["hash"] != content(read, kept, test) and was.get("on"):
        raise Refused(f"{test} was seen red on the change {was['on']}, and its content changed since: it is shown to fail on that change again: resolve {was['on']} test {test}")
    if was and was.get("step") == number and was["hash"] != content(read, kept, test) and any(not among_tests(path) for path in changed(machine, was["tree"], now)):
        return red_again(read, machine, kept, number, test, mark, was, pairs, unreached, out)
    if not batch:
        not_cut(read, machine, kept, held, test, now)
    command = one_test(read, kept, test)
    same = bool(was) and was.get("step") == number and was["hash"] == content(read, kept, test) and was.get("command") == command
    if same and not (pairs and was.get("shown") in BY_ERROR):         # a red by an error may still be shown by words, on the test as it is
        return red_stands(kept, test, was, out)
    try:
        said, shown = seen_failing(read, machine, kept, test, command, pairs, unreached)
    except Passed:
        if same:
            return red_stands(kept, test, was, out)
        return held_already(read, kept, number, test, mark, now, command, out, without_the_step(read, machine, kept, held, test, command))
    how = shown.pop("how", "")
    held.get(SEEN, {}).pop(test, None)
    ran = tests_ran(said)
    if ran and ran["passed"]:
        how += f". {ran['passed']} of its {ran['ran']} tests passed at its red, {HELD}"
    stamp(kept, row, "red", test=test, hash=content(read, kept, test), kind=mark["kind"], branch=mark["words"], step=number, tree=now, command=command, said=last(said),
          marks=marks_of(read, kept, test), **shown, **({"tests": ran} if ran else {}))
    register.save(read["register"], kept)
    say_red(kept, number, held, test, mark, said, shown, how, out)
    return 0


ABLE = "able to fail"            # a journey's red: it passes over the code that is there, and fails with one of its expected words turned


def journey_red(read, machine, kept, number, held, test, mark, pairs, out):
    """A journey's red. A journey is written once the rows it walks are built, so it is proven able to fail, as step 0 proves its trivial tests: it
    passes as written, and fails with the words OLD turned to NEW (an expected word of a step it asserts). Recorded so (`able to fail`), never as held
    already, and never listed at the slice's end as not seen failing. `green` then runs it as written."""
    if not may_name(kept, held, mark["row"]):
        raise Refused(f"{test} names {mark['row']}, which step {number} does not hold (it holds {', '.join(held['rows'])})")
    if not pairs:
        raise Refused(f"{test} is a journey, written over code that is there: its red shows it able to fail, by words: red SLICE {test} OLD NEW, OLD an expected "
                      "word of a step it asserts and NEW another, so that it fails")
    turned = turned_words(test, text_of(read, test), pairs)
    command = one_test(read, kept, test)
    code, said = machine.shell(command, timeout=WAIT)
    if code != 0:
        raise Refused(f"{test} fails as written (`{command}`: {last(said)}): a journey runs over the rows that are built, so it passes as written. Where the "
                      "journey is wrong it is put right; where the product is, the least mend beneath a `kd-branch` unit test seen red first; then its `red` again")
    failed, turned_said = run_changed(read, machine, test, turned, command, None)
    words = "; ".join(f"\"{old}\" turned to \"{new}\"" for old, new in zip(pairs[::2], pairs[1::2]))
    if failed == 0:
        raise Refused(f"{test} still passes with {words}: what it asserts there is not what the browser shows. Words are given that turn round an expected "
                      "word of one of its steps")
    stamp(kept, mark["row"], "red", test=test, hash=content(read, kept, test), kind="journey", branch="", step=number, tree=tree(read, machine), command=command,
          said=last(turned_said), marks=marks_of(read, kept, test), shown=ABLE, pairs=[list(each) for each in zip(pairs[::2], pairs[1::2])])
    register.save(read["register"], kept)
    print(f"red: {test} passes as written and fails with {words}: it is able to fail, and is put back as written. Next: `green {test}`.", file=out)
    return 0


def red_stands(kept, test, was, out):
    """A `red` of a test whose content is as it was at its red in this step: the red recorded stands, and nothing is run or recorded. Met in the builder's
    paid runs: called again after only a helper, a mark's words or the format changed, a test ran on the code written since, passed, and its real red was
    overwritten by `held already` and counted as written after its code."""
    shown = {HELD: HELD, "sign": "on what it asserts", "turned": "on what it asserts, shown by words"}.get(was.get("shown"), "by an error")
    passed = seen(kept, test, "green")
    print(f"{test} was seen red in this step already ({shown}, {was['at']}), and its content is as it was then: the red recorded stands, and nothing was run "
          "or recorded. A change to a helper, to a mark's words or to the format leaves it the test seen red; a test changed in what it does is `red` again. Next: "
          + ("nothing more for it." if passed and passed["n"] > was["n"] else f"the code that passes it, then `green {test}`."), file=out)
    return 0


BUILT_BEFORE, PASSED_AT_RED = "built before its test", "tests passed at their file's red"      # recorded on a step at its commit
WRITTEN_AFTER, SHORTENED = "written after their code", "marks shortened"
BY_ERROR = ("error", "unreached")     # a red by an error, and its older word, `--unreached`
HELD = "held already"           # a test that passed at its red: the code already written holds it, so it was never seen failing


def held_already(read, kept, number, test, mark, tree_, command, out, without=None):
    """A test that passes at its red, recorded so with its red and its green together, and with how it fares on the project as the step found it
    (`without`): one that fails there can tell the step's code from none, and was written after its code; one that passes there too was never seen
    failing, and is listed at the slice's end for the mutation tool and the readers. No refusal: in the paid runs, refusing it moved test files out of
    the project and emptied assertions. Where it was seen is kept, as a place no code may be taken out from to make it red later."""
    kept["steps"][number].setdefault(SEEN, {})[test] = {"tree": tree_, "at": start.now(), "why": f"it passed at its red, {HELD}"}
    hash_ = content(read, kept, test)
    stamp(kept, mark["row"], "red", test=test, hash=hash_, kind=mark["kind"], branch=mark["words"], step=number, tree=tree_, command=command, said="passed", shown=HELD,
          marks=marks_of(read, kept, test), **({"without": without} if without else {}))
    stamp(kept, mark["row"], "green", test=test, hash=hash_, step=number, changed=[], lines=[], held=True)
    register.save(read["register"], kept)
    fares = {None: "", "passes": "; passes on the project as the step found it too"}.get(without, f"; {without}" if without and without.startswith("not tried")
                                                                                      else f"; fails on the project as the step found it ({without})")
    print(f"{HELD}{fares}: {test} passes on the code already written (`{command}`): recorded as {HELD}, with its red and its green"
          + ("; listed at the slice's end for the mutation tool and the readers" if not failed_without(without) else ", and counted as written after its code")
          + ". Nothing more is needed for it; where it is to assert what is not built yet, it is changed and `red` again.", file=out)
    return 0


def marks_of(read, kept, test):
    """[{kind, said}] of each mark a test file carries: what its words were at its red, so that a mark shortened since is said at the gate."""
    return [{"kind": mark["kind"], "said": mark["said"]} for mark in marks(text_of(read, test) or "", [row["name"] for row in kept["rows"]])]


def failed_without(without):
    """Whether a test held already failed on the project as the step found it."""
    return bool(without) and without.startswith(("on what it asserts", "by an error"))


def without_the_step(read, machine, kept, held, test, command):
    """How a test held already fares on the project as the step found it (its opening commit, laid out alone, with the tests as they are now): `on what it
    asserts`, `by an error: FIRST LINE`, `passes`, or `not tried: why` where the copy cannot be made. One run."""
    try:
        with as_it_was(read, machine, held["base"]) as copy:
            code, said = machine.shell(command, timeout=WAIT, at=copy)
    except (Refused, start.Refused) as error:
        return f"not tried on the project as the step found it: {error}"
    sign, other = signs(kept)
    if code == 0:
        return "passes"
    if sign.get("proven") and asserted(kept, said) and not (other.get("value") and re.search(other["value"], said, re.M)):
        return "on what it asserts"
    return f"by an error: {first_error(said)}"


def tests_ran(said):
    """{ran, failed: [the names of the tests that failed], passed} of one run, read from unittest's words (`FAIL: name (`, `Ran N tests`) or pytest's
    (`FAILED file::name`, `N passed`); None where neither is read, and the file is then counted whole."""
    failed = re.findall(r"^(?:FAIL|ERROR): (\w+) \(", said, re.M) + re.findall(r"^(?:FAILED|ERROR) [^\s:]+::(?:\w+::)*(\w+)", said, re.M)
    ran = re.search(r"^Ran (\d+) tests?\b", said, re.M)
    if ran:
        count = int(ran.group(1))
    else:
        counted = {kind: int(number) for number, kind in re.findall(r"\b(\d+) (passed|failed|errors?)\b", said)}
        if not counted:
            return None
        count = sum(counted.values())
    failed = list(dict.fromkeys(failed))
    return {"ran": count, "failed": failed, "passed": max(count - len(failed), 0)}


def say_red(kept, number, held, test, mark, said, shown, how, out):
    """What a red recorded is, and what comes next."""
    row, batch = mark["row"], way_of(held) == "batch"
    lacking = [name for name in held["rows"] if name not in waiting(kept, number) and not red_in(kept, name, number)] if batch else []
    print((f"red: {test} failed by an error, not on what it asserts ({shown.get('error') or last(said, 120)}): recorded so, and listed at the slice's end with "
            "the tests not seen failing on what they assert; it is green once it passes" if shown["shown"] in BY_ERROR else f"red: {test} failed on what it asserts ({last(said, 120)}){how}")
          + ". It holds " + (f"the criterion {row}" if mark["kind"] == "holds" else f"the reproduction of {row}" if mark["kind"] == "fixes" else f"a branch of {row}: {mark['words']}")
          + ((". Next: the least change that passes it, then `green`; a criterion's own test that should have caught it is corrected and seen `red` too."
              if mark["kind"] == "fixes" else f". Next, beneath it: a test that imports the code for each piece of logic and each edge (`kd-branch: {row}: what it checks`), each `red`, its code, then `green`; "
              f"then `green {test}`." if mark["kind"] == "holds" else ". Next: the least code that passes it, then `green`.") if not batch else f". Next: the test of each row with no red yet ({', '.join(lacking)}), and no code before."
             if lacking else ". Every row of the step has its red. Next: the code for the whole step, in one pass, then `green` for each test."), file=out)


def code_kept(path, text):
    """The lines of a code file that count as code, stripped: none blank or all comment, and none the audit leaves alone (a bare `pass`, `else` or bracket)."""
    lines = lines_in(text)
    quiet, _known = comments(path, lines)
    return [line.strip() for at, line in enumerate(lines) if at not in quiet and small_changes(path, line)]


def taken_out(read, machine, kept, was, now):
    """{a code file: how many lines it held at the tree `was` that are gone now, less those it gained since}, where that is more than none. Not the tests,
    not what is no code (the plan's, a tool's, the stack's, prose, settings or data), nor the folder the product keeps its data in (the register's `data`)."""
    data, gone = kept["entries"].get("data", {}).get("value", "").strip().strip("/"), {}
    for path, how in changed(machine, was, now).items():
        if how == "A" or among_tests(path) or no_code(read, path) or (data and (path == data or path.startswith(data + "/"))):
            continue
        (code, before), (still, after) = machine.git("show", f"{was}:{path}"), ((0, "") if how == "D" else machine.git("show", f"{now}:{path}"))
        if code != 0 or still != 0:
            continue
        then, there = (collections.Counter(code_kept(path, text)) for text in (before, after))
        lost = sum((then - there).values()) - sum((there - then).values())
        if lost > 0:
            gone[path] = lost
    return gone


def not_cut(read, machine, kept, held, test, now):
    """Refuses a red where code was taken out since the script last saw this test not red: more than ALLOWED lines, net, over the code files."""
    sight = held.get(SEEN, {}).get(test)
    gone = taken_out(read, machine, kept, sight["tree"], now) if sight else {}
    if sum(gone.values()) <= ALLOWED:
        return
    first = max(sorted(gone), key=gone.get)
    more = sum(gone.values()) - gone[first]
    raise Refused(f"{first}: {gone[first]} lines of code that were there when {test} was last seen not red ({sight['why']}, {sight['at']}) are gone now"
                  + (f", and {more} more in {len(gone) - 1} other files" if more else "") + ": no code is taken out to make a red, and nothing is recorded. "
                  f"The code is put back as it was, and `red` again: a test that passes on the code already written is recorded as {HELD}")


def sighted(read, machine, kept, held, test, now, why):
    """Keeps where the script saw a test not red, in the open step's record. Where code was taken out since the sight kept, that one stands: a second
    refused call on the code cut does not make the cut the place it is measured from."""
    sights = held.setdefault(SEEN, {})
    if test not in sights or sum(taken_out(read, machine, kept, sights[test]["tree"], now).values()) <= ALLOWED:
        sights[test] = {"tree": now, "at": start.now(), "why": why}
    register.save(read["register"], kept)


def red_in(kept, row, number):
    """Whether a criterion's own test was seen red in this step."""
    return any(each.get("what") == "red" and each.get("kind") == "holds" and each.get("step") == number for each in register.row(kept, row)["stamps"])


def red_again(read, machine, kept, number, test, mark, was, pairs, unreached, out):
    """A test changed after code was written under its red: the script takes the code out itself. The test as it stands is run on the project as it stood
    at its first red, and must fail there on what it asserts; where it had its green, it must pass on the project as it stands, and keeps the lines its
    green was given and its place in the order of the greens, so that a line written under a later criterion stays under it. No code is taken out by hand."""
    command = one_test(read, kept, test)
    try:
        said, shown = failing_as_it_was(read, machine, kept, test, command, was, pairs, unreached)
    except Passed:
        code, said = machine.shell(command, timeout=WAIT)
        if code != 0:
            raise Refused(f"{test} passes on the project as it stood at its first red, and fails as it stands now ({last(said)}): what it asserts was held then "
                          f"and is broken since. The code is mended until it passes, and `red {test}` again") from None
        return held_already(read, kept, number, test, mark, tree(read, machine), command, out)
    shown.pop("how", "")
    helpers = shown.get("helpers")
    kept["steps"][number].get(SEEN, {}).pop(test, None)
    passed = seen(kept, test, "green")
    before = passed if passed and passed["n"] > was["n"] and passed.get("step") == number else None
    stamp(kept, mark["row"], "red", test=test, hash=content(read, kept, test), kind=mark["kind"], branch=mark["words"], step=number, tree=was["tree"], command=command,
          said=last(said), again=True, **shown)
    text = (f"red again: {test}: the test's helpers changed since its red: {', '.join(helpers)}, so the project as it stood then cannot load it as it stands now "
            f"({last(said, 120)}); its red on what it asserts stands" if helpers else
            f"red again: {test}, as it stands now, " + ("fails by an error" if shown["shown"] in BY_ERROR else "fails on what it asserts")
            + f" on the project as it stood at its first red ({last(said, 120)}), laid out alone by this script with the tests as they are now: no code was taken out")
    if before and shown["shown"] not in BY_ERROR:
        code, now_said = machine.shell(command, timeout=WAIT)
        if code == 0:
            stamp(kept, mark["row"], "green", test=test, hash=content(read, kept, test), step=number, changed=before.get("changed", []), lines=before.get("lines", []), again=True,
                  order=before.get("order", before["n"]), carried=True)
            register.save(read["register"], kept)
            print(text + ". It passes on the project as it stands: that is its green again, with the lines its first green was given and its place among the greens.", file=out)
            return 0
        text += f". It does not pass on the project as it stands (`{command}`: {last(now_said)})"
    register.save(read["register"], kept)
    print(text + ". Next: `green`, once it passes.", file=out)
    return 0


def failing_as_it_was(read, machine, kept, test, command, was, pairs, unreached):
    """(what the runner said, how the red was shown) of a changed test run on the project as it stood at its first red. Where it cannot be run there
    and a helper among the tests changed since, the earlier red's standing (seen on what it asserts) is kept and the helpers are said: met in the paid
    runs, a red seen on what it asserts ended recorded as not reached."""
    with as_it_was(read, machine, was["tree"]) as copy:
        said, shown = seen_failing(read, machine, kept, test, command, pairs, unreached, at=copy, where=" on the project as it stood at its first red")
    helpers = sorted(path for path in changed(machine, was["tree"], tree(read, machine)) if among_tests(path) and path != test)
    if shown["shown"] in BY_ERROR and helpers and not unreached and was.get("shown") in ("sign", "turned"):
        return said, {"shown": was["shown"], "helpers": helpers}
    return said, shown


def green(read, machine, kept, test, out):
    number, held = open_step(kept)
    test, mark = the_mark(read, machine, kept, test)
    was = seen(kept, test, "red")
    if was is None or was.get("step") != number:
        if way_of(held) != "batch":
            sighted(read, machine, kept, held, test, tree(read, machine), "its green was refused, as it was never seen red")
        raise Refused(f"{test} was never seen red in this step: `red {test}` comes first, before the code that passes it")
    if was.get("on") and was["hash"] == content(read, kept, test):
        raise Refused(f"{test} was seen red on the change {was['on']} and green without it, by `resolve`: there is nothing more to record")
    command = one_test(read, kept, test)
    if was["hash"] != content(read, kept, test) or was["command"] != command or was["row"] != mark["row"]:
        raise Refused(f"{test} is no longer the test that was seen red: " + ("its content changed" if was["hash"] != content(read, kept, test) else "the way it is run changed")
                      + f" since {was['at']}. It is seen red again as it stands (`red {test}`): this script runs it on the project as it stood at its first red, "
                      "and no code is taken out")
    if was.get("shown") == HELD:
        print(f"{test} was {HELD} at its red, and its green was recorded with it: nothing more is needed for it.", file=out)
        return 0
    now = tree(read, machine)
    moved = sorted(changed(machine, was["tree"], now))
    if not moved and was.get("shown") != ABLE:         # a journey's red was over code already there: nothing changes before its green
        raise Refused(f"nothing changed since {test} was seen red: a test that passes with nothing changed is not held by the code. The code that passes it is written, then `green`")
    code, said = machine.shell(command, timeout=WAIT)
    if code != 0:
        raise Refused(f"{test} does not pass yet (`{command}`: {last(said)}): the least code that passes it is written, then `green` again")
    how = (" At its red it failed by an error, so it was never seen failing on what it asserts: it is listed at the slice's end for the mutation tool and the readers."
           if was.get("shown") in BY_ERROR else "")
    lines = sorted({key(path, line) for path, held_ in code_lines(read, machine, was["tree"], now)[0].items() for _number, line in held_})
    stamp(kept, was["row"], "green", test=test, hash=was["hash"], step=number, changed=moved, lines=lines)
    register.save(read["register"], kept)
    above = next((path for path, row in standing_red(kept, number) if row == was["row"]), None) if mark["kind"] == "branch" else None
    print(f"green: {test} passes, and is the test seen red.{how} Changed since its red: {', '.join(moved)}. Next: " + (
          "`green` for each other test of the step; then tidy, and the `gate`." if way_of(held) == "batch" else
          f"the next test beneath {above}, or `green {above}` for the row's own test." if above else
          "tidy, with the stack's own checks; then the next criterion, or the `gate` when the step's rows are all held."), file=out)
    return 0


def check_seen(kept, row, number):
    """(the last red, the last green) the stack's check was recorded for a finding in this step, each None where there is none."""
    found = [each for each in (register.row(kept, row) or {"stamps": []})["stamps"] if each.get("kind") == BY_CHECK and each.get("step") == number]
    last_of = lambda what: max((each for each in found if each.get("what") == what), key=lambda each: each.get("n", 0), default=None)    # noqa: E731
    return last_of("red"), last_of("green")


def held_by_check(kept, row, number):
    """Whether the stack's check was seen red for this finding in this step and green after it."""
    red_, green_ = check_seen(kept, row, number)
    return bool(red_ and green_ and green_["n"] > red_["n"])


def a_test_failed(kept, said):
    """Whether what a check printed says a test failed in it, by the register's signs (a failed assertion, a test that failed otherwise)."""
    return any(each.get("value") and re.search(each["value"], said, re.M) for each in signs(kept))


def by_check(read, kept, words, what):
    """(the step's number, its record, the finding, the stack's check command) for `red` or `green` with --check, or the refusal that says what to do."""
    number, held = open_step(kept)
    if len(words) != 1:
        raise Refused(f"`{what} SLICE {CHECKED} FINDING` names one finding, the one the stack's check shows: {what} SLICE {CHECKED} " + (held["rows"][0] if held["rows"] else "FINDING"))
    finding = words[0]
    if way_of(held) != "fix":
        raise Refused(f"step {number} is no fix: the stack's check holds a finding of a fix step alone (`step SLICE N {FIX} FINDING`); a criterion is held by its test")
    if finding not in held["rows"]:
        raise Refused(f"{finding} is no finding step {number} holds (it holds {', '.join(held['rows'])}): `{what} SLICE {CHECKED} FINDING` names one of them")
    command = start.command_of(read, "check")
    if not command:
        raise Refused("the stack names no check command under `## Commands`: that goes back to the stack stage")
    return number, held, finding, command


RED_ROUND = re.compile(r"red-[1-9]\d*")      # a red round of the pull request's check, as `conduct.py red` names its file: red-1, red-2
MEND_ROUND = re.compile(r"mend-[1-9]\d*")    # a check of the end's own that said no before the pull request, as `conduct.py end` names its file: mend-1
BY_HOST, BY_END = "the code host", "the end's check"


def is_mend(finding):
    """Whether a finding is a check of the end's own that said no before the pull request (`mend-N:K`): held by that check, run again by the end after
    the mend's commit, and by no test of its own."""
    return bool(MEND_ROUND.fullmatch(finding.rpartition(":")[0]))


def host_red(read, finding):
    """What the code host's check printed for a red round's finding, kept in the build's folder as `red-R.jsonl` by `conduct.py red`, or what a check of
    the end's own said before the pull request, kept as `mend-N.jsonl` by `conduct.py end`, in a line; '' for any other finding, or where no such file
    is kept."""
    reader, _sep, line = finding.rpartition(":")
    path = read["made"] / f"{reader}.jsonl"
    if not (RED_ROUND.fullmatch(reader) or MEND_ROUND.fullmatch(reader)) or not path.is_file():
        return ""
    try:
        held = [json.loads(each) for each in path.read_text(encoding="utf-8").splitlines() if each.strip()][int(line) - 1]
    except (OSError, ValueError, IndexError):
        return ""
    return f"{held.get('place', '')}: " + " ".join(str(held.get("meets", "")).split())[-300:]


def red_check(read, machine, kept, words, out):
    """A finding of a fix step held by the stack's check itself, where no test runs what the check refuses (a lint line, a type error): the check run from
    the project and seen failing, and recorded as the finding's red. Refused where it passes, and where a test fails inside it (that is fixed with a test)."""
    number, _held, finding, command = by_check(read, kept, words, "red")
    red_, green_ = check_seen(kept, finding, number)
    if red_ and not (green_ and green_["n"] > red_["n"]):
        print(f"{finding} was seen red by `{command}` in this step already ({red_['at']}): the red recorded stands, and nothing was run. Next: the least change that "
              f"mends what it refuses, then `green SLICE {CHECKED} {finding}`.", file=out)
        return 0
    now = tree(read, machine)
    code, said = machine.shell(command, timeout=WAIT)
    host = host_red(read, finding) if code == 0 else ""
    if host and is_mend(finding):       # a check of the end's own said no, on what the stack's check does not run (a journey's frame, a file the branch lacks)
        stamp(kept, finding, "red", kind=BY_CHECK, check=command, step=number, tree=now, said=host, shown=BY_END)
        register.save(read["register"], kept)
        print(f"red: `{command}` passes here, and a check of the end's own said no before the pull request ({host[:200]}): its words are recorded as the red "
              f"of {finding}. Next: the least change that mends what it says (no test or check weakened), then `green SLICE {CHECKED} {finding}`; the end runs "
              "its check again after the commit.", file=out)
        return 0
    if host:            # the one allowance: the pull request's check was red on the code host, on what no run here shows (met on 2026-12-14: a step of the workflow)
        stamp(kept, finding, "red", kind=BY_CHECK, check=command, step=number, tree=now, said=host, shown=BY_HOST)
        register.save(read["register"], kept)
        print(f"red: `{command}` passes here, and the pull request's check failed on the code host ({host[:200]}): the code host's red is recorded as the red of "
              f"{finding}, which no run here can show. Next: the least change that mends what failed there (no test or check weakened: the gate refuses a "
              f"loosening, and what weakens one is said before the pull request is sent again), then `green SLICE {CHECKED} {finding}`; the pull request's "
              "check, watched again, shows whether it is mended.", file=out)
        return 0
    if code == 0:
        raise Refused(f"`{command}` passes as the project stands: there is nothing red to fix, and nothing is recorded. Where the pull request's check is red and "
                      "this one is not, its failing lines name what differs (a setting, a version, a file the commit does not hold); a fault only a test shows "
                      f"is made a test (`kd-fixes: {finding}`)")
    if code in (124, 127):
        raise Refused(f"`{command}` could not be run or gave no answer ({last(said)}): what it waits on is put right, and `red SLICE {CHECKED} {finding}` again")
    if a_test_failed(kept, said):
        raise Refused(f"a test fails inside `{command}` ({first_error(said)}): a failing test is fixed the ordinary way, a test marked `kd-fixes: {finding}` seen `red` "
                      "on the build as it stands (or the criterion's own test corrected and seen `red`), the fix, then `green`. The stack's check holds only "
                      "what it refuses that no test runs: a lint line, a type error, a format")
    stamp(kept, finding, "red", kind=BY_CHECK, check=command, step=number, tree=now, said=last(said), shown=BY_CHECK)
    register.save(read["register"], kept)
    unsure = "" if any(each.get("value") for each in signs(kept)) else (" The register has no sign of a failed test, so a test failing inside the check cannot be "
                                                                         "told from what it printed: where one fails there, it is made a test instead.")
    print(f"red: `{command}` fails as the project stands ({last(said, 120)}): recorded as the red of {finding}, held by the stack's check itself.{unsure} Next: the "
          f"least change that mends what it refuses (no mark, ignore line or tool's setting that loosens it: the gate refuses each), then "
          f"`green SLICE {CHECKED} {finding}`.", file=out)
    return 0


def green_check(read, machine, kept, words, out):
    """The stack's check run again for a finding it was seen red for in this step: it passes, and what changed since its red is recorded."""
    number, _held, finding, command = by_check(read, kept, words, "green")
    red_, green_ = check_seen(kept, finding, number)
    if red_ is None:
        raise Refused(f"{finding} was never seen red by the stack's check in this step: `red SLICE {CHECKED} {finding}` comes first, before the mend")
    if green_ and green_["n"] > red_["n"]:
        print(f"{finding} was seen green by `{command}` already ({green_['at']}): nothing more is needed for it. Next: the `gate`.", file=out)
        return 0
    now = tree(read, machine)
    moved = sorted(changed(machine, red_["tree"], now))
    if not moved:
        raise Refused(f"nothing changed since `{command}` was seen red for {finding}: the least change that mends what it refuses is made, then `green` again")
    code, said = machine.shell(command, timeout=WAIT)
    if code != 0:
        raise Refused(f"`{command}` does not pass yet ({last(said)}): what it refuses is mended, never loosened, then `green SLICE {CHECKED} {finding}` again")
    lines = sorted({key(path, line) for path, held_ in code_lines(read, machine, red_["tree"], now)[0].items() for _number, line in held_})
    stamp(kept, finding, "green", kind=BY_CHECK, check=command, step=number, changed=moved, lines=lines)
    register.save(read["register"], kept)
    print(f"green: `{command}` passes, and {finding} is held by it: seen red, then green. Changed since its red: {', '.join(moved)}. Next: the `gate`.", file=out)
    return 0


def gap(read, machine, kept, row, stage, words, out):
    number, held = open_step(kept)
    names = [each["name"] for each in kept["rows"]]
    if row not in names:
        raise Refused(f"'{row}' is no row of the register: a gap names the criterion it stops, as the register names it: {', '.join(names)}")
    if row not in held["rows"]:
        raise Refused(f"{row} is not held by step {number} (it holds {', '.join(held['rows'])}): a gap is recorded in the step that meets it")
    stage = stage.strip().lower().replace("-", " ")
    if stage not in STAGES:
        raise Refused(f"'{stage}' is no stage of planning: the gap goes to the stage whose it is, one of: {', '.join(STAGES)}")
    if len(words.split()) < 3:
        raise Refused("what is missing is said in a sentence: the rule, the state, the number, the word or what an outside system does that the plan does not say")
    kept_pages = [start.relative(read, path) for path in sorted([*(read["folder"] / "pages").glob("*.txt"), *read["folder"].glob("*_research/*.md")])
                  if path.is_file()] if stage == "research" else []
    asked = held.setdefault(GAP_SHOWN, [])
    if kept_pages and row not in asked:
        # Met in the trial's second round (2026-12-19): a gap for what PayRight answers of a payment it does not know, which a kept page said.
        asked.append(row)
        register.save(read["register"], kept)
        raise Refused(f"what an outside system sends or reads is looked for first in the plan's kept pages and research, {len(kept_pages)} of them: "
                      + ", ".join(kept_pages) + f". Where one says it, it is built from that page; where none does, the same `gap` again records it")
    stamp(kept, row, "gap", step=number, stage=stage, missing=words.strip(), plan=kept["plan"])
    register.save(read["register"], kept)
    print(f"gap: {row} waits on the {stage} stage: {words.strip()}. Nothing is decided here in its place. What the gap does not touch is built, then the `gate`: "
          f"the step is committed without {row} and stops there, and the build goes on once the {stage} stage has settled it and the register is made again.", file=out)
    return 0


# --- the audit -----------------------------------------------------------------------------------------------------------

def comments(path, lines):
    """The numbers (from 0) of the lines that are blank or all comment, and whether this kind of file is one whose comments are known."""
    known = COMMENTS.get(path.rsplit(".", 1)[-1].lower() if "." in path.rsplit("/", 1)[-1] else "")
    starts, pairs = known or ((), ())
    found, closing = set(), None
    for at, line in enumerate(lines):
        bare = line.strip()
        if closing:
            found.add(at)
            closing = None if closing in bare else closing
        elif not bare or (starts and bare.startswith(starts)):
            found.add(at)
        else:
            for opens, closes in pairs:
                if bare.startswith(opens):
                    rest = bare[len(opens):]
                    if closes not in rest:
                        found.add(at)
                        closing = closes
                    elif not rest.split(closes, 1)[1].strip():
                        found.add(at)
                    break
    return found, known is not None


def small_changes(path, line):
    """The small changes one line of code takes: [(the kind, the line changed, or None for the line removed)]. One of each kind at most:
    a comparison or a joining word turned round, a number moved by one, a string emptied; and where the line has none of these, the line removed.
    An equality beside a quoted text is turned as well where the first turned is another (`if paid and kind != "refused":`)."""
    body = line.rstrip("\r\n")
    end, spans = line[len(body):], [found.span() for found in STRING.finditer(body)]
    inside = lambda at: any(first <= at < after for first, after in spans)   # noqa: E731
    cut = len(body)
    for mark in (COMMENTS.get(path.rsplit(".", 1)[-1].lower()) or ((), ()))[0]:
        for found in re.finditer(re.escape(mark), body):
            if not inside(found.start()) and (found.start() == 0 or body[found.start() - 1].isspace()):
                cut = min(cut, found.start())
    found = []
    turn = next((each for each in TURN.finditer(body) if each.end() <= cut and not inside(each.start())), None)
    if turn:
        found.append(("turned", body[:turn.start()] + TURNED[turn.group(0)] + body[turn.end():] + end))
    # A test of a text's value notices its comparison turned: one beside a quoted text is turned too, where the line's first turn is another.
    beside = lambda each: any(after == len(body[:each.start()].rstrip()) or first == len(body) - len(body[each.end():].lstrip())   # noqa: E731
                              for first, after in spans)
    text = next((each for each in EQUALS.finditer(body) if each.end() <= cut and not inside(each.start()) and beside(each)), None)
    if text and text.start() != turn.start():
        found.append(("compared", body[:text.start()] + TURNED[text.group(0)] + body[text.end():] + end))
    count = next((each for each in NUMBER.finditer(body) if each.end() <= cut and not inside(each.start())), None)
    if count:
        whole, _dot, rest = count.group(0).partition(".")
        found.append(("number", body[:count.start()] + str(int(whole) + 1) + _dot + rest + body[count.end():] + end))
    words = next(((first, after) for first, after in spans if after - first > 2 and after <= cut), None)
    if words:
        found.append(("string", body[:words[0] + 1] + body[words[1] - 1:] + end))
    if not found and not NOTHING.match(body[:cut]):
        found.append(("removed", None))
    return found


TYPED = frozenset("ts tsx mts cts".split())          # TypeScript: what its compiler erases before anything runs is read by `types_only`
TYPE_IMPORT = re.compile(r"^\s*import\s+type\b|^\s*export\s+type\s*[{*]|^\s*(import|export)\s*\{\s*(type\s+[\w$]+(\s+as\s+[\w$]+)?\s*,\s*)*type\s+[\w$]+(\s+as\s+[\w$]+)?\s*,?\s*\}\s*from\b")
TYPE_DECLARED = re.compile(r"^\s*(export\s+)?(default\s+)?(declare\s+)?(interface\s+[\w$]+|type\s+[\w$]+\s*(<[^=]*>)?\s*=)")
TYPE_GOES_ON = re.compile(r"^\s*(\||&|\?|:|=>|\.|>|\}|\]|\))")


def types_only(path, lines):
    """The numbers (from 0) of a file's lines that are types alone, erased before anything runs: in TypeScript, an `import type`/`export type` line (or
    one whose every name is marked `type`), and the lines of an `interface` or a `type` alias, from its own line to its end (the brace that closes
    its body at depth 0, or for an alias without one, the line its expression ends on: a `;`, or the next line beginning no continuation). A change
    to one can alter what the stack's type check says, never what a test sees: no run can notice it, and the audit leaves it alone. A file of
    declarations only (`.d.ts`) is types throughout. Any other language: none (its static declarations are compiled, and a change that breaks the
    compile is noticed by every run; or they run, as Python's classes do)."""
    ending = path.rsplit(".", 1)[-1].lower() if "." in path.rsplit("/", 1)[-1] else ""
    if ending not in TYPED:
        return set()
    if path.endswith(".d.ts"):
        return set(range(len(lines)))
    found, at = set(), 0
    while at < len(lines):
        line = without_comment(path, lines[at])
        if TYPE_IMPORT.match(line):
            found.add(at)
            depth = line.count("{") - line.count("}")
            while depth > 0 and at + 1 < len(lines):        # an import of types over several lines
                at += 1
                found.add(at)
                depth += lines[at].count("{") - lines[at].count("}")
        elif TYPE_DECLARED.match(line):
            interface, depth, opened = "interface" in line.split("=")[0].split(), 0, False
            while at < len(lines):
                text = without_comment(path, STRING.sub('""', lines[at])).rstrip()
                depth += sum(text.count(each) for each in "{([") - sum(text.count(each) for each in "})]")
                opened = opened or "{" in text
                found.add(at)
                rest = next((each for each in lines[at + 1:] if each.strip()), "")
                if depth <= 0 and (text.endswith(";") or (opened if interface else not text.endswith(("=", "|", "&", "=>", ",", "<", "?", ":"))
                                                          and not TYPE_GOES_ON.match(rest))):
                    break
                at += 1
        at += 1
    return found


def changes(read, machine, base, now, typed=None):
    """Every small change to a line the step added: ([{id, path, line, was, becomes, kind, key}], {a file left alone: why}, the kinds of file whose
    comments are not known). An id is made of the file, the line's own words, which of the same lines it is and the kind of change:
    it stays when a line above is added or deleted. Where `typed` is a list, a line that is types alone (`types_only`) is made no change of, and
    added to it as (path, its number)."""
    lines_of, left = code_lines(read, machine, base, now)
    found, unknown = [], set()
    for path, held in sorted(lines_of.items()):
        whole = lines_in(text_of(read, path))
        quiet, known = comments(path, whole)
        erased = types_only(path, whole) if typed is not None else set()
        times = {}
        for number, line in held:
            if number - 1 in quiet:
                continue
            if not known:
                unknown.add(path.rsplit(".", 1)[-1] if "." in path else path)
            nth = times[line.strip()] = times.get(line.strip(), 0) + 1
            if number - 1 in erased:
                typed.append((path, number))
                continue
            for kind, becomes in small_changes(path, line):
                name = "c" + hashlib.sha1(f"{path}\x1f{line.strip()}\x1f{nth}\x1f{kind}".encode("utf-8")).hexdigest()[:8]
                found.append({"id": name, "path": path, "line": number, "was": line.strip(), "becomes": None if becomes is None else becomes.strip(), "kind": kind,
                              "key": key(path, line), "text": "".join(whole[:number - 1] + ([becomes] if becomes is not None else []) + whole[number:])})
    return found, left, sorted(unknown)


def rows_of(kept, number):
    """{a line's key: the row it sits under}: the row of the first test that went from red to green as the line was added. The first, and not the last:
    a test seen red a second time (its code taken out by hand and put back) is then given every line of the step, and takes none from the row that had it.
    A green carried over a red this script made again keeps the place of the first, by its `order`.

    A green's lines are every line added between its test's red and its green, whatever they were written for. So a line ties to no row, rather than
    to a wrong one, where it is not one row's alone: where the green of another row holds it too and that row's test was seen red before the first
    green (two rows' tests were red at once while it was written); or where a test of another row, written after its code in this step (`held
    already`, and failing on the project as the step found it, or not tried there), was seen red after the first green's test was, so that its code
    may have been written meanwhile. Such a line is tried as one under no criterion is. A row's code taken out by hand and written again under a
    later row's red stays with the first row: the later red came after the first green. Met in a real build (2026-12-16): one row's test, red at the
    step's beginning and green after the step's whole code, held every line of the step; its test covered only the settings, and noticed none of 107
    changes."""
    began, written, holding = {}, [], collections.defaultdict(list)
    for row in kept["rows"]:
        for each in row["stamps"]:
            if each.get("what") == "red" and each.get("step") == number and each.get("test"):
                began[each["test"]] = min(began.get(each["test"], each["n"]), each["n"])
                if each.get("shown") == HELD and each.get("without") != "passes":
                    written.append((each["n"], row["name"]))
    for row in kept["rows"]:
        for each in row["stamps"]:
            if each.get("what") == "green" and each.get("step") == number:
                place = each.get("order", each["n"])
                for line in each.get("lines", []):
                    holding[line].append((place, began.get(each.get("test"), place), row["name"]))
    found = {}
    for line, held in holding.items():
        place, first, name = min(held)
        if not any(other != name and since < place for _place, since, other in held) and not any(other != name and n > first for n, other in written):
            found[line] = name
    return found


def audit_file(read, number):
    """The audit's record of a step, in the build's folder: its changes, its runs, and its findings."""
    return read["made"] / AUDITS.format(number=number)


def audited(read, number, commit):
    """The audit's record of this step at this commit, or an empty one."""
    path = audit_file(read, number)
    try:
        held = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except (OSError, ValueError):
        held = {}
    if held.get("audit") != FORM or held.get("step") != number or held.get("commit") != commit or not isinstance(held.get("changes"), dict):
        held = {"audit": FORM, "step": number, "commit": commit, "runs": 0, "seconds": 0.0, "tie runs": 0, "tie seconds": 0.0, "changes": {}, "findings": []}
    return held


def findings(record):
    """Each change no test noticed and no one has resolved: what it is, where, and the row it sits under."""
    return [{"id": name, "file": each["path"], "line": each["line"], "change": f"`{each['was']}` " + ("removed" if each["becomes"] is None else f"becomes `{each['becomes']}`"), "row": each["row"]}
            for name, each in record["changes"].items() if each.get("there") and not each["noticed"] and not each["resolved"]]


def keep_audit(read, record):
    record["findings"] = findings(record)
    path = audit_file(read, record["step"])
    beside = path.with_name(path.name + ".writing")
    beside.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    os.replace(beside, path)


def arrow(change):
    return f"{change['id']} {change['path']}:{change['line']} `{change['was']}` " + ("removed" if change["becomes"] is None else f"becomes `{change['becomes']}`")


@contextlib.contextmanager
def laid(read, machine, commit, install=True):
    """A committed step laid out alone in a new folder, the stack's install run there: a `read` of that folder, whose files the audit changes and puts
    back, and the project and its build's folder left untouched. What a change keeps aside while it is made is kept in the new folder too. With
    `install` false the install is the caller's (`installed`), so that several copies install side by side."""
    install = start.command_of(read, "install")
    with tempfile.TemporaryDirectory(prefix="kd-audit-") as folder:
        copy, aside = pathlib.Path(folder).resolve() / "copy", pathlib.Path(folder).resolve() / "aside"
        aside.mkdir()
        code, said = machine.git("worktree", "add", "--detach", str(copy), commit)
        if code != 0:
            raise Refused(f"the step's commit could not be laid out in a folder of its own ({last(said)}): it is put right in the build's worktree, and the audit run again")
        try:
            if install:
                installed(read, machine, copy)
            yield {**read, "project": copy, "planning": copy / start.relative(read, read["planning"]), "made": aside}
        finally:
            machine.git("worktree", "remove", "--force", str(copy))
            machine.git("worktree", "prune")


def installed(read, machine, copy):
    """The stack's install run in a laid-out copy; refused where it fails."""
    install = start.command_of(read, "install")
    if install:
        environ = machine.environ
        machine.environ = {**environ, NO_BROWSER: "1"}      # a copy's install never fetches the journey tool's browser: it is in the user's cache already
        try:
            code, said = machine.shell(install, at=copy)
        finally:
            machine.environ = environ
        if code != 0:
            raise Refused(f"`{install}` fails in a copy of the step's commit ({last(said)}): the step is not as its gate found it")


def trace_tests(made):
    """{a row: [its test files]} of a principles build's trace (`principles.py`: `building/SLICE-NAME/trace.json`, the builder's), each test a file or a
    file and a test's name after `::`, as files; {} where there is none."""
    try:
        rows = json.loads((pathlib.Path(made) / "trace.json").read_text(encoding="utf-8")).get("rows") or {}
    except (OSError, ValueError, AttributeError):
        return {}
    return {row: list(dict.fromkeys(str(each).split("::")[0] for each in tests)) for row, tests in rows.items() if isinstance(tests, list)}


def tests_of(kept, held, number, made=None):
    """The step's own tests that were seen red, in the order of its rows, a criterion's before its branches: [(the row, the test)]. A fix step's are each
    finding's reproduction, then each criterion's test it corrected (whose row the fix does not hold). A principles step's are its trace's."""
    if way_of(held) == "principles" and made is not None:
        traced = trace_tests(made)
        return [(row, test) for row in held["rows"] for test in traced.get(row, [])]
    found, fix = {}, way_of(held) == "fix"
    for row in kept["rows"]:
        for each in row["stamps"]:
            if each.get("what") == "red" and each.get("step") == number and (row["name"] in held["rows"] or fix) and each.get("test"):
                found.setdefault(each["test"], (row["name"], each.get("kind") not in OWN))
    order = lambda row: held["rows"].index(row) if row in held["rows"] else len(held["rows"])     # noqa: E731
    return [(row, test) for test, (row, _branch) in sorted(found.items(), key=lambda each: (order(each[1][0]), each[1][1], each[0]))]


WORKERS = "KD_AUDIT_WORKERS"     # how many changes the audit tries at once, where commands can be kept apart: 1 tries them one at a time, as before
MOST_WORKERS, LEFT_FREE = 8, 2     # by default the machine's processors less two, at most eight and at least one


def workers_wanted(environ=None):
    """How many changes the audit may try at once: `KD_AUDIT_WORKERS` where it is a whole number of one or more, else the machine's processors less
    two, at most eight, at least one."""
    given = (os.environ if environ is None else environ).get(WORKERS, "").strip()
    if given.isdigit() and int(given) >= 1:
        return int(given)
    return max(1, min(MOST_WORKERS, (os.cpu_count() or 1) - LEFT_FREE))


class Slots:
    """How many of the audit's workers may try a change at once: all of them, or fewer (`lend`) while a builder session runs beside the audit and runs
    the tests too. `stop` set, no worker takes another change: the one it is trying is finished and recorded, and the audit run again picks up there."""

    def __init__(self, most=None):
        self.most = workers_wanted() if most is None else max(1, most)
        self.limit, self.busy, self.held, self.lent = self.most, 0, threading.Condition(), False
        self.stop = threading.Event()
        self.unkept = threading.Event()      # set where an audit's runs could not be kept apart: the conductor then starts no session beside an audit

    def lend(self, lent):
        """Three quarters of the workers (at least one) while `lent`, all of them otherwise. A builder session spends most of its time waiting on its
        model, not on the processor: one worker in four is lent to the tests it runs now and then (it was half, until the owner's first build)."""
        with self.held:
            self.lent = lent
            self.limit = max(1, self.most * 3 // 4) if lent else self.most
            self.held.notify_all()

    def unlent(self):
        """Wait while a session runs beside the audit: what is not kept apart runs with no session beside it."""
        with self.held:
            while self.lent:
                self.held.wait()

    def take(self):
        with self.held:
            while self.busy >= self.limit:
                self.held.wait()
            self.busy += 1

    def try_take(self):
        """A slot taken where one is free now, else none, and no wait: what a worker that holds one already borrows for a second run of its change."""
        with self.held:
            if self.busy >= self.limit:
                return False
            self.busy += 1
            return True

    def give(self):
        with self.held:
            self.busy -= 1
            self.held.notify_all()


_APART = []


def isolation(environ):
    """(a function that runs a command kept apart, or None; why not): each command in a network namespace of its own (`apart.py`), so that copies
    of the product started at once, each at the register's address, never meet. Asked of the machine once, and kept."""
    if not _APART:
        apart = start._load("apart", _HERE / "apart.py")
        can, why = apart.probe(environ)
        _APART.extend([apart.run if can else None, why])
    run = _APART[0]
    if run is None:
        return None, _APART[1]

    def kept_apart(command, timeout, at, more=None):
        code, said = run(command, timeout, at, {**environ, **(more or {})})
        return code, start.quiet(said)
    return kept_apart, ""


def on_a_change(clean):
    """Seconds any run of the tests is given on a change, all of them or one alone, where all of them take `clean` with nothing changed: one test cannot
    honestly need more than four times what all of them take. Met in a real build: a changed line that loops for ever cost `WAIT` for each tied
    test in turn."""
    return max(30, int(clean * 4) + 10)


class Trial:
    """What every change of one audit is tried with: `run` (kept apart or not, `apart_kept`), the record's `kept` register, `alone` (the step's own
    tests, [(row, test, command)]), `apart` (the batch way or a fix: every change against the step's own tests), `proven` (the sign of a failed
    assertion), `clean` (the seconds all the tests take with nothing changed), `command` (all the tests), `slots`, `found` (the map of which test file
    runs which line, or None) and `files` (every test file and its `test-one`, the fastest first, run one by one in place of all the tests together,
    or None where all the tests run as the stack's command)."""

    def __init__(self, **given):
        self.__dict__.update(given)


def change_tried(trial, there, each, row, together=True):
    """One change made to one laid-out copy, and put back: (its entry in the record, the runs it took, whether a run ran past its time).

    Where the map holds its file: only the test files that ran its line (or the statement before it, then the rest of its file's, or its whole
    file's: `covered_by`) on the step's commit, the fastest first, until one fails, which noticed it (`covered by ...`). A change no unit test runs
    by the map (`run by none`, `not in the map`) is never handed here: the audit counts it apart. With no map (`no map`): the tests tied to its line
    alone first, then all the tests, where none of those fails on it; all the tests are each test file alone (`files`: the unit test files, where
    the slice has integration tests), the fastest first, until one fails, side by side and kept apart where that can be done, and else the stack's
    command whole.
    `together`: side by side where runs are kept apart; a change run again alone, after a run past its time beside others, is run one file at a time,
    and a run past its time is then a failure, as all the tests' is."""
    counts, timeout, began_change = {"tie runs": 0, "tie seconds": 0.0, "runs": 0, "seconds": 0.0}, on_a_change(trial.clean), time.monotonic()
    together = together and trial.apart_kept
    tried, covering = covered_by(trial.found, each) if trial.found else (NO_MAP, None)
    by, late, whole = "", False, 0
    with Altered(there, each["path"], each["text"]):
        if covering is not None:
            by, late = first_failing(trial, there, *likely_first(trial, each["path"], covering), counts, together)
            row = trial.found["rows"].get(by) or row          # the row of the test file that noticed it, where it carries a mark
        else:
            began = time.monotonic()
            # A test run alone notices a change where it fails on it on what it asserts (with the sign of a failed assertion where one is proven, and at
            # all where the runner has none): a change that only stops the product starting is left to all the tests. The batch way: a change sits under
            # the first row of the step whose own test notices it.
            for name, test, line in [one for one in trial.alone if trial.apart or one[0] == row]:
                code, said = trial.run(line, timeout, there["project"])
                counts["tie runs"] += 1
                late = late or code == 124
                if code not in (0, 124, 127) and (not trial.proven or asserted(trial.kept, said)):
                    row, by = name, test
                    break
            counts["tie seconds"] += time.monotonic() - began
            if not by and trial.files:
                by, ran_late = first_failing(trial, there, *likely_first(trial, each["path"], trial.files), counts, together)
                late = late or ran_late
            elif not by:
                began = time.monotonic()
                whole, _said = trial.run(trial.command, timeout, there["project"])
                counts["runs"], counts["seconds"] = 1, time.monotonic() - began
                late = late or whole == 124
    entry = {**{name: each[name] for name in ("path", "line", "was", "becomes", "kind", "key")}, "row": row, "noticed": bool(by) or whole != 0, "there": True,
             "resolved": None, "by": by, "tried": tried, "files run": counts["tie runs"] + counts["runs"],
             "worker seconds": round(counts["tie seconds"] + counts["seconds"], 1), "clock seconds": round(time.monotonic() - began_change, 1)}
    return entry, counts, late


def likely_first(trial, path, tests):
    """(the tests in the order they are tried, how many come first and one at a time): first the test files that noticed earlier changes of the same
    source file, the most notices first (`trial.noticers`, kept from the record, so a resumed audit keeps it), each run alone, one after another; then
    the rest in their order (the fastest first), side by side. Most changes of one file are caught by the same one or two test files, so a change
    noticed usually costs one run; a change no test notices runs every one, as it must. The order changes which file is named, never whether one is."""
    seen = trial.noticers.get(path) or {}
    ahead = sorted((each for each in tests if seen.get(each[0])), key=lambda each: -seen[each[0]])
    return ahead + [each for each in tests if not seen.get(each[0])], len(ahead)


def first_failing(trial, there, tests, ahead, counts, together):
    """(the first of `tests`, [(test, command)] in their order, that fails on the change, or ''; whether a run before it ran past its time beside
    others). The first `ahead` one at a time; the rest side by side where `together`, each kept apart and given a temporary folder of its own; none
    begun after one failed. Each run counted as a run of one test alone, its own seconds added (side by side, the seconds counted are more than the
    minutes it took)."""
    fails = lambda code: code != 0 and (code != 124 or not together)       # noqa: E731
    more = (lambda index: {"TMPDIR": own_folder(there, f"tmp-{index}")}) if together else None
    lines, timeout = [line for _test, line in tests], on_a_change(trial.clean)
    results = in_turn(trial.run, lines[:ahead], there["project"], trial.slots, timeout, fails, True, False, more)
    if not any(result is not None and fails(result[0]) for result in results):
        later = (lambda index: more(ahead + index)) if more else None
        results += in_turn(trial.run, lines[ahead:], there["project"], trial.slots, timeout, fails, True, together, later)
    results += [None] * (len(lines) - len(results))
    for result in results:
        if result is not None:
            counts["tie runs"] += 1
            counts["tie seconds"] += result[2]
    first = next((at for at, result in enumerate(results) if result is not None and fails(result[0])), len(results))
    late = together and any(result is not None and result[0] == 124 for result in results[:first])
    return (tests[first][0] if first < len(results) else ""), late


def own_folder(there, name):
    """A folder of the laid-out copy's own, outside its project, made where it is not there: a run's temporary files, or its coverage."""
    folder = pathlib.Path(there["made"]) / "runs" / name
    folder.mkdir(parents=True, exist_ok=True)
    return folder.as_posix()


def in_turn(run, lines, at, slots, timeout, fails=None, held=False, together=True, more=None):
    """Shell lines run in the folder `at`, in their order: [(how it ended, what it said, its seconds), or None for one not run].

    `together`: as many at once as `slots` lets, each kept apart by `run`; else one after another on this thread. `held`: the caller holds a slot
    already, which serves one run at a time; any other is borrowed only where a slot is free now (`try_take`), so that no worker waits on
    another's. Without `held`, a run is begun only where a slot is free, and none is begun once `slots.stop` is set. `fails`: none is begun after a
    run it says failed, and every run begun is let end, so the first that fails in the order given is the same whatever ended first. `more(index)`:
    what else that run's environment is handed (where runs are kept apart)."""
    results, errors = [None] * len(lines), []
    given = lambda index: {"more": more(index)} if more else {}      # noqa: E731
    if not together:
        for index, line in enumerate(lines):
            if not held and slots.stop.is_set():
                break
            began = time.monotonic()
            code, said = run(line, timeout, at, **given(index))
            results[index] = (code, said, time.monotonic() - began)
            if fails and fails(code):
                break
        return results
    state, own, failed, threads = threading.Condition(), [held], [False], []

    def one(index, lent):
        began, result = time.monotonic(), None
        try:
            code, said = run(lines[index], timeout, at, **given(index))
            result = (code, said, time.monotonic() - began)
        except BaseException as error:     # noqa: BLE001 - raised again on the calling thread
            errors.append(error)
        finally:
            if lent:
                slots.give()
            with state:
                results[index] = result
                own[0] = own[0] or not lent
                failed[0] = failed[0] or result is None or bool(fails and fails(result[0]))
                state.notify_all()
    for index in range(len(lines)):
        lent = None
        with state:
            while lent is None and not failed[0] and not (not held and slots.stop.is_set()):
                if own[0]:
                    own[0], lent = False, False
                elif slots.try_take():
                    lent = True
                else:
                    state.wait(0.2)
        if lent is None:
            break
        thread = threading.Thread(target=one, args=(index, lent), daemon=True)
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
    if errors:
        raise errors[0]
    return results


# --- the map of which test file runs which line --------------------------------------------------------------------------------

def covered_entry(read, kept):
    """(the register's `test-one-covered`, '') or ('', why the audit makes no map with it)."""
    value, whole = kept["entries"].get(COVERED, {}).get("value", "").strip(), start.command_of(read, "test") or ""
    if start.NO_COVERAGE.match(value):
        return "", f"the stack has no coverage tool, as the register's `{COVERED}` says ({start.NO_COVERAGE.match(value).group(1).strip()})"
    if not value:
        return "", (f"the register has no `{COVERED}` (the stack's own command for one test file with line coverage written as an lcov file, with {{file}} "
                    f"and {{out}}, written with `start.py set SLICE {COVERED} \"...\"`)")
    if OUT not in value or not any(place in value for place in PLACES) or not start.same_runner(read, value, whole):
        return "", (f"the register's `{COVERED}` ('{value}') is not the stack's own test command (`{whole}`) with {{file}} where the file goes and {{out}} "
                    "where the lcov is written")
    return value, ""


def among_tests_at(machine, there, commit, tests=True):
    """Every file of code among the tests that the commit holds and the laid-out copy `there` has: test files and helpers alike. With `tests`
    false, every file of the product's code instead."""
    code, said = machine.git("ls-tree", "-r", "-z", "--name-only", commit)
    if code != 0:
        return []
    return [path for path in sorted(filter(None, said.split("\0")))
            if among_tests(path) == tests and not no_code(there, path) and (pathlib.Path(there["project"]) / path).is_file()]


def test_files(read, machine, kept, there, commit):
    """{each test file the step's commit holds: the row its mark names, or ''}, by path: a file among the tests that names itself a test or carries a
    mark, as the gate finds them; no helper, nothing the plan's, no settings, data or prose."""
    names, found = [row["name"] for row in kept["rows"]], {}
    for path in among_tests_at(machine, there, commit):
        held = [mark for mark in marks(text_of(there, path) or "", names) if mark["kind"] != "fake"]
        if held or named_test(path):
            found[path] = (held[0]["row"] or "") if len(held) == 1 else ""
    return found


# --- unit tests and integration tests (`DECISIONS.md`, 140) ---------------------------------------------------------------------

# A library that drives a browser, by its name, in the usual languages: a test that names one drives pages, whatever the register's helper is. A pattern,
# and said to be one.
DRIVERS = re.compile(r"\b(?:playwright|puppeteer|selenium|webdriver(?:io)?|cypress|chromedp|capybara|splinter|nightwatch|testcafe)\b", re.I)
# A line that loads another file, in the usual languages: Python's `import` and `from ... import`, JavaScript's `import`, `export ... from`, a
# `from '...'` that ends an import of many lines, `require(...)` and `import(...)`, and `use`, `#include`, `using` and `require_relative`.
LOADING = re.compile(r"^\s*(?:import\b|from\s+\S+\s+import\b|export\b.*\bfrom\b|use\s|#\s*include\b|using\s|require(?:_relative)?\b)|"
                     r"\bfrom\s*[\"']|\brequire(?:_relative)?\s*\(|\bimport\s*\(")
ENTRY_READ = re.compile(r"[\"'](?:start|address|load)[\"']|\.(?:start|address|load)\b|\{[^}]*\b(?:start|address|load)\b[^}]*\}")    # an entry read by its name
# What opens a port and answers on it, in the usual languages: a server made or told to listen. A pattern, and said to be one.
OPENS = re.compile(r"\bcreateServer\s*\(|\.listen\s*\(|\blisten\s*\(|\b(?:Threading)?HTTPServer\s*\(|\bserve_forever\b|\bsocketserver\b|"
                   r"\bListenAndServe\b|\bnet\.Listen\b|\bTcpListener\b|\buvicorn\.run\b|\bapp\.run\s*\(|\bBun\.serve\b|\bDeno\.serve\b")
RUNNERS = re.compile(r"(?:npm|pnpm|yarn|bun)$")
# What talks to a server over HTTP, and what starts a program of its own, in the usual languages: patterns, and said to be ones.
TALKS = re.compile(r"\bfetch\s*\(|\bhttps?\.(?:request|get)\s*\(|\bsupertest\b|\baxios\b|\burlopen\s*\(|\brequests\.\w+\s*\(|\bHTTPConnection\b|"
                   r"\bhttpx\b|\bhttp\.Get\b|\bHttpClient\b|\bNet::HTTP\b")
SPAWNS = re.compile(r"\b(?:spawn|spawnSync|exec|execFile|fork)\s*\(|\bPopen\s*\(|\bsubprocess\.\w+\s*\(|\bexec\.Command\b|\bProcessBuilder\b")
ENDINGS = re.compile(r"\.(?:py|[cm]?[jt]sx?|rb|go|rs|java|kt|cs|php|ex|exs|h|hpp)$")


def drives(kept, path, text):
    """Why one file among the tests drives the running product by its own words, or '': it is the register's helper that drives pages; it names a
    library that drives a browser; it reads the register's `start`, `address` or `load` from the entries the commits hold (`.kd/entries.json`), as a
    test that starts the product does; or it names the command that loads the product's data. Not the address's value: a unit test of a check of
    addresses holds it as data (met in the owner's real build)."""
    if path in ((kept.get("helper") or {}).get("laid") or []):
        return "the register's helper that drives pages"
    hit = DRIVERS.search(text)
    if hit:
        return f"it names {hit.group(0)}, which drives a browser"
    if start.ENTRIES.rsplit("/", 1)[-1] in text and ENTRY_READ.search(text):
        return f"it reads the register's `start`, `address` or `load` from {start.ENTRIES}"
    value = (((kept.get("entries") or {}).get("load") or {}).get("value") or "").strip()
    if len(value) >= 6 and value in text:
        return f"it names the register's `load` ({value})"
    return ""


def loaded_names(path, line):
    """The files a line that loads others names, each as a path from the project's folder without its ending where it can be told (a relative path
    taken from the file's own folder, a dotted module written with slashes, and each name a Python `from` takes from its module), else as written."""
    folder, names = posixpath.dirname(path), set()
    for quoted in re.findall(r"[\"']([^\"'\s]+)[\"']", line):
        names.add(posixpath.normpath(posixpath.join(folder, quoted)) if quoted.startswith(".") else quoted)
    hit = re.match(r"\s*from\s+(\.*)([\w.]*)\s+import\s+(.+)", line)
    if hit:
        root = folder
        for _up in range(max(0, len(hit.group(1)) - 1)):
            root = posixpath.dirname(root)
        module = (posixpath.join(root, hit.group(2).replace(".", "/")) if hit.group(1) else hit.group(2).replace(".", "/")).strip("/")
        names |= {module, *(posixpath.join(module, each) for each in re.findall(r"\w+", hit.group(3).split("#")[0]) if each != "as")}
    hit = re.match(r"\s*import\s+([\w.]+(?:\s*,\s*[\w.]+)*)", line)
    if hit:
        names |= {each.strip().replace(".", "/") for each in hit.group(1).split(",")}
    return {ENDINGS.sub("", name) for name in names if name and name != "."}


def loads(path, text, other):
    """Whether a file loads another among the tests, by a line that loads (`LOADING`) naming it: its path without its ending, or the end of it."""
    target = ENDINGS.sub("", other)
    for line in text.splitlines():
        if LOADING.search(line) and any(name == target or target.endswith("/" + name) or name.endswith("/" + target) for name in loaded_names(path, line)):
            return True
    return False


def start_file(there, kept, product):
    """The file of the product the register's `start` runs, or '': a word of the command that is a file of `product` (`node local/serve.ts`), a
    module run by `-m` (`python -m playhouse`: its `__main__`), or, for a package runner's script (`pnpm start`, `npm run serve`), the same read in
    that script of `package.json`. Read as text; nothing is run."""
    words = shlex.split(((kept.get("entries") or {}).get("start") or {}).get("value", ""), posix=True) if kept else []
    for _again in range(2):
        for at, word in enumerate(words):
            name = posixpath.normpath(word.lstrip("./") if word.startswith("./") else word)
            if name in product:
                return name
            if at and words[at - 1] == "-m":
                found = next((each for each in (f"{word.replace('.', '/')}/__main__.py", f"{word.replace('.', '/')}.py") if each in product), "")
                if found:
                    return found
        runner = next((at for at, word in enumerate(words) if RUNNERS.match(posixpath.basename(word))), None)
        if runner is None or runner + 1 >= len(words):
            return ""
        script = words[runner + 2] if words[runner + 1] == "run" and runner + 2 < len(words) else words[runner + 1]
        try:
            manifest = json.loads((pathlib.Path(there["project"]) / "package.json").read_text(encoding="utf-8"))
            words = shlex.split((manifest.get("scripts") or {}).get(script, ""), posix=True)
        except (OSError, ValueError):
            return ""
    return ""


def wiring(there, kept, product):
    """(the file the register's `start` runs, {each file of the product it loads that no other file of the product loads: whether it opens a port}):
    what starts the product, apart from its logic. The start file of the owner's real build loads `local/listen.ts` (Node's server, which opens the
    port) and `src/start.ts` (which makes the product of its parts); the product's own modules load neither. A module other parts of the product
    load too (its words, its logic) is no wiring, nor one that opens no port and loads no other part (the playhouse's client of the provider):
    a test that loads it is a unit test."""
    texts = {path: text_of(there, path) or "" for path in product}
    begun = start_file(there, kept, set(product))
    if not begun:
        return "", {}
    loaded_by = {path: [other for other in product if other != path and loads(path, texts[path], other)] for path in product}
    wired = {each: bool(OPENS.search(texts[each])) for each in loaded_by[begun] if not any(each in loaded_by[path] for path in product if path not in (begun, each))}

    def reaches(first):
        seen, todo = set(), [first]
        while todo:
            for other in loaded_by[todo.pop()]:
                if other not in seen:
                    seen.add(other)
                    todo.append(other)
        return seen
    # A module the start file alone loads makes the product whole only where it reaches every other part the start file loads but what opens the port:
    # a composition root (the owner's `src/start.ts`). One the serving module alone happens to load (a page, a route, the words) is a part, and a test
    # that calls it is a unit test (met in the four arms' first pass, 2026-12-19: `src/pages.js`, `src/routes.js` and `src/news.js`, loaded only by
    # `src/server.js`, made their direct tests integration tests, and about 160 of 609 lines were counted as reached only by the product whole).
    others = {each for each in loaded_by[begun] if not wired.get(each)}
    return begun, {each: opens for each, opens in wired.items() if opens or (loaded_by[each] and (others - {each}) <= reaches(each))}


JS_IMPORT = re.compile(r"^[ \t]*import\s+(type\s+)?([^'\";]*?)\s+from\s+['\"]([^'\"]+)['\"]", re.M)
JS_WHOLE = re.compile(r"^[ \t]*import\s+['\"]([^'\"]+)['\"]|\brequire(?:_relative)?\s*\(?\s*['\"]([^'\"]+)['\"]|\bimport\s*\(\s*['\"]([^'\"]+)['\"]|"
                      r"^[ \t]*export\s+[^'\";]*?\s+from\s+['\"]([^'\"]+)['\"]", re.M)
PY_FROM = re.compile(r"^[ \t]*from\s+(\.*[\w.]*)\s+import\s+(\([^)]*\)|[^\n#]+)", re.M)
PY_IMPORT = re.compile(r"^[ \t]*import\s+([\w.]+(?:\s+as\s+\w+)?(?:\s*,\s*[\w.]+(?:\s+as\s+\w+)?)*)\s*$", re.M)
DEFINES = re.compile(r"(?:export\s+)?(?:default\s+)?(?:declare\s+)?(?:async\s+)?(?:function\*?\s+|class\s+|const\s+|let\s+|var\s+|def\s+|enum\s+)(\w+)|"
                     r"(?:export\s+)?(?:type|interface)\s+(\w+)|(\w+)\s*(?::[^=\n]*)?=(?!=)")


def file_of(path, spec, files):
    """The file of `files` a load from `path` names (`./support/app`, `tests.support`, `.support`, `../local/listen.ts`), or None."""
    if re.fullmatch(r"\.+[\w.]*", spec):          # Python's relative module
        names = {name for name in loaded_names(path, f"from {spec} import _") if not name.endswith("/_")}
    else:
        names = loaded_names(path, f"import '{spec}'") | (loaded_names(path, f"import {spec}") if re.fullmatch(r"[\w.]+", spec) else set())
    for name in names:
        found = next((each for each in files if ENDINGS.sub("", each) in (name, name + "/__init__")
                      or ENDINGS.sub("", each).endswith("/" + name) or (name.endswith("/" + ENDINGS.sub("", each)))), None)
        if found:
            return found
    return None


def uses_of(path, text, files):
    """[(a file of `files` this one loads, the names it takes from it, or None where it takes the whole)], read as text: JavaScript's and
    TypeScript's `import`s (a `type` import left out: it is erased before anything runs), `require` and `export ... from`, and Python's `import`
    and `from ... import` (a name that is a module of its own is that module whole)."""
    found = []
    for typed, clause, spec in JS_IMPORT.findall(text):
        other = file_of(path, spec, files)
        if other is None or typed:
            continue
        braces = re.search(r"\{([^}]*)\}", clause)
        names = {each.split(" as ")[-1].strip() for each in (braces.group(1).split(",") if braces else []) if each.strip() and not each.strip().startswith("type ")}
        found.append((other, None if not braces or re.search(r"\*\s+as|^\s*\w+\s*,", clause) else names))
    for groups in JS_WHOLE.findall(text):
        other = file_of(path, next(each for each in groups if each), files)
        if other is not None:
            found.append((other, None))
    for base, names in PY_FROM.findall(text):
        taken = [each.split(" as ")[-1].strip() for each in names.strip("() \n").replace("\n", " ").split(",") if each.strip()]
        whole = {name: file_of(path, (base + "." + name) if base.strip(".") else base + name, files) for name in taken}
        found += [(other, None) for other in whole.values() if other]
        other = file_of(path, base, files) if base.strip(".") else None
        if other is not None and any(not whole[name] for name in taken):
            found.append((other, {name for name in taken if not whole[name]}))
    for listed in PY_IMPORT.findall(text):
        for each in listed.split(","):
            other = file_of(path, each.split(" as ")[0].strip(), files)
            if other is not None:
                found.append((other, None))
    return found


def unloaded(text):
    """A file's text without its loads: what is left is what it does."""
    text = JS_IMPORT.sub("", text)
    return "\n".join(line for line in text.splitlines() if not LOADING.search(line) and not PY_FROM.match(line))


def definitions(text):
    """{a name defined at a file's top level: the lines of its definition}, and '' for the rest of its top level (what runs when it is loaded; a
    test file's tests): read as text, a definition running from its own line to the next line at the margin that is no closing bracket."""
    found, name = {"": []}, ""
    for line in unloaded(text).splitlines():
        hit = DEFINES.match(line) if line[:1].strip() else None
        if hit:
            name = hit.group(1) or hit.group(3) or "\0" + hit.group(2)
            found[name] = []
        elif line[:1].strip() and line[:1] not in "})]":
            name = ""
        found.setdefault(name, []).append(line)
    return {each: "\n".join(lines) for each, lines in found.items()}


def integration_tests(read, machine, kept, there, commit, tests):
    """{each of `tests` that drives the running product: why}, the integration tests; every other test file is a unit test.

    A file among the tests starts or drives the product as a whole where its own words do (`drives`: the register's helper that drives pages, a
    library that drives a browser, the entries' `start`, `address` or `load` read, the command that loads the product's data named). Else, a
    definition at its top level (a function, a class, a constant) does where it names the file the register's `start` runs (`start_file`); uses
    what that file serves the product with (`wiring`: a module it loads that opens a port, which nothing else of the product loads); uses what that
    file makes the product whole with, port or no port; or uses a definition of another file among the tests that does, however many lie between.
    A test file is an integration test where it does so itself, or uses such a definition, or loads whole a file that holds one. The owner's real
    build's tests reach the product through helpers (`tests/let-in.ts` serves the product it makes; `tests/product.ts` spawns the start file), and
    many unit tests load the same helpers for a constant (the made-up settings) or a list: taking only what a test uses tells them apart.

    Why this rule. An integration test is one that drives the product whole from outside (the outer loop of the build's method), and in every stack
    that means a page driven, or the product made whole as the register's `start` makes it and spoken to, at a port or in the test's own process
    (the coordinator's word, 2026-12-17: the product made whole is the outer loop's). The start file says, in the
    project's own code, what serves the product, so nothing is guessed by a tool's or a folder's name. Read as text, in any language the patterns
    read (`uses_of`), and nothing is run. A test that imports the product's code, even with a real database in its own process or a fake outside
    system at a port of its own, is a unit test, unless it makes the product whole. What it gets wrong: a test that starts the product by wiring of its own that the start file does
    not use is taken for a unit test (the audit then runs it, as before); a definition that names the start file or a driver without starting
    anything, or a load the patterns do not read (a dynamic one), errs one way or the other."""
    texts = {path: text_of(there, path) or "" for path in among_tests_at(machine, there, commit)}
    product = among_tests_at(machine, there, commit, tests=False)
    begun, wired = wiring(there, kept, product)
    files = [*texts, *product]
    uses = {path: uses_of(path, text, files) for path, text in texts.items()}
    whole = {path: said for path, text in texts.items() for said in [drives(kept, path, text)] if said}
    parts = {path: definitions(text) for path, text in texts.items()}
    starting = {}         # (file, name) -> why
    # A server of the product's own: a file of it that opens a port. A test that opens a port on one and talks to it over HTTP drives the product
    # whole whatever file starts it, and with no `start` written (met in the four arms' pass 1b: `bare`, its register empty, made the app in the
    # test's process, `createApp(...)` then `app.listen(0)` and `fetch`, or spawned `src/server.js` and fetched from it, and its seven test files
    # were all read as unit tests).
    serving = {path for path in product if OPENS.search(text_of(there, path) or "")}

    def reaches(path, chunk, own):
        """Why a piece of a file's text starts the product, or ''."""
        if begun and begun in chunk:
            return f"it starts {begun}, the file the register's `start` runs"
        used = lambda names: names is None or any(re.search(r"(?<![\w.])" + re.escape(name) + r"\b", chunk) for name in names)   # noqa: E731
        if TALKS.search(texts[path]):
            hit = next((other for other, names in uses[path] if other in serving and used(names) and OPENS.search(chunk)), None) or next(
                (other for other in sorted(serving) if SPAWNS.search(chunk) and re.search(r"(?<![\w./])" + re.escape(other) + r"\b", chunk)), None)
            if hit:
                return f"it opens a port on {hit}, a server of the product's, and talks to it over HTTP"
        for other, names in uses[path]:
            if other == begun and used(names):
                return f"it loads {begun}, the file the register's `start` runs"
            if other in wired and used(names):
                return f"it uses {other}, which {begun} " + ("serves the product with" if wired[other] else "makes the product whole with")
            if other in whole and used(names):
                return f"it uses {other}, which drives the running product"
            if other in parts:
                hit = next((name for name in (parts[other] if names is None else names) if (other, name) in starting and used([name] if names is not None else None)), None)
                if hit is not None:
                    return f"it uses {other}" + (f"'s `{hit}`" if hit else "") + ", which starts the product"
        hit = next((name for name in own if name and (path, name) in starting and re.search(r"(?<![\w.])" + re.escape(name) + r"\b", chunk)), None)
        return starting[(path, hit)] if hit else ""
    grown = True
    while grown:
        grown = False
        for path, defined in parts.items():
            for name, chunk in defined.items():
                if (path, name) not in starting and not name.startswith("\0"):
                    said = whole.get(path) or reaches(path, chunk, defined)
                    if said:
                        starting[(path, name)], grown = said, True
    found = {}
    for path in tests:
        if path in whole:
            found[path] = whole[path]
        elif any(each[0] == path for each in starting):
            found[path] = next(why for (each, _name), why in starting.items() if each == path)
    return found


def lcov(text, project):
    return start.lcov(text, project)


def of_project(name, project):
    return start.of_project(name, project)


def reports(folder):
    return start.reports(folder)


def mapped(read, machine, kept, there, files, run, apart_kept, clean, slots, ordered=None):
    """(the map, or None; the test files and their `test-one`, the fastest first, to run one by one in place of all the tests, or None; what to say,
    a line each; the map's seconds). Made once, on the step's commit before any change, of the unit test files alone (`files`, by path: the
    integration tests are run by no change, `integration_tests`): each run alone by `test-one-covered`, side by side and kept apart where runs can
    be (else one after another), each writing its lcov in a folder of its own. The map holds, for each file a test loaded, each line its reports
    name: the test files that ran it. A file no report shows run at all (served to a browser, run in a process of its own) is not in it. Where a run
    fails, runs past its time or writes no lcov, there is no map, and each change is tried as before. `ordered`, where the slice has integration
    tests: the unit test files already run alone with nothing changed, the fastest first, which are all the tests on a change whether runs are kept
    apart or not. Else, where runs are kept apart, every test file's `test-one` must pass alone on the commit (the coverage runs show it, else a run
    of each), for all the tests to be run one file at a time; else the stack's command runs them whole."""
    value, why = covered_entry(read, kept)
    said, began = [], time.monotonic()
    if not files:
        return None, None, ["- no map of which test runs which line: the commit holds no unit test file the script can name"], 0.0
    timeout, found, seconds = on_a_change(clean), None, {}
    if value:
        folders = [own_folder(there, f"covered-{index}") for index in range(len(files))]
        more = (lambda index: {"TMPDIR": own_folder(there, f"tmp-{index}")}) if apart_kept else None
        results = in_turn(run, [placed(value, test, folders[index]) for index, test in enumerate(files)], there["project"], slots, timeout, together=apart_kept, more=more)
        wrong = next(((test, result) for test, result in zip(files, results) if result is None or result[0] != 0), None)
        lost = next((test for test, folder, result in zip(files, folders, results) if result and reports(folder) is None), None) if not wrong else None
        if wrong or lost:
            why = (f"the audit was stopped before {wrong[0]} was run" if wrong and wrong[1] is None else
                   f"{wrong[0]}, run alone with `{COVERED}`, " + ("ran past its time" if wrong[1][0] == 124 else f"failed ({last(start.quiet(wrong[1][1]))})")
                   if wrong else f"{lost}, run alone with `{COVERED}`, wrote no lcov in its folder")
        else:
            found = map_of({test: lcov(reports(folder), there["project"]) for test, folder in zip(files, folders)},
                           {test: result[2] for test, result in zip(files, results)}, {test: one_test(read, kept, test) for test in files},
                           {test: row for test, row in files.items() if row})
            seconds = found["seconds"]
            said.append(f"- a map of which test file runs which line, made on the commit in {time.monotonic() - began:.1f} seconds: {len(files)} "
                        + ("unit " if ordered is not None else "") + f"test files run alone by `{COVERED}`" + (", side by side, each kept apart" if apart_kept else ", one after another")
                        + f"; {len(found['loaded'])} files of the project run by them. A change to a line the map holds runs only the test files that ran it, the "
                        "fastest first, until one fails: a test that does not run a line cannot notice a change to it. A line no unit test runs is not tried")
    if not found:
        said.append(f"- no map of which test runs which line: {why}. Each change is tried as before: the tests tied to its line alone, then all the "
                    + ("unit " if ordered is not None else "") + "tests")
    if ordered is not None:
        said.append(f"- where all the tests are run on a change, they are the {len(ordered)} unit test files alone, the fastest first, "
                    + ("side by side, each kept apart and given a temporary folder of its own, " if apart_kept else "one after another, ")
                    + "and none begun once one has failed: no integration test is run on a change")
        return found, ordered, said, round(time.monotonic() - began, 1)
    order = None
    if apart_kept:
        if not seconds:
            results = in_turn(run, [one_test(read, kept, test) for test in files], there["project"], slots, timeout, together=True,
                              more=lambda index: {"TMPDIR": own_folder(there, f"tmp-{index}")})
            wrong = next(((test, result) for test, result in zip(files, results) if result is None or result[0] != 0), None)
            seconds = {} if wrong else {test: result[2] for test, result in zip(files, results)}
        if seconds:
            order = [(test, one_test(read, kept, test)) for test in sorted(files, key=lambda test: (seconds[test], test))]
            said.append(f"- where all the tests are run on a change, they are run as the {len(order)} test files alone, side by side, each kept apart and given a "
                        "temporary folder of its own, the fastest first, and none begun once one has failed (a run past its time is no failure: the change is "
                        "run again alone)")
        else:
            said.append(f"- where all the tests are run on a change, the stack's command runs them whole: {wrong[0]} does not pass alone by `{ONE}` on the commit")
    return found, order, said, round(time.monotonic() - began, 1)


def map_of(reported, seconds, commands, rows):
    """The map, from each test file's lcov as `lcov` reads it ({test: {path: {line: hits}}}): {lines: {path: {line: the tests that ran it}}, by file:
    {path: the tests that ran any line of it}, loaded: the paths some test ran, seconds, commands and rows by test}."""
    found = {"lines": {}, "loaded": set(), "by file": {}, "seconds": dict(seconds), "rows": dict(rows), "commands": dict(commands)}
    for test, paths in reported.items():
        for path, lines in paths.items():
            held = found["lines"].setdefault(path, {})
            for number, hits in lines.items():
                held.setdefault(number, set())
                if hits > 0:
                    held[number].add(test)
                    found["loaded"].add(path)
                    found["by file"].setdefault(path, set()).add(test)
    return found


IMPORT = re.compile(r"^\s*(import\b|from\s+\S+\s+import\b|export\s+(\*|type\s+)?(\*|\{[^}]*\}|\*\s+as\s+\w+)\s+from\b|(const|let|var)\s+.*=\s*require\s*\(|"
                    r"use\s+[\w:]+|require(_relative)?\b|#include\b|using\s+[\w.]+\s*;)")      # a line that loads another module, in the usual languages


def copies_checked(read, kept, places, run, files, mapping, units, clean, out):
    """The copies beside the first, each shown to pass the fastest unit test file alone by `test-one`, kept apart, side by side (one file each, so as not to
    load the machine as all the tests in every copy did), and once more alone where it fails: [the copies kept]. Since 2026-12-17 all the tests run
    with nothing changed in the first copy alone, so a copy whose install or folder is not as the first's would otherwise be met only by its first run
    on a change, which would fail on every change made there and take each for noticed: such a copy is left out, said in capitals, and its changes
    are made in the copies that pass."""
    there = places[0]
    if files:
        test = files[0][0]
    elif mapping and mapping["seconds"]:
        test = min(sorted(mapping["seconds"]), key=mapping["seconds"].get)
    else:
        test = next(iter(units), None)
    if test is None:
        return places
    line, timeout = one_test(read, kept, test), on_a_change(clean)
    tried = lambda place: run(line, timeout, place["project"], more={"TMPDIR": own_folder(place, "tmp-copy")})      # noqa: E731
    results = side_by_side([(lambda place=place: tried(place)) for place in places[1:]])
    found = [there]
    for place, (code, said) in zip(places[1:], results):
        if code != 0:
            code, said = tried(place)
        if code == 0:
            found.append(place)
        else:
            print(f"- A COPY OF THE COMMIT IS LEFT OUT: {test} fails in it alone, twice ({last(start.quiet(said))}), where it passes in the first copy: its install "
                  "or its folder is not as the first's, and every change made there would be taken for noticed", file=out)
    if len(found) < len(places):
        print(f"- {len(found)} changes tried at a time, in the copies that pass", file=out)
    return found


def covered_by(found, each):
    """(how a change is tried, [(test, its `test-one`)] in the order they run, or None where it is tried as before the map).

    The lcov a coverage tool writes names only the lines it counts as statements, by the tool's own reading: an import, a function's declaration
    line and the lines a statement spreads over after its first (an object literal under `return new Response(body, {`) are named in no report. So:
    - a line the reports name, run by some test: the tests that ran it, the fastest first (`covered by N`); run by none: nothing (`run by none`);
    - a line they do not name, in a file some test ran: the tests that ran the nearest line named at or before it (the statement it continues, or
      the one before the body it heads), the fastest first, then every other test that ran any line of the file (`covered by N, by the statement
      before`); where no line before it is named, every test that ran any line of the file (`covered by the file, N`). A test that runs nothing of
      a file cannot notice a change in it, but by a change that breaks the module's loading, which every test that runs anything of it meets;
    - a change that may break the module's loading (a line removed, any change of a line that loads another module, as an import path emptied):
      every test that ran any line of the file, whatever the reports name (`covered by the file, N`);
    - a file no report names, or one no test ran any line of (code served to a browser, run in a process of its own, where the coverage does not
      look): tried as before the map (`not in the map`)."""
    path, line = each["path"], each["line"]
    lines, ran = found["lines"].get(path), found["by file"].get(path) or set()
    if lines is None or not ran:
        return NOT_IN_MAP, None
    fastest = lambda tests: sorted(tests, key=lambda test: (found["seconds"][test], test))        # noqa: E731
    listed = lambda tests: [(test, found["commands"][test]) for test in tests]                     # noqa: E731
    if each["kind"] == "removed" or IMPORT.match(each["was"]):
        first = fastest(lines.get(line) or lines.get(max((number for number in lines if number <= line), default=None)) or set())
        return f"covered by the file, {len(ran)}", listed(first + fastest(ran - set(first)))
    if line in lines:
        return (f"covered by {len(lines[line])}" if lines[line] else RUN_BY_NONE), listed(fastest(lines[line]))
    before = max((number for number in lines if number < line), default=None)
    if before is None:
        return f"covered by the file, {len(ran)}", listed(fastest(ran))
    first = fastest(lines[before])
    return f"covered by {len(first)}, by the statement before", listed(first + fastest(ran - set(first)))


def noticed_by(trial, entry):
    """A change recorded: the test file that noticed it counted for its source file, so later changes of that file try it first. Made only on the
    thread that writes the record; a worker reads a copy as it begins a change."""
    if entry.get("noticed") and entry.get("by") and entry.get("there", True):
        seen = dict(trial.noticers.get(entry["path"]) or {})
        seen[entry["by"]] = seen.get(entry["by"], 0) + 1
        trial.noticers[entry["path"]] = seen         # replaced whole, never changed in place, so a worker reading it meanwhile sees one or the other


def counted(record, counts):
    record["tie runs"] += counts["tie runs"]
    record["runs"] += counts["runs"]
    record["tie seconds"] = round(record["tie seconds"] + counts["tie seconds"], 1)
    record["seconds"] = round(record["seconds"] + counts["seconds"], 1)


def in_order(record, found):
    """The record's changes in the order the changes are found, whatever order they were made in: the same record however many workers made them."""
    place = {each["id"]: number for number, each in enumerate(found)}
    record["changes"] = dict(sorted(record["changes"].items(), key=lambda item: place.get(item[0], len(place))))


def audit(read, machine, kept, number, out, slots=None):
    """The audit of a committed step, run by the script that conducts, after the step's gate: never by a builder, who neither waits for it nor needs it.
    Each change is made to a copy of the step's commit, laid out alone, and run against unit tests alone (the owner, 2026-12-17: `DECISIONS.md`, 140):
    the integration tests (`integration_tests`, kept in the record by path with why) are run by no change, and run instead by each step's gate and,
    once the slice is done, on a clean copy before it is delivered (`request.py ready`). Where the register has `test-one-covered`, a map of which unit
    test file runs which line is made first, once (`mapped`), and a change to a line it holds runs only the test files that ran that line, the fastest
    first, until one fails (why that weakens nothing: the module's docstring, and `design/build-phase.md`); a line no unit test runs is not tried and
    is no finding, but kept apart (`NO_UNIT`) and said, by file. With no map, each change: the unit tests tied to its line alone first, and all the
    unit tests only where none of them fails on it. Where the slice has integration tests, all the tests are the unit test files each alone by
    `test-one`, the clean run with nothing changed among them, so that nothing a page needs is started. What no test noticed is a finding,
    written to the step's record in the build's folder for fresh eyes to judge (a test is owed, or the code is right as it is): this command changes
    nothing in the project, and refuses nothing of the step. A record begun before is picked up where it was: a change kept is not tried again.

    Several changes at a time where the machine keeps a command apart (`apart.py`: each in a network namespace of its own, so that each copy's
    product listens at the register's address unseen by the others): as many workers as `slots` allows (`KD_AUDIT_WORKERS`, else the processors
    less two, at most eight), each with a copy of its own, taking changes from one queue; the record written by this thread alone, after every
    change, and in the order the changes are found. Where runs are kept apart, more than one test file is never run one after another: the map's
    runs side by side, and a change's test files side by side in its worker's copy (they only read the changed line), each in a namespace and a
    temporary folder of its own, borrowing a slot each where one is free, so a builder session beside the audit keeps its quarter (`Slots.lend`); and
    all the tests are each test file alone by `test-one` in place of the stack's command, once every file passes alone on the commit. Every run of a
    test file holds a slot, so no more test files run at once than `slots` allows, the processors less two at most. A run that ran
    past its time beside others sends its change to be run again alone, one file at a time, before it is recorded: a time ran out under load is
    never a change noticed. Where commands cannot be kept apart, one change and one run at a time, and all the tests are the stack's command whole,
    as before, said in a line. The stack's command whole cannot be asked to stop at its first failure: an unknown runner is not told how.

    Within a change's test files, those that noticed earlier changes of the same source file go first, the most notices first, one at a time
    (`likely_first`, read back from the record, so a resumed audit keeps it), then the rest, the fastest first, side by side: a change noticed
    usually costs one run, and one no test notices runs every file it must. Each change records how many files it ran and its worker seconds.

    Lines of types alone are made no change of (`types_only`): TypeScript's type-only imports and exports and its interface and type declarations,
    erased before anything runs, so no run can notice a change to one; the stack's type check holds them. How many is said, and kept as `types left
    alone`. Where commands cannot be kept apart, that is the first line the audit prints, in capitals, said again at its end, kept in the record (`one
    at a time`) and said by `conduct.py next` while it runs: met on 2026-12-16, an audit ran one change at a time for hours and its line was passed over.

    The copies are laid one after another and installed side by side. At its end the audit says where its minutes went: the copies laid and installed,
    all the tests with nothing changed, the map, the changes by the clock against their runs added up and their own clocks added up, and the copies
    taken away. Each change records its files run, its worker seconds (its runs added up) and its clock seconds (on its worker, from its first write
    to its last run's end).

    The record's counts: `runs` and `seconds` are the runs of the stack's command whole; `tie runs` and `tie seconds` every run of one test file
    alone on a change (tied, by the map, or one of all the tests run a file at a time), each run's own seconds added up, so that side by side they
    are more than the minutes it took; `map seconds` the minutes of the map's making, as the clock says."""
    held = kept.get("steps", {}).get(number)
    if not held:
        raise Refused(f"'{number}' is no step of this build: the audit is run on a committed step, by its number ({', '.join(kept.get('steps', {})) or 'none is opened yet'})")
    if not held.get("commit"):
        raise Refused(f"step {number} is not committed: the audit runs on a step's commit, once its gate has made it")
    command = start.command_of(read, "test")
    if not command:
        raise Refused("the stack names no test command under `## Commands`: that goes back to the stack stage")
    slots = slots or Slots()
    batch, fix = way_of(held) == "batch", way_of(held) == "fix"
    apart = batch or fix         # each change run against the step's own tests one at a time, and no line tied by a green
    record, tied = audited(read, number, held["commit"]), ({} if apart else rows_of(kept, number))      # the batch way: every red came before the code, so no line is tied by its green
    sign, _other = signs(kept)
    proven = bool(sign.get("value") and sign.get("proven"))
    environ = {**machine.environ, **getattr(machine, "settings", {})}      # what each run is given, as `settings_given` gives it
    alone_run = lambda line, timeout, at, more=None: machine.shell(line, timeout=timeout, at=at)      # noqa: E731
    phases = {"began": time.monotonic()}       # when each part of the audit ended, said at its end: where the minutes went
    with contextlib.ExitStack() as copies:
        there = copies.enter_context(laid(read, machine, held["commit"], install=False))
        typed = []
        found, left, unknown = changes(there, machine, held["base"], held["commit"], typed)
        listed = test_files(read, machine, kept, there, held["commit"])
        integration = integration_tests(read, machine, kept, there, held["commit"], listed)
        units = {test: row for test, row in listed.items() if test not in integration}
        record["integration tests"] = integration
        unit_lines, whole_why = [], ""
        if integration:
            try:
                unit_lines = [(test, one_test(read, kept, test)) for test in units]
            except Refused as error:
                whole_why = str(error)
        alone = [(row, test, one_test(read, kept, test)) for row, test in tests_of(kept, held, number, read["made"]) if (there["project"] / test).is_file() and test not in integration]
        apart_lines = record.setdefault(NO_UNIT, {})
        if integration and not units:          # every test drives the product: no unit test runs any line, and nothing is run
            for each in found:
                if each["id"] not in record["changes"]:
                    apart_lines.setdefault(each["id"], {"path": each["path"], "line": each["line"], "row": "" if apart else tied.get(each["key"], "")})
        todo = [each for each in found if each["id"] not in record["changes"] and each["id"] not in apart_lines]
        if not todo:         # nothing left to run: no copy installed, no test run
            here = {each["id"]: each for each in found}
            record[NO_UNIT] = {name: each for name, each in apart_lines.items() if name in here}
            for name, each in record["changes"].items():
                each.update(there=name in here, **({"line": here[name]["line"]} if name in here else {}))
            record["types left alone"] = len(typed)
            keep_audit(read, record)
            print(f"The audit of step {number}, on its commit {held['commit'][:7]}: {len(found)} small changes to the lines it added, 0 not yet made"
                  + (": every test file drives the running product, and the audit runs only unit tests" if integration and not units else "") + ".", file=out)
            return say_audit(read, kept, held, record, left, unknown, out)
        many, run, why = max(1, min(slots.most, len(todo))), alone_run, ""
        if slots.most > 1:
            apart_run, why = isolation(environ)
            run, many = (apart_run, many) if apart_run is not None else (alone_run, 1)
        places, clean = [there], 0.0
        if run is not alone_run:
            extra = copies.enter_context(contextlib.ExitStack())
            # Laid one after another (git's own worktree list is one), installed side by side: measured, the installs one after another were minutes
            # of a short audit.
            places += [extra.enter_context(laid(read, machine, held["commit"], install=False)) for _ in range(many - 1)]
            side_by_side([(lambda place=place: installed(read, machine, place["project"])) for place in places])
            phases["copies"] = time.monotonic()
            # One clean run, kept apart, alone, with a temporary folder of its own, and once more where it fails: the copies are the same commit,
            # and all the tests run in every copy at once overloaded a real build's machine (four suites, each running its files side by side and
            # starting a browser each), a test ran past its own time, and the audit took the copies for not kept apart and went one change at a
            # time for an hour (2026-12-17). A suite that fails alone twice is not kept apart; one that fails only beside others never was the
            # copies' fault.
            # Where the slice has integration tests, all the tests are the unit test files alone, side by side in the first copy (`clean_run`).
            failed = None
            for _try in range(2):
                failed, clean, seconds = clean_run(run, places[0], command, unit_lines, slots, True)
                if failed is None:
                    break
            if failed is not None:
                why, many, run, places = f"the tests fail kept apart on the step's commit ({failed})", 1, alone_run, [there]
                extra.close()
        else:
            installed(read, machine, there["project"])
            phases["copies"] = time.monotonic()
        if run is alone_run:         # nothing kept apart: no builder session runs beside it, and the conductor starts none until it has ended
            slots.unkept.set()
            slots.unlent()
            failed, clean, seconds = clean_run(run, there, command, unit_lines, slots, False)
            if failed is not None:
                raise Refused(f"the {'unit ' if unit_lines else ''}tests fail on the step's commit with nothing changed ("
                              + (failed if unit_lines else f"`{command}`: {failed}") + "): the step is not as its gate found it")
        ordered = [(test, line) for test, line in sorted(unit_lines, key=lambda each: (seconds[each[0]], each[0]))] if unit_lines else None
        record["one at a time"] = why if run is alone_run and why else ""
        if record["one at a time"]:      # first, and loud: met on 2026-12-16, an audit one change at a time for hours, its line passed over among the others
            print(f"ONE CHANGE AT A TIME, NOT {slots.most} SIDE BY SIDE: commands cannot be kept apart here ({why}), and two copies of the product at one "
                  "address would meet. It is said again at the end, and by `conduct.py next` while it runs", file=out)
        record["types left alone"] = len(typed)
        unit = "unit " if unit_lines else ""
        print(f"The audit of step {number}, on its commit {held['commit'][:7]}: {len(found)} small changes to the lines it added, {len(todo)} not yet made; the {unit}tests take "
              f"{clean:.1f} seconds a run. Each change is run first against " + (
                  "the fix's own tests one at a time, each finding's reproduction, then each criterion's test it corrected" if fix else
                  "the step's own tests one at a time, in the order of its rows" if batch else
                  "the tests of the row its line sits under, one at a time") + f", then against all the {unit}tests where none of those fails on it.", file=out)
        if integration:
            print(f"- {len(integration)} test files drive the running product and are run by no change (integration tests, run by each step's gate and, once the "
                  f"slice is done, on a clean copy before it is delivered); {len(units)} unit test files" + (
                      f". The stack cannot run one test file alone here ({whole_why}): all the tests on a change are its command whole, the integration tests among "
                      "them" if whole_why else ""), file=out)
        if run is not alone_run:
            print(f"- {many} changes tried at a time, each copy of the commit in a network namespace of its own", file=out)
        if typed:
            print(f"- {len(typed)} lines left alone as types (TypeScript's type-only imports and exports, and its interface and type declarations): "
                  "erased before anything runs, so no run can notice a change to one; the stack's type check holds them", file=out)
        phases["clean"] = time.monotonic()
        mapping, files, said, record["map seconds"] = mapped(read, machine, kept, there, units, run, run is not alone_run, clean, slots, ordered)
        for line in said:
            print(line, file=out)
        if mapping:          # a line no unit test runs, by the map: not tried, and counted apart (the owner, 2026-12-17)
            for each in todo:
                _how, covering = covered_by(mapping, each)
                if not covering:
                    apart_lines[each["id"]] = {"path": each["path"], "line": each["line"], "row": "" if apart else tied.get(each["key"], "")}
            todo = [each for each in todo if each["id"] not in apart_lines]
        if run is not alone_run and len(places) > 1 and todo:
            places = copies_checked(read, kept, places, run, files, mapping, units, clean, out)
            many = len(places)
        phases["map"] = time.monotonic()
        record["map"] = (f"made of {len(mapping['seconds'])} {unit}test files" if mapping else "not made") + (f", all the {unit}tests run a file at a time" if files else "")
        here = {each["id"] for each in found}
        record[NO_UNIT] = {name: each for name, each in apart_lines.items() if name in here}
        for name in record["changes"]:
            record["changes"][name]["there"] = False
        for each in found:
            if each["id"] in record["changes"]:
                record["changes"][each["id"]].update(there=True, line=each["line"])
        # How far it is, for whoever asks while it runs (`conduct.py next`, `steer.py next`): every change of the step, and how many at a time.
        record.update({"to make": len(found), "at a time": many if run is not alone_run else 1, "running since": start.now()})
        keep_audit(read, record)
        trial = Trial(run=run, apart_kept=run is not alone_run, kept=kept, alone=alone, apart=apart, proven=proven, clean=clean, command=command, slots=slots,
                      found=mapping, files=files, noticers={})
        for each in record["changes"].values():
            noticed_by(trial, each)
        trying = lambda place, each, together=True: change_tried(trial, place, each, "" if apart else tied.get(each["key"], ""), together)  # noqa: E731
        stopped = False
        if run is alone_run:
            for each in todo:
                if slots.stop.is_set():
                    stopped = True
                    break
                entry, counts, _late = trying(there, each)
                record["changes"][each["id"]] = entry
                counted(record, counts)
                noticed_by(trial, entry)
                keep_audit(read, record)
        else:
            late, stopped = workers(places, todo, trying, slots, lambda each, entry, counts: (record["changes"].__setitem__(each["id"], entry), counted(record, counts),
                                                                                              noticed_by(trial, entry), in_order(record, found), keep_audit(read, record)))
            if late:
                slots.unlent()          # run past its time beside others: run again alone, no session beside it, and only then recorded
            for each in late:
                if slots.stop.is_set():
                    stopped = True
                    break
                entry, counts, _late = trying(there, each, False)
                record["changes"][each["id"]] = entry
                counted(record, counts)
                noticed_by(trial, entry)
                keep_audit(read, record)
        in_order(record, found)
        phases["changes"] = time.monotonic()
        if not stopped:
            record["done at"] = start.now()
    keep_audit(read, record)
    tried = [record["changes"][each["id"]] for each in todo if each["id"] in record["changes"]]
    print(f"- where the minutes went: the copies laid and installed {phases['copies'] - phases['began']:.1f} s, all the tests with nothing changed "
          f"{phases['clean'] - phases['copies']:.1f} s, the map {phases['map'] - phases['clean']:.1f} s, the {len(tried)} changes made now "
          f"{phases['changes'] - phases['map']:.1f} s by the clock, {sum(each.get('worker seconds', 0) for each in tried):.1f} s of runs added up "
          f"({many} at a time), each change's own clock added up {sum(each.get('clock seconds', 0) for each in tried):.1f} s, the copies taken away "
          f"{time.monotonic() - phases['changes']:.1f} s", file=out)
    if stopped:
        print(f"The audit of step {number} was stopped: {len([each for each in found if each['id'] in record['changes']])} of its {len(found)} changes are made and kept, "
              "and the audit run again picks up where it was.", file=out)
        return 1
    return say_audit(read, kept, held, record, left, unknown, out)


def timed(run, command, at, more=None):
    began = time.monotonic()
    code, said = run(command, WAIT, at, **({"more": more} if more else {}))
    return code, said, time.monotonic() - began


def clean_run(run, place, command, lines, slots, together):
    """All the tests with nothing changed, once, in one laid-out copy and no other: (why it failed, or None; the seconds they took by the clock; {each
    test file: its seconds}). `lines` ([(test, its `test-one`)], the unit test files, where the slice has integration tests): each file alone, side by
    side where `together` (each kept apart and given a temporary folder of its own, as many at once as `slots` lets), else one after another, none
    begun once one has failed, so that no integration test runs and nothing starts the product a page needs. Else the stack's command whole."""
    if not lines:
        code, said, seconds = timed(run, command, place["project"], {"TMPDIR": own_folder(place, "tmp-clean")} if together else None)
        return (last(start.quiet(said)) if code != 0 else None), seconds, {}
    began = time.monotonic()
    results = in_turn(run, [line for _test, line in lines], place["project"], slots, WAIT, fails=lambda code: code != 0, together=together,
                      more=(lambda index: {"TMPDIR": own_folder(place, f"tmp-clean-{index}")}) if together else None)
    wrong = next(((test, result) for (test, _line), result in zip(lines, results) if result is None or result[0] != 0), None)
    if wrong:
        return f"{wrong[0]}: " + (last(start.quiet(wrong[1][1])) if wrong[1] else "not run, the audit was stopped"), 0.0, {}
    return None, time.monotonic() - began, {test: result[2] for (test, _line), result in zip(lines, results)}


def side_by_side(calls):
    """Each call made on a thread of its own, all at once: their results, in the order given. An error in one is raised here, once all have ended."""
    results, errors = [None] * len(calls), []

    def one(at, call):
        try:
            results[at] = call()
        except BaseException as error:     # noqa: BLE001 - raised again on the calling thread
            errors.append(error)
    threads = [threading.Thread(target=one, args=(at, call), daemon=True) for at, call in enumerate(calls)]
    for each in threads:
        each.start()
    for each in threads:
        each.join()
    if errors:
        raise errors[0]
    return results


def workers(places, todo, trying, slots, record):
    """The changes tried by one worker a copy, each taking the next from one queue while `slots` lets it; each result handed to `record` on this
    thread, as it comes: ([the changes whose runs ran past their time, to be run again alone], whether `slots.stop` ended it early)."""
    waiting, results = queue.Queue(), queue.Queue()
    for each in todo:
        waiting.put(each)

    def work(place):
        try:
            while not slots.stop.is_set():
                slots.take()
                try:
                    each = waiting.get_nowait()
                except queue.Empty:
                    slots.give()
                    break
                try:
                    results.put(("tried", each, trying(place, each)))
                finally:
                    slots.give()
        except BaseException as error:     # noqa: BLE001 - raised again on the recording thread
            results.put(("error", None, error))
        finally:
            results.put(("ended", None, None))
    threads = [threading.Thread(target=work, args=(place,), daemon=True) for place in places]
    for each in threads:
        each.start()
    late, ended, error = [], 0, None
    while ended < len(threads):
        what, each, said = results.get()
        if what == "ended":
            ended += 1
        elif what == "error":
            error = error or said
            slots.stop.set()
        else:
            entry, counts, ran_late = said
            if ran_late:
                late.append(each)
            else:
                record(each, entry, counts)
    for each in threads:
        each.join()
    if error is not None:
        raise error
    return late, slots.stop.is_set() and not waiting.empty()


def say_audit(read, kept, held, record, left, unknown, out):
    there = {name: each for name, each in record["changes"].items() if each["there"]}
    batch, fix = way_of(held) == "batch", way_of(held) == "fix"
    waits = held.get("waits", [])
    named = list(dict.fromkeys([*held["rows"], *(row for row, _test in tests_of(kept, held, record["step"]))])) if fix else held["rows"]
    if batch:
        print("- built the batch way, every red before the code: a change sits under the first row of the step whose own test, run alone, fails on it on what it asserts. "
              "Not said this way: which criterion a line was written for", file=out)
    if fix:
        print("- a fix: a change sits under the first finding, or the criterion whose test it corrected, whose test, run alone, fails on it on what it asserts", file=out)
    apart_lines = record.get(NO_UNIT) or {}
    for row in [*named, ""]:
        under = {name: each for name, each in there.items() if (each["row"] if each["row"] in named else "") == row}
        missed = {name: each for name, each in under.items() if not each["noticed"]}
        skipped = sum(1 for each in apart_lines.values() if (each.get("row") if each.get("row") in named else "") == row)
        if not row and not under and not skipped:
            continue
        title = row or ("under no finding (no test of the fix fails on it alone, on what it asserts)" if fix else
                        "under no criterion (no one test of the step fails on it alone, on what it asserts)" if batch else "under no criterion (lines added outside any red to green)")
        more = f"; {skipped} {'more ' if under else ''}not tried, as no unit test runs their lines" if skipped else ""
        if under and len(missed) == len(under):
            print(f"- {title}: nothing fails when its code is broken ({len(under)} changes, none noticed{more})", file=out)
        elif not under and skipped:
            print(f"- {title}: no change tried{more[1:] and ':' + more[1:]}", file=out)
        else:
            print(f"- {title}: {len(under)} changes, {len(under) - len(missed)} noticed{more}" + ("" if under else ": it waits on a gap" if row in waits else
                  ": held by the stack's check, which the audit does not run on each change" if fix and held_by_check(kept, row, record["step"]) else
                  ": no test of the fix, run alone, is the first to fail on any change" if fix else
                  ": no line of code was added under it" if not batch else ": its own test, run alone, is the first to fail on what it asserts on no change: an earlier row's test "
                  "notices all that it does, or it holds nothing"), file=out)
        for name, each in missed.items():
            done = each["resolved"]
            print(f"  - {'resolved (' + done['how'] + ')' if done else 'NOT NOTICED'}: {arrow({**each, 'id': name})}", file=out)
    if left:
        print(f"- left alone, as no code: {', '.join(f'{path} ({why})' for path, why in sorted(left.items()))}", file=out)
    if unknown:
        print(f"- this script knows no comment mark for files ending {', '.join(unknown)}: a comment there was changed like any other line", file=out)
    open_ = record["findings"]
    if record.get("one at a time"):
        print(f"- ONE CHANGE AT A TIME: commands could not be kept apart ({record['one at a time']})", file=out)
    if record.get("types left alone"):
        print(f"- {record['types left alone']} lines left alone as types, which no run can notice: the stack's type check holds them", file=out)
    tried = collections.Counter(("file" if each["tried"].startswith("covered by the file") else "before" if each["tried"].endswith("by the statement before") else
                                 "covered" if each["tried"].startswith("covered by") else each["tried"]) for each in there.values() if each.get("tried"))
    if tried:
        print(f"- how each change was tried: {tried['covered']} by the test files that ran its line, {tried['before']} by those that ran the statement before "
              f"it and then the rest of its file's, {tried['file']} by every test file that ran its file, and {tried[NO_MAP]} with no map (the tied tests, then "
              f"all the tests); the map: {record.get('map', 'not made')}, in {record.get('map seconds', 0.0)} seconds", file=out)
    integration = record.get("integration tests") or {}
    if integration:
        print(f"- {len(integration)} integration tests, run by no change: " + "; ".join(f"{path} ({why})" for path, why in list(sorted(integration.items()))[:SHOWN])
              + (f"; and {len(integration) - SHOWN} more, in the record" if len(integration) > SHOWN else ""), file=out)
    if apart_lines:
        places = sorted({(each["path"], each["line"]) for each in apart_lines.values()})
        by_file = collections.Counter(path for path, _line in places)
        print(f"- no unit test runs {len(places)} lines of the step ({len(apart_lines)} changes): not tried, and no finding; by file, "
              + ", ".join(f"{path} ({count})" for path, count in sorted(by_file.items())[:SHOWN * 4])
              + (f", and {len(by_file) - SHOWN * 4} more files, in the record" if len(by_file) > SHOWN * 4 else ""), file=out)
    mean = lambda noticed: [each["files run"] for each in there.values() if "files run" in each and bool(each["noticed"]) == noticed]     # noqa: E731
    if mean(True) or mean(False):
        print(f"- files run a change, on average: {sum(mean(True)) / max(1, len(mean(True))):.1f} for the {len(mean(True))} noticed, "
              f"{sum(mean(False)) / max(1, len(mean(False))):.1f} for the {len(mean(False))} not noticed; worker seconds a change: "
              f"{sum(each.get('worker seconds', 0) for each in there.values() if 'files run' in each) / max(1, len(mean(True)) + len(mean(False))):.1f}", file=out)
    print(f"{record['runs']} runs of all the tests in {record['seconds']} seconds, and {record['tie runs']} runs of one test file alone in {record['tie seconds']} seconds "
          "(each run's own seconds, added up, side by side or not). "
          + (f"{len(open_)} changes no test noticed, each a finding, kept in {start.relative(read, audit_file(read, record['step']))}: judged with fresh eyes, a test is owed "
             "(`resolve CHANGE test TEST`, once it is written) or the code is right as it is, or the line was not needed (`resolve CHANGE deleted`, once it is gone)."
             if open_ else "Every change tried is noticed or resolved." if apart_lines else "Every change is noticed or resolved."), file=out)
    return 0


def step_of(read, kept, name):
    """(the step's number, its record, its audit's record) of the step whose audit made the change `name`."""
    for number, held in kept.get("steps", {}).items():
        record = audited(read, number, held.get("commit", ""))
        if name in record["changes"]:
            return number, held, record
    raise Refused(f"'{name}' is no change of any step's audit: the changes no test noticed are each step's findings, in the build's folder")


def resolve(read, machine, kept, name, how, test, out):
    number, held, record = step_of(read, kept, name)
    change = record["changes"][name]
    survivors = [each["id"] for each in findings(record)]
    if change["noticed"]:
        raise Refused(f"'{name}' is a change a test noticed: there is nothing to resolve. The changes no test noticed: {', '.join(survivors) or 'none'}")
    found, _left, _unknown = changes(read, machine, held["base"], tree(read, machine))
    now = next((each for each in found if each["id"] == name), None)
    if how == "deleted":
        if now is not None:
            raise Refused(f"the line is still there ({now['path']}:{now['line']} `{now['was']}`): it is deleted, with whatever only it used, then resolved; "
                          f"or a test that fails on the change is written, and named: resolve {name} test TEST")
        change["resolved"] = {"how": "deleted", "at": start.now()}
        keep_audit(read, record)
        print(f"resolved: {name}: the line `{change['was']}` is no longer in {change['path']}: it was not needed, and is deleted.", file=out)
        return 0
    if how != "test" or not test:
        raise Refused(f"a change no test noticed is one of two things: resolve {name} deleted, or resolve {name} test TEST")
    if now is None:
        raise Refused(f"the line `{change['was']}` is no longer in {change['path']}, so no test can fail on a change to it: it is resolved as deleted: resolve {name} deleted")
    test, mark = the_mark(read, machine, kept, test)
    if mark["row"] not in held["rows"]:
        raise Refused(f"{test} names {mark['row']}, which step {number} does not hold: the test that notices the change is one of that step's")
    command = one_test(read, kept, test)
    code, said = machine.shell(command, timeout=WAIT)
    if code != 0:
        raise Refused(f"{test} fails with nothing changed ({last(said)}): it passes on the code as it stands first, then it is named")
    with Altered(read, now["path"], now["text"]):
        code, said = machine.shell(command, timeout=WAIT)
    if code == 0:
        raise Refused(f"{test} does not fail on that change ({arrow(now)}): it still passes. The test that was missing asserts what the line does; "
                      "where nothing a person or an outside system meets depends on the line, it is deleted")
    hash_ = content(read, kept, test)
    stamp(kept, mark["row"], "red", test=test, hash=hash_, kind=mark["kind"], branch=mark["words"], step=number, tree="", command=command, said=last(said), on=name)
    stamp(kept, mark["row"], "green", test=test, hash=hash_, step=number, changed=[], lines=[])
    register.save(read["register"], kept)
    change["resolved"] = {"how": "test", "test": test, "hash": hash_, "at": start.now()}
    keep_audit(read, record)
    print(f"resolved: {name}: {test} fails on that change ({last(said, 120)}) and passes without it. That is its red and its green, recorded.", file=out)
    return 0


# --- the fake list ---------------------------------------------------------------------------------------------------------

def may_be_faked(read):
    """What the design's `Faked:` line lets a test fake, each as its first words: the whole list of what may be."""
    line = stack.lines_of(read["readiness"]["designed"]["sections"].get("tests", []), "Faked")
    if re.match(r"(nothing|none|no)\b", line, re.I):
        return []
    return [each for each in (plain(part) for part in re.split(r",|\band\b", re.sub(r"\([^)]*\)", "", line))) if each]


def plain(words):
    return re.sub(r"^(the|a|an)\s+", "", " ".join(words.lower().split()).strip(" .`"))


def own_modules(read, machine):
    """(the names that name a part of the project wherever they stand: each code file's path without its ending, written with slashes and with dots;
    the bare names, a file's own name or a file at the root, which are often a common word too (`pages`, `load`, `log`) and name a part only where a
    line uses them as one: see `uses`). A page or a sheet of styles has no bare name."""
    whole, bare = set(), set()
    for path in files(machine):
        if among_tests(path) or no_code(read, path):
            continue
        name = path.rsplit("/", 1)[-1]
        ending = name.rsplit(".", 1)[-1].lower() if "." in name else ""
        without = path.rsplit(".", 1)[0] if "." in name else path
        stem = without.rsplit("/", 1)[-1]
        if "/" in without:
            whole |= {without, without.replace("/", ".")}
        if ending not in MARKUP and len(stem) > 2 and stem not in ("__init__", "__main__", "index", "main", "mod", "lib"):
            bare.add(stem)
    return whole, bare


def names_part(line, name):
    """Whether a line names a part of the project by this name: the name stands alone, and is not the end of a path that goes through the tests
    (a stand-in kept among the tests under the name of what it stands for, as `tests.fakes.payright` beside the project's own `payright`)."""
    for found in re.finditer(r"(?<!\w)" + re.escape(name) + r"(?!\w)", line):
        if not among_tests(re.search(r"[\w./-]*$", line[:found.start()]).group(0).replace(".", "/")):
            return True
    return False


def uses(line, name):
    """Whether a line uses a bare name as a part of the project, and not as a word: something of it is reached (`pages.render`), it is loaded
    (`import pages`, `require("./pages")`), it is the whole of a quoted name (`"pages"`, `'./pages.js'`), or it is handed over as it is (`patch.object(pages, ...)`).
    Never where the name ends a path that goes through the tests."""
    name = re.escape(name)
    for shape in (r"(?<![\w.])" + name + r"\.\w", r"\b(?:import|from|require|use|include|load)\b[\s(]*[\"']?(?:\.{0,2}/)*" + name + r"(?![\w.])",
                  r"[\"'](?:\.{0,2}/)*" + name + r"(?:\.\w+)?[\"']", r"\(\s*" + name + r"\s*[,)]"):
        for found in re.finditer(shape, line):
            before = re.search(r"[\w./-]*$", line[:found.start()]).group(0).replace(".", "/")
            if not among_tests(before + "/") and not among_tests(before):
                return True
    return False


def called(path):
    """What another file among the tests could call this one by: its path without its ending, with slashes and with dots, and its own name."""
    name = path.rsplit("/", 1)[-1]
    without = path.rsplit(".", 1)[0] if "." in name else path
    stem = without.rsplit("/", 1)[-1]
    return {without, without.replace("/", ".")} | ({stem} if len(stem) > 2 else set())


def fakes(read, machine, kept):
    """([(the file, the line's number or 0 for the file, the line, what its file says it stands for, or '' and why it is refused)], what the design's
    `Faked:` line says)."""
    allowed, (whole, bare), found, used = may_be_faked(read), own_modules(read, machine), [], {}
    parts, classes, functions, mine = own_parts(read, machine), project_classes(read, machine), project_functions(read, machine), step_tests(read, machine, kept)
    texts = {path: text for path in files(machine) if among_tests(path) and no_code(read, path) != "the plan's" for text in [text_of(read, path)] if text is not None}
    says = {path: [" ".join(mark["said"].split()) for mark in marks(text, []) if mark["kind"] == "fake" and mark["said"].strip()] for path, text in texts.items()}
    for path, text in texts.items():
        said, held, lines = says[path], marks(text, []), text.splitlines()
        found += marks_of_own(path, text, held, parts) + (classes_of_own(path, text, classes) if path in mine and not outside(said, parts) else [])
        quiet, local = {each for mark in held for each in (mark["at"], *mark["more"])}, set(re.findall(r"^\s*def\s+(\w+)", text, re.M))
        # A file with no line of its own that loads a stand-in kept among the tests: the stand-in's file says what it stands for, once.
        loaded = [] if said else [other for other in texts if other != path and any(re.search(r"(?<![\w])" + re.escape(name) + r"(?![\w])", text) for name in called(other))]
        tied = {other: bound_to(text, other) for other in loaded}
        for number, line in enumerate(lines, 1):
            part = None if number - 1 in quiet else replaced(" ".join(lines[number - 1:number + 1]) if line.rstrip().endswith(("(", ",")) else line, whole, bare, functions, local)
            if part:
                found.append((path, number, line.strip(), "", why_refused(part, said, allowed)))
                continue
            if not FAKING.search(line) or number - 1 in quiet:
                continue
            lent = lent_to(line, loaded, tied, texts)
            sources = [(other, each) for other in lent for each in ([other] if says[other] else passed_on(other, texts, says))]
            if lent and not sources:
                used.setdefault(lent[0], f"{path}:{number}")       # a stand-in of a helper that says nothing of it: refused once, at the helper
                continue
            mine_, by = (said, "") if said else ([name for _other, each in sources for name in says[each]], " (" + "; ".join(
                f"as {each} says, which {'this file' if other == each else other} loads" for other, each in dict.fromkeys(sources)) + ")")
            why = why_refused(None, mine_, allowed)
            found.append((path, number, line.strip(), "" if why else "; ".join(dict.fromkeys(mine_)) + by, why))
    refused = {path for path, *_rest, why in found if why}
    return found + [(helper, 0, "", "", f"{user} uses a stand-in it holds, and it carries no `kd-fake: WHAT` line: the line says what the stand-in stands in "
                     "for, or the stand-in is taken out") for helper, user in sorted(used.items()) if helper not in refused], allowed


def passed_on(helper, texts, says):
    """The files whose stand-in a helper with no `kd-fake` line of its own only loads and hands on, each carrying its own line: none where a line of the
    helper makes a stand-in of its own, which it must then say. The gate's words: a file that only loads a stand-in needs no line of its own."""
    text = texts[helper]
    loaded = [other for other in texts if other != helper and says[other] and any(names_part(text, name) for name in called(other))]
    tied, quiet, sources = {other: bound_to(text, other) for other in loaded}, {each for mark in marks(text, []) for each in (mark["at"], *mark["more"])}, []
    for number, line in enumerate(text.splitlines()):
        if number in quiet or not FAKING.search(line):
            continue
        lent = lent_to(line, loaded, tied, texts)
        if not lent:
            return []
        sources += lent
    return list(dict.fromkeys(sources))


PATCHING = re.compile(r"\b(?:patch(?:\.object|\.dict|\.multiple)?|setattr|jest\.mock|vi\.mock|mock\.module|proxyquire|rewire|td\.replace)\s*(\(.*)")


def replaced(line, whole, bare, functions, local):
    """The part of the project a line replaces, or None: by what the line does, not by its words. Read, as text: a patch of it (`patch("pkg.mod.f")`,
    `patch.object(mod, ...)`, `setattr(mod, ...)`, `monkeypatch.setattr`, `jest.mock("./mod")` and the like, its first words); `sys.modules[...] =`
    naming it; an assignment to one of its attributes (`mod.f = ...`); a class whose base is one of its classes; and a callable passed under a keyword
    that is one of its functions' names, as a `lambda` or a function the test file defines (`save=lambda r: None`, `save=keep`). Calling or building
    the real thing is none."""
    named = lambda words: next((name for name in sorted(whole, key=len, reverse=True) if names_part(words, name)), None) or next(   # noqa: E731
        (name for name in sorted(bare, key=len, reverse=True) if uses(words, name)), None)
    patched, assigned, defined = PATCHING.search(line), re.match(r"\s*([\w.]+)\.\w+\s*=(?!=)", line), CLASS.match(line)
    if patched and named(patched.group(1)):
        return named(patched.group(1))
    if re.search(r"\bsys\.modules\s*\[", line) and named(line):
        return named(line)
    if assigned and (assigned.group(1) in whole or assigned.group(1) in bare):
        return assigned.group(1)
    if defined and defined.group(2) and named(defined.group(2).strip("()") + "."):
        return named(defined.group(2).strip("()") + ".")
    inside = line.partition("(")[2]
    keyword = next(((name, value) for name, value in re.findall(r"\b(\w+)\s*=\s*(lambda\b|\w+)", inside) if name in functions and (value == "lambda" or value in local)), None)
    return f"{functions[keyword[0]]}.{keyword[0]}" if keyword else None


def project_functions(read, machine):
    """{a function's name: the module of the project's code (not the tests) that defines it, by its path without its ending, with dots}."""
    found = {}
    for path in code_files(read, machine):
        for python, script in re.findall(r"^\s*(?:async\s+)?def\s+(\w+)|^\s*(?:export\s+)?function\s+(\w+)", text_of(read, path) or "", re.M):
            found.setdefault(python or script, path.rsplit(".", 1)[0].replace("/", "."))
    return found


def step_tests(read, machine, kept):
    """The files among the tests the open step added or changed; none where no step is open."""
    number = next((number for number, step in kept.get("steps", {}).items() if not step.get("commit")), None)
    if number is None:
        return set()
    return {path for path, how in changed(machine, kept["steps"][number]["base"], tree(read, machine)).items() if how != "D" and among_tests(path)}


def outside(said, parts):
    """Whether a file's `kd-fake` lines name something outside the project: a fake of the outside world, whose classes may share a name with ours."""
    return any(not own_named(each, parts) for each in said)


def where_(path, number, line):
    """Where a line of the fake list stands: the file and line with its words, or the file alone where the finding is the file's."""
    return f"{path}:{number} `{line}`" if number else path


def lent_to(line, loaded, tied, texts):
    """The files among the tests, loaded by this one, that a line's stand-in comes from: it names the file, or each word of faking on it is a name bound
    to what the file holds, or a word of that file's own."""
    words = {word for word in re.findall(r"\w+", line) if FAKING.search(word)}
    return [other for other in loaded if any(names_part(line, name) for name in called(other))
            or (words and all(word in tied[other] or re.search(r"(?<![\w])" + re.escape(word) + r"(?![\w])", texts[other]) for word in words))]


CLASS = re.compile(r"^\s*(?:export\s+)?class\s+([A-Za-z_]\w*)\s*(\([^)]*\)|extends\s+[\w.]+)?", re.M)


def project_classes(read, machine):
    """{a class's name: the file of the project's code (not the tests) that defines it}, by the words `class NAME`."""
    found = {}
    for path in code_files(read, machine):
        for name, _base in CLASS.findall(text_of(read, path) or ""):
            found.setdefault(name, path)
    return found


def classes_of_own(path, text, classes):
    """[(the file, the line's number, the line, '', why)] for each class a file among the tests defines under the name of a class of the project's code:
    a stand-in by its shape. A test case and an exception (a class whose base names a test, an exception or an error) are none; and the fake list asks
    it only of a file the step added or changed that carries no `kd-fake` line naming something outside the project. Met in three paid runs of three:
    a helper's `Refused` refused against the product's `records.Refused`, and step 1's code renamed to get past it."""
    found = []
    for at, line in enumerate(text.splitlines(), 1):
        defined = CLASS.match(line)
        if defined and defined.group(1) in classes and not re.search(r"test|exception|error", defined.group(2) or "", re.I):
            found.append((path, at, line.strip(), "", f"a stand-in for your own part {defined.group(1)} (a class of {classes[defined.group(1)]}): the test runs "
                          "against the real part; a helper's class that only shares a name is renamed in the test"))
    return found


def why_refused(part, mine, allowed):
    """Why a line of the tests that fakes something is refused, or '': it names a part of the project, or its file does not say what it stands for."""
    if part:
        return (f"it replaces `{part}`, a part of this project: nothing of the slice is faked. The test runs against the real part, in at the product's real "
                "entry, and only the wire to an outside system is stood in for")
    if not mine:
        return ("the file does not say what it stands for: a line `kd-fake: WHAT` says it (the design's `Faked:` line names "
                + (", ".join(allowed) or "nothing") + "), or the fake is taken out. A file that only loads a stand-in kept among the tests needs no line of its own: "
                "the stand-in's own file carries it")
    return ""


def own_parts(read, machine):
    """{"parts": [(a part of the design as `C1 (Renewal)`, the words of its title)], "modules": the project's modules by path, with slashes and with dots,
    "bare": their own names}: what a stand-in of the build's own may not stand for."""
    whole, bare = own_modules(read, machine)
    titled = [(f"{name} ({title})", title_words(title)) for name, (title, _side, _may) in parts_of(read).items()]
    return {"parts": [each for each in titled if each[1]], "modules": sorted(whole, key=len, reverse=True), "bare": sorted(bare, key=len, reverse=True)}


def title_words(words):
    return {singular(word) for word in re.findall(r"[a-z]+", words.lower()) if word not in ("and", "the", "of", "a", "an", "its", "their")}


def own_named(said, parts):
    """The project's own parts a `kd-fake:` mark's words name: a part of the design, where one thing the mark names (its words split at commas and
    joining words) holds every word of the part's title; a module, by its path, or by its own name written as code (in backticks, or with its ending)."""
    found = []
    for thing in re.split(r"[,;&+]|\b(?:and|or|with|plus)\b", said, flags=re.I):
        words = title_words(thing)
        whole = [(len(title), name) for name, title in parts["parts"] if title <= words]
        if whole:
            found.append(max(whole)[1])
    found += [name for name in parts["modules"] if re.search(r"(?<![\w./])" + re.escape(name) + r"(?![\w/])", said)]
    found += [name for name in parts["bare"] if re.search(r"`" + re.escape(name) + r"(?:\.\w+)?`|(?<![\w./])" + re.escape(name) + r"\.(?:py|js|ts|go|rb|rs)\b", said)]
    return list(dict.fromkeys(found))


def marks_of_own(path, text, held, parts):
    """[(the file, the mark's line number, the line, '', why)] for each `kd-fake:` mark that names one of the project's own parts, however its stand-in
    is handed to the code. What else a mark says is the build's own description, and let be."""
    found, lines = [], text.splitlines()
    for mark in held:
        named = own_named(mark["said"], parts) if mark["kind"] == "fake" else []
        if named:
            found.append((path, mark["at"] + 1, lines[mark["at"]].strip(), "", f"a stand-in for your own part {' and '.join(named)}: the test runs against the real "
                          "part; where the design means it to be faked, or is wrong, that is the design's to settle: `gap ROW design what must be faked and why`"))
    return found


def bound_to(text, other):
    """The names a file binds to a stand-in kept among the tests that it loads: what a line that reaches the stand-in, or a name already bound to it,
    imports, assigns or takes `as`. Such a name stands for what the stand-in's file says, whatever words it is written with (`payright_fake`)."""
    tied, lines = set(), text.splitlines()
    while True:
        before = len(tied)
        for line in lines:
            names = bound_on(line)
            if any(names_part(line, name) for name in called(other)) or (set(re.findall(r"\w+", line)) - names) & tied:
                tied |= names
        if len(tied) == before:
            return tied


ASSIGNED = re.compile(r"\s*(?:(?:const|let|var|val|my|local|auto|final)\s+)?(?:[\w.]+\.)?(\w+)\s*(?::[^=]*)?=(?!=)")
IMPORTED = re.compile(r"^\s*from\s+\S+\s+import\s+(.*)$|^\s*import\s+(.*?)\s+from\b")


def bound_on(line):
    """The names a line binds: what it assigns, takes `as`, or imports by name (`from x import A, B`, `import { A } from`)."""
    names = set(re.findall(r"\bas\s+(\w+)", line))
    target, taken = ASSIGNED.match(line), IMPORTED.match(line)
    if target:
        names.add(target.group(1))
    if taken:
        names |= set(re.findall(r"\w+", taken.group(1) or taken.group(2))) - {"as"}
    return names


def say_fakes(read, machine, kept, out):
    found, allowed = fakes(read, machine, kept)
    print("The design's `Faked:` line names: " + (", ".join(allowed) or "nothing") + f". {len(found)} lines of the tests fake, stub or replace something:", file=out)
    for path, number, line, stands, why in found:
        print(f"- {'REFUSED' if why else 'at the wire'}: {where_(path, number, line)}: " + (why or f"stands for {stands}"), file=out)
    print("Found by the words a fake is written with, in the files among the tests. Not found here: a fake written with none of those words, "
          "which the audit shows as a criterion held by nothing, and the readers find.", file=out)
    return 1 if any(why for *_rest, why in found) else 0


# --- a check loosened, and comments over the code: read by the gate at every step, and by the pilot's runner ---------------------

def lines_changed(machine, old, new, path):
    """([(number from 1, a line a file gained)], [(number from 1 at `old`, a line it lost)]) between two trees, read from git's diff."""
    code, said = machine.git("diff", "-U0", "--no-color", "--no-renames", "--no-ext-diff", "--no-textconv", old, new, "--", path)
    if code != 0:
        raise Refused(f"git could not say what changed in {path} ({last(said)}): it is put right in the build's worktree, and the command run again")
    gained, lost, at_old, at_new = [], [], None, None
    for line in said.split("\n"):
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@", line)
        if hunk:
            at_old, at_new = int(hunk.group(1)), int(hunk.group(2))
        elif at_new is not None and line.startswith("+"):
            gained.append((at_new, line[1:].rstrip("\r")))
            at_new += 1
        elif at_old is not None and line.startswith("-"):
            lost.append((at_old, line[1:].rstrip("\r")))
            at_old += 1
    return gained, lost


def text_at(machine, treeish, path):
    """A file's lines as a tree or commit holds them, [] where it holds none or no text: read by `git grep`, which numbers every line, blank ones too."""
    _code, said = machine.git("grep", "-I", "-n", "-z", "--no-color", "-e", "", treeish, "--", path)
    found = {}
    for each in said.split("\n"):
        parts = each.split("\0")
        if len(parts) == 3 and parts[1].isdigit():
            found[int(parts[1])] = parts[2].rstrip("\r")
    return [found.get(number, "") for number in range(1, max(found, default=0) + 1)]


def net(gained, lost):
    """The lines gained and lost less those only moved: a line gained whose words were lost elsewhere in the same diff is neither."""
    left = collections.Counter(text.strip() for _n, text in lost)
    kept = collections.Counter(text.strip() for _n, text in gained)
    moved = left & kept
    out_gained, out_lost, seen_g, seen_l = [], [], collections.Counter(), collections.Counter()
    for number, text in gained:
        seen_g[text.strip()] += 1
        if seen_g[text.strip()] > moved[text.strip()]:
            out_gained.append((number, text))
    for number, text in lost:
        seen_l[text.strip()] += 1
        if seen_l[text.strip()] > moved[text.strip()]:
            out_lost.append((number, text))
    return out_gained, out_lost


def silenced(text):
    """The mark a line carries that tells a tool to pass over what it would refuse, from the mark to the line's end, or ''."""
    found = SILENCES.search(text)
    return " ".join(CLOSES.sub("", text[found.start():]).split()) if found else ""


def tool_section(path, lines, at):
    """The section of a manifest a line (from 0) sits in where it holds a tool's settings, as the manifest names it, or '': a TOML manifest by the
    table above the line (`[tool.…]` but a table of packages, `[lints]`, `[workspace.lints]`), a JSON one by the key of the outermost object the line
    is under (`JSON_TOOLS`). Read as text; another kind of manifest has no section read here."""
    if path.endswith(".toml"):
        for line in reversed(lines[:at + 1]):
            header = re.match(r"\s*\[\[?\s*([\w.\-\"' ]+?)\s*\]\]?\s*(#.*)?$", line)
            if header:
                parts = [part.strip().strip("\"'") for part in header.group(1).split(".")]
                tool = (parts[0] == "tool" and not PACKAGES & set(parts)) or parts[0] == "lints" or parts[:2] == ["workspace", "lints"]
                return f"[{header.group(1)}]" if tool else ""
        return ""
    if path.endswith((".json", ".jsonc")):
        keys = [(len(found.group(1)), found.group(2), number) for number, line in enumerate(lines) for found in [re.match(r'(\s*)"([^"]+)"\s*:', line)] if found]
        top = min((depth for depth, _key, _n in keys), default=0)
        name = next((key for depth, key, number in reversed(keys) if number <= at and depth == top), "")
        return f'"{name}"' if name in JSON_TOOLS else ""
    return ""


def checked_by(read):
    """The files of the project the stack's check command names (`sh check.sh`): what it runs is a tool's settings too."""
    try:
        command = start.command_of(read, "check")
    except (KeyError, TypeError, AttributeError):
        return set()
    return {word.strip("'\"").removeprefix("./") for word in command.split()}


def loosened(read, machine, kept, base, now, moved):
    """What the step did that lets a check pass over something, read from its diff, one finding a line: [{kind, file, line, said, where}].
    `mark`: a code file gained a line carrying a mark of `SILENCES`, and the project's diff holds more lines with that mark than it lost (so a mark
    there at the base and only moved, within a file or to another, is none); every added line carrying it is named. `ignore`: an ignore file
    (`IGNORE_FILES`) gained a line, but a comment, a `!` that takes a path back in, and a path under the folder the register's `data` names.
    `settings`: a file of a tool's settings (`TOOL_FILES`, or a file the stack's check command names) gained or lost a line, or was added or taken
    out whole (`line` None); or a manifest's tool section did (`where`). A line taken out is numbered as it stood at the base. A line only moved within
    an ignore file or a file of settings is none. What the scripts draw (`.kd/`) is no file of a tool's, and what step 0 committed is the base: neither is a finding."""
    data = ((kept.get("entries") or {}).get("data") or {}).get("value", "").strip().strip("/")
    checks, found, marks = checked_by(read), [], {}
    for path, how in sorted(moved.items()):
        name = path.rsplit("/", 1)[-1]
        settings, ignore = bool(TOOL_FILES.search(path)) or path in checks, bool(IGNORE_FILES.search(path))
        manifest, code = name in stack.MANIFESTS, not no_code(read, path)
        if not (settings or ignore or manifest or code):
            continue
        if settings and how in ("A", "D"):
            found.append({"kind": "settings", "file": path, "line": None, "said": "added" if how == "A" else "taken out", "where": ""})
            continue
        gained, lost = lines_changed(machine, base, now, path)
        if not (settings or ignore or manifest):
            for number, text in gained:
                if silenced(text):
                    marks.setdefault(silenced(text), [[], []])[0].append({"kind": "mark", "file": path, "line": number, "said": text.strip(), "where": silenced(text)})
            for _number, text in lost:
                if silenced(text):
                    marks.setdefault(silenced(text), [[], []])[1].append(text.strip())
            continue
        gained, lost = net(gained, lost)
        if ignore:
            for number, text in gained:
                line = text.strip()
                under = data and (line.lstrip("/").rstrip("/") == data or line.lstrip("/").startswith(data + "/"))
                if line and not line.startswith(("#", "!")) and not under:
                    found.append({"kind": "ignore", "file": path, "line": number, "said": line, "where": ""})
            continue
        now_lines, base_lines = (lines_in(text_of(read, path) or ""), text_at(machine, base, path)) if manifest else ([], [])
        for lines, changes, how_ in ((now_lines, gained, "added"), (base_lines, lost, "taken out")):
            for number, text in changes:
                where = tool_section(path, lines, number - 1) if manifest else ""
                if text.strip() and (settings or where):
                    found.append({"kind": "settings", "file": path, "line": number, "said": text.strip(), "where": where, "how": how_})
    for added, taken in marks.values():
        left = collections.Counter(taken)
        for each in list(added):          # a line moved whole, within its file or to another, is none
            if left[each["said"]]:
                left[each["said"]] -= 1
                added.remove(each)
        if len(added) > sum(left.values()):         # a line that kept its mark and changed is none; a mark more than the step took out is new
            found += added
    return sorted(found, key=lambda each: (each["file"], each["line"] or 0))


MEND = ("the code is mended so the check passes; where the check is wrong for this code, that is not the builder's to settle: "
        "`gap ROW stack what the check refuses and why it is wrong here`")


# A line of a tool's settings or of the workflow a row needs (it says what the build, the checks or the workflow run, or how often) is the stack's, as
# step 0 lays what the stack says: met in two real builds, 2026-12-22, where three sessions in turn met this refusal and worked around it.
SETTINGS_SAID = "is the stack stage's to settle"
SETTINGS_MEND = ("the code is mended so the check passes; where a row of the step needs the line (what the build, the checks or the workflow run, or how "
                 f"often), it {SETTINGS_SAID}: `gap ROW stack <what the row needs, and what the stack runs>`, asked once. The planner settles it in the plan, "
                 "and the line goes in once the stack says it; until then it is not worked around, and no other session tries it again")


def host_red_in(kept, number, held):
    """Whether the step is a fix of a red round of the pull request's check, its red the code host's (`red SLICE --check red-R:1` where nothing here shows
    it): the one step whose workflow may change."""
    return any(each.get("what") == "red" and each.get("shown") == BY_HOST and each.get("step") == number
               for row in held.get("rows", []) for each in (register.row(kept, row) or {"stamps": []})["stamps"])


def workflow_mended(read, kept, number, held, found):
    """The findings of `loosened` less the lines of the workflow (`.github/workflows/`) a fix of the code host's red changed, in that step alone: what
    failed there runs nowhere else, so the workflow is what is mended (met on 2026-12-14: a step of the workflow fetched what a private repository's
    checkout no longer let it). A workflow added or taken out whole, and a line taken out that runs the stack's check or test command, are still
    refused: the check the pull request runs is kept."""
    if not host_red_in(kept, number, held):
        return found
    commands = [each for each in (start.command_of(read, "check"), start.command_of(read, "test")) if each]
    return [each for each in found if not (each["kind"] == "settings" and each["file"].startswith(".github/workflows/") and each["line"] is not None
                                           and not (each.get("how") != "added" and any(command in each["said"] for command in commands)))]


def restack_mended(read, kept, found):
    """The findings of `loosened` less every line of a tool's settings, the workflow's among them, where the stack's drawing is no longer the one step 0
    was proven on (`start.restacked`): the step lays what step 0 would to match the stack as it now stands, and its commit proves step 0 again
    (`step0_again`). Met in two real builds, 2026-12-22: a criterion asked a check at each build, the stack ran it once a slice, and three sessions met
    the gate's refusal of the workflow's line in turn; nothing let the stack, once settled, be laid mid-build."""
    if not start.restacked(read, kept):
        return found
    return [each for each in found if each["kind"] != "settings"]


def gate_loosened(read, machine, kept, number, held, moved, now):
    """No new mark that silences a check, no line added to an ignore file but under the register's `data`, no tool's settings edited (but the workflow's
    lines, in a fix of the code host's red: `workflow_mended`; and what step 0 lays, where the stack's drawing changed since it was proven:
    `restack_mended`)."""
    let = len(held.get("unmet", []))
    found = restack_mended(read, kept, workflow_mended(read, kept, number, held, excused(loosened(read, machine, kept, held["base"], now, moved), held)))
    return (said_loosened(kept, found),
            "no mark that silences a check was added, no ignore line but under the register's `data`, and no tool's settings were edited"
            + (f", but at most one mark naming its own rule for each of the {let} limits knowingly not met" if let else "")
            + ("; the stack's drawing changed since step 0 was proven, so the step lays what step 0 would, and its commit proves step 0 again"
               if start.restacked(read, kept) else ""))


SETTINGS_REFUSED = "settings refused"      # on a step: what its commit last refused of a tool's settings, with the stack's mark then


def keep_refused(read, held, wrong):
    """A step's commit refused for a line of a tool's settings (`said_loosened`'s words) kept on the step with the stack's mark (`SETTINGS_REFUSED`),
    so that no session is started again on that refusal while the stack stands as it is (`conduct.left_open`); a commit refused otherwise, or made,
    takes it out. Whether the step's record changed."""
    lines = [each for each in wrong if SETTINGS_SAID in each]
    was = held.get(SETTINGS_REFUSED)
    if lines:
        held[SETTINGS_REFUSED] = {"at": start.now(), "said": lines[:5], "stack": start.stack_mark(read)}
    else:
        held.pop(SETTINGS_REFUSED, None)
    return bool(lines or was)


def step0_again(read, machine, kept, out):
    """Step 0's proofs made again at a step's commit, where the stack's drawing is no longer the one step 0 was proven on (`start.restacked`), with the
    words step 0 was proven with: '' where they hold or none is needed, else why not. The mark is kept anew by the commit (`kept_anew`)."""
    if not start.restacked(read, kept):
        return ""
    proved = (kept.get("step 0") or {}).get("proved with") or {}
    if not proved.get("test"):
        return ("the stack's drawing changed since step 0 was proven, and the register does not keep what step 0 was proven with: step 0 is proven again "
                "by the start's `step0` command, as it was, before this commit")
    said = io.StringIO()
    code = start.step0(read, machine, kept, *proved["test"], said, proved.get("integration"), proved.get("journey"), again=True)
    print("\n".join(f"  {line}" for line in said.getvalue().splitlines()), file=out)
    if code == 0:
        return ""
    kept.pop(register.REFUSED, None)
    register.save(read["register"], kept)
    wrong = [line[len("- NO: "):] for line in said.getvalue().splitlines() if line.startswith(("- NO: ", "- STOPS FOR THE OWNER: "))]
    return ("the stack's drawing changed since step 0 was proven, and step 0's proofs, made again on the step as it stands, say no: "
            + ("; ".join(wrong) or last(said.getvalue())) + ". What the step lays for the stack is put right, then the commit again")


def kept_anew(read, kept):
    """The stack's mark step 0 is now proven on, kept with it once the step's commit is made."""
    if start.restacked(read, kept):
        kept["step 0"]["stack"] = start.stack_mark(read)


def said_loosened(kept, found):
    """The gate's refusal of each finding of `loosened`, a line each: where, what was added, and what to do."""
    wrong = []
    for each in found:
        at = f"{each['file']}:{each['line']}" if each["line"] else each["file"]
        if each["kind"] == "mark":
            wrong.append(f"{at} adds `{each['where']}` (`{each['said'][:160]}`), a mark that tells a tool to pass over what it would refuse: {MEND}")
        elif each["kind"] == "ignore":
            data = ((kept.get("entries") or {}).get("data") or {}).get("value", "").strip().strip("/")
            wrong.append(f"{at} adds `{each['said']}`, and what an ignore file names is passed over by the checks (and by git, so by the gate's clean copy); "
                         + (f"only a path under `{data}/`, where the product keeps what it is given (the register's `data`), is added there by a step: "
                            if data else "the register names no `data` folder, so no step adds a line there: ") + MEND)
        elif each["line"] is None:
            wrong.append(f"{at}, a file of a tool's settings, is {each['said']} by the step: it is put back as it was; {SETTINGS_MEND}")
        else:
            where = f" (in {each['where']})" if each["where"] else ""
            said = (f"adds `{each['said'][:160]}` to a tool's settings{where}" if each["how"] == "added"
                    else f"takes `{each['said'][:160]}` out of a tool's settings{where} (line {each['line']} as the step found it)")
            wrong.append(f"{at if each['how'] == 'added' else each['file']} {said}: the settings are put back as they were; {SETTINGS_MEND}")
    return wrong


DOCSTRINGS = {**dict.fromkeys(("py", "pyi"), ('"""', "'''")), **dict.fromkeys("js jsx mjs cjs ts tsx mts cts java kt kts scala swift dart php groovy".split(), ("/**",))}


def docstrings(path, lines):
    """The numbers (from 0) of the lines of a docstring: a block opened at the start of a line by three quotes (Python), or by `/**`."""
    opens = DOCSTRINGS.get(path.rsplit(".", 1)[-1].lower() if "." in path.rsplit("/", 1)[-1] else "", ())
    found, closing = set(), None
    for at, line in enumerate(lines):
        bare = line.strip()
        if closing:
            found.add(at)
            closing = None if closing in bare else closing
            continue
        opener = next((each for each in opens if bare.startswith(each)), None)
        if opener:
            found.add(at)
            closes = "*/" if opener == "/**" else opener
            closing = None if closes in bare[len(opener):] else closes
    return found


def measured(path, lines):
    """({the numbers, from 1, of the lines that are all comment, a block comment's every line}, {the numbers of the lines counted}), or None for a kind
    of file whose comments are not known (`COMMENTS`). Neither counts a blank line, a docstring, a first line's shebang, an encoding line in the first
    two, nor the comments that open the file where one names a licence or a copyright."""
    quiet, known = comments(path, lines)
    if not known:
        return None
    blank = {at for at, line in enumerate(lines) if not line.strip()}
    left_out = docstrings(path, lines) | {at for at in (0, 1) if at < len(lines) and (at == 0 and lines[0].startswith("#!") or at in quiet and ENCODING.search(lines[at]))}
    top = []
    for at in range(len(lines)):
        if at in left_out or at in blank and not top:
            continue
        if at not in quiet or at in blank:
            break
        top.append(at)
    if any(LICENCE.search(lines[at]) for at in top):
        left_out |= set(top)
    counted = set(range(len(lines))) - blank - left_out
    return {at + 1 for at in quiet & counted}, {at + 1 for at in counted}


def comment_lines(path, lines):
    """([the numbers, from 1, of the comment lines], how many lines are counted), as `measured` takes them; None for a kind of file not known."""
    found = measured(path, lines)
    return None if found is None else (sorted(found[0]), len(found[1]))


def comment_counts(read, machine, base, now, moved):
    """({a code file the step added to: (the comment lines it added, the lines counted it added)}, the kinds of file left out, their comments not known).
    Code as the audit takes it, and not among the tests: what `no_code` leaves and `among_tests` does not take. Only the step's own lines: a comment
    that predated the step, taken out, changes nothing (met in the paid runs: docstrings deleted to come under the limit)."""
    found, unknown = {}, set()
    for path, how in sorted(moved.items()):
        if how not in ("A", "M") or among_tests(path) or no_code(read, path) or text_of(read, path) is None:
            continue
        counted = measured(path, lines_in(text_of(read, path)))
        if counted is None:
            unknown.add("." + path.rsplit(".", 1)[-1] if "." in path.rsplit("/", 1)[-1] else path.rsplit("/", 1)[-1])
            continue
        mine = set(added(machine, base, now, path))
        found[path] = (len(counted[0] & mine), len(counted[1] & mine))
    return found, sorted(unknown)


def share(comment, lines):
    return 100 * comment / lines if lines else 0.0


def gate_comments(read, machine, kept, number, held, moved, now):
    """Comment lines no more than `COMMENTS_AT_MOST` in a hundred of the lines of code the step added; docstrings and the tests are not counted."""
    found, unknown = comment_counts(read, machine, held["base"], now, moved)
    said, lines = sum(each[0] for each in found.values()), sum(each[1] for each in found.values())
    left = (f"; left out, a kind of file whose comments this script does not know: {', '.join(unknown)}" if unknown else "")
    most = ", ".join(f"{path} ({each[0]})" for path, each in sorted(found.items(), key=lambda item: -item[1][0])[:3] if each[0])
    figure = f"comments are {share(said, lines):.1f}% of the {lines} lines of code the step added"
    if said * 100 > COMMENTS_AT_MOST * lines:
        return [f"{figure}, over the limit of {COMMENTS_AT_MOST}%; the most are in {most}. A comment says only what the code cannot: a constraint elsewhere, "
                "an outside fault, a fragile invariant, an obvious way turned down; where one says what a thing is, the thing's name is changed to say it and "
                "the comment goes" + left], ""
    return [], f"{figure}, within {COMMENTS_AT_MOST}%" + left


# --- the import rule: who may import whom, from the design's parts, and no cycle when the code runs (`DECISIONS.md`, 108). Run by the gate
# at every step, and by the end's `imports` (`end.py`) once the slice stands ---------------------------------------------------------------

CODE_KINDS = {"py", "js", "jsx", "mjs", "cjs", "ts", "tsx", "go", "rs", "rb", "java", "kt", "php", "cs", "swift", "scala", "ex", "exs"}
TYPE_CHECKING = re.compile(r"^(typing\.)?TYPE_CHECKING$")


def code_files(read, machine, tests=False):
    """The project's files of code a person's product runs (or, with `tests`, those among the tests): not the plan's, the build's, a tool's or prose."""
    found = []
    for path in files(machine):
        if path.startswith(start.BUILDING + "/") or no_code(read, path) or path.rsplit(".", 1)[-1].lower() not in CODE_KINDS:
            continue
        if among_tests(path) == tests:
            found.append(path)
    return found


def singular(word):
    return word[:-1] if word.endswith("s") and len(word) > 3 else word


def parts_of(read):
    """{a part: (its title, its side, the parts it may import)}, from the design: what it `Uses:`, and the parts that implement a boundary it uses."""
    blocks = read["readiness"]["designed"]["blocks"]
    parts = {block["name"]: block for block in blocks if block["letter"] == "C"}
    implements = {name: set(re.findall(r"\b[A-Z]\d+\b", start.one(block, "Implements"))) for name, block in parts.items()}
    found = {}
    for name, block in parts.items():
        uses = set(re.findall(r"\b[A-Z]\d+\b", start.one(block, "Uses")))
        may = {name} | {each for each in uses if each in parts} | {other for other, boundaries in implements.items() if boundaries & uses}
        found[name] = (block["title"], start.one(block, "Side").split(":")[0].strip().lower(), may)
    return found


def part_of(path, parts):
    """The part a module belongs to: the one whose title holds its name; the wiring part for `__main__`; None where none, or more than one."""
    stem = pathlib.PurePosixPath(path).stem.lower()
    if stem == "__main__":
        wiring = [name for name, (_title, side, _may) in parts.items() if side == "wiring"]
        return wiring[0] if len(wiring) == 1 else None
    word = singular(stem)
    holding = [name for name, (title, _side, _may) in parts.items() if word in {singular(each) for each in re.findall(r"[a-z]+", title.lower())}]
    if len(holding) > 1:
        holding = [name for name in holding if singular(parts[name][0].lower()) == word]
    return holding[0] if len(holding) == 1 else None


def modules(paths):
    """{a module's dotted name: its file} of Python files."""
    held = {}
    for path in paths:
        dotted = path[:-3].replace("/", ".")
        held[dotted[: -len(".__init__")] if dotted.endswith(".__init__") else dotted] = path
    return held


def imported(path, text, running=False):
    """[(its line, a dotted name it imports)] of a Python file, relative imports made whole. `running`: only what is imported when the code runs,
    so not under `if TYPE_CHECKING:`."""
    found, package, tree = [], path[:-3].replace("/", ".").split(".")[:-1], ast.parse(text)
    skipped = {id(each) for node in ast.walk(tree) if running and isinstance(node, ast.If)
               and TYPE_CHECKING.match(ast.unparse(node.test)) for statement in node.body for each in ast.walk(statement)}
    for node in ast.walk(tree):
        if id(node) in skipped:
            continue
        if isinstance(node, ast.Import):
            found += [(node.lineno, alias.name) for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                base = ".".join(package[: len(package) - node.level + 1] + ([base] if base else []))
            found += [(node.lineno, f"{base}.{alias.name}" if base else alias.name) for alias in node.names] + [(node.lineno, base)]
    return found


def module_of(name, held):
    """The module of `held` a dotted name is, or is inside; None where it is none of the project's."""
    while name:
        if name in held:
            return name
        name = name.rpartition(".")[0]
    return None


def wrong_imports(read, paths):
    """([(file, line, the file it imports, its part, that file's part)] for each import the design does not let its part make; what was not read,
    a line each), over the Python files among `paths`."""
    parts, code = parts_of(read), [path for path in paths if path.endswith(".py")]
    held, wrong, not_read, said = modules(code), [], [], set()
    owner = {path: part_of(path, parts) for path in code}
    for path in code:
        if pathlib.PurePosixPath(path).name == "__init__.py":
            continue
        if owner[path] is None:
            not_read.append(f"{path} is no part of the design by its name: what it imports, and who imports it, is not held")
            continue
        try:
            found = imported(path, start.text_of(read, path) or "")
        except SyntaxError as error:
            not_read.append(f"{path} cannot be read as Python ({error.msg}): its imports are not held")
            continue
        for at, name in found:
            target = module_of(name, held)
            other = owner.get(held[target]) if target else None
            if other is not None and held[target] != path and (path, at, held[target]) not in said and other not in parts[owner[path]][2]:
                said.add((path, at, held[target]))
                wrong.append((path, at, held[target], owner[path], other))
    other_kinds = [path for path in paths if not path.endswith(".py")]
    if other_kinds:
        not_read.append(f"imports not read: no reader for this kind of code ({other_kinds[0]}{', ...' if len(other_kinds) > 1 else ''})")
    return wrong, not_read


def said_wrong_import(parts, path, at, target, own, other):
    """An import the design does not allow, said as the end and the gate both say it."""
    may = sorted(parts[own][2] - {own})
    return (f"{path}:{at} imports {target} ({other}, {parts[other][0]}), and the design does not let {own} ({parts[own][0]}) use {other} "
            f"(it uses {', '.join(may) or 'nothing'})")


def import_cycles(read, paths):
    """Each cycle of imports among the project's Python modules that is there when the code runs, once: [[(file, line, the file it imports), ...]],
    a cycle's files in the order they import each other, from the first by name."""
    code = [path for path in paths if path.endswith(".py")]
    held, edges = modules(code), {}
    for path in code:
        try:
            found = imported(path, start.text_of(read, path) or "", running=True)
        except SyntaxError:
            continue        # said by `wrong_imports`, where its part is known
        for at, name in found:
            target = module_of(name, held)
            if target and held[target] != path:
                edges.setdefault(path, {}).setdefault(held[target], at)
    cycles, seen = [], set()
    for first in sorted(edges):
        way = way_back(edges, first)
        if way and frozenset(way) not in seen:
            seen.add(frozenset(way))
            cycles.append([(path, edges[path][after], after) for path, after in zip(way, way[1:] + way[:1])])
    return cycles


def said_cycle(cycle):
    """An import cycle, said as the end and the gate both say it."""
    steps = [f"{path}:{at} imports {after}" for path, at, after in cycle]
    return f"an import cycle when the code runs: {', '.join(steps[:-1])}, and {steps[-1]}"


def way_back(edges, first):
    """The shortest way of imports from a file back to itself, as the files it passes through from it; [] where there is none."""
    came, queue = {}, [first]
    for path in queue:
        for after in sorted(edges.get(path, {})):
            if after == first:
                way = [path]
                while way[-1] != first:
                    way.append(came[way[-1]])
                return way[::-1]
            if after not in came:
                came[after] = path
                queue.append(after)
    return []


def gate_imports(read, machine, kept, number, held, moved, now):
    """Who may import whom, from the design's parts, and no import cycle when the code runs: the build's own import rule, at every step."""
    paths, parts = code_files(read, machine), parts_of(read)
    wrong, not_read = wrong_imports(read, paths)
    lines = [said_wrong_import(parts, *each) + ": the import is taken out, and what it needed is reached through a part it may use; where the design "
             "is wrong for this code, that is the design's: `gap ROW design what this code needs to import and why`" for each in wrong]
    lines += [said_cycle(cycle) + ": one of the imports is taken out, and what both need is put where each may import it, as the design's parts allow"
              for cycle in import_cycles(read, paths)]
    loose = [line.partition(" is no part")[0] for line in not_read if " is no part of the design" in line]
    rest = [line for line in not_read if " is no part of the design" not in line]
    return lines, (f"the {sum(path.endswith('.py') for path in paths)} Python modules of the code import only what the design's parts allow, and no import "
                   "makes a cycle when the code runs" + (f"; not held, as no part of the design has its name: {', '.join(loose)}" if loose else "")
                   + "".join(f"; {line}" for line in rest))


# --- the stack's check, run through this script, and the one earned exit from a limit of shape ----------------------------------------

SHAPE = ("complexity", "depth", "parameters", "a function", "a file", "a line", "cognitive complexity", "duplication")
UNMET_AT_MOST = 2          # limits knowingly not met in one step: more, and the step's shape is the matter, for planning
WHY_AT_LEAST = 8           # words of why a limit is not met: what was tried, and why no mend leaves the code clearer
# Why each limit is there, and what a mend of it is, said when `check` refuses on it: the purpose at the moment the limit bites, so that the code
# is made clearer and not only shorter. By the limits' names as the stack's own script names them; {n} is the number the stack gives.
PURPOSES = {
    "complexity": "more than {n} ways through one function are more than a reader holds at once, or its tests each reach: a mend takes a decision out "
                  "into a function whose name says what it decides, or turns a chain of cases into a table; a branch only moved, or conditions only joined into one, is none",
    "depth": "a block more than {n} deep hides which case a line is in: a mend returns early from a case that is done, or takes the inner block out into "
             "a function with a name of its own; the same nesting moved into a helper named for nothing is none",
    "parameters": "more than {n} usually means the function does two jobs, or that some of them are one thing the code has no name for yet: a mend splits "
                  "the job, or names the thing as a type of its own with a meaning in the product; packing them into a tuple or a dictionary to be unpacked again names nothing",
    "a function": "a function longer than {n} does more than its name says: a mend takes out a part that has a name of its own and could be read alone; "
                  "a cut at an arbitrary line, or a part named for where it was cut, is none",
    "a file": "a file longer than {n} lines holds more than one part a reader can name: a mend takes out a part that has a name of its own and could be read "
              "alone; a cut at an arbitrary line is none",
    "a line": "a mark or a quote is wrapped onto the next comment line, never cut; else a line longer than {n} is read by scrolling: a mend breaks it "
              "where its parts are, or names a part of it",
    "cognitive complexity": "a function scored over {n} is hard to follow from top to bottom: a mend takes the tangled part out into a function whose name "
                            "says what it does; a split at an arbitrary line is none",
    "duplication": "the same lines in two places are changed in one and forgotten in the other: a mend gives what they share one home and one name, where "
                   "both mean the same thing; where they only look alike, they stay apart",
    "an unused import": "an import nothing uses tells the reader the code needs what it does not: it is taken out",
    "a to-do": "a to-do is work the step says it has not done: it is done now, or the plan's lack is recorded with `gap`; it is not left in the code"}


def stack_limits(read):
    """{a limit's name: {kind, number, rules}} for each limit of a picked row of the stack that a file can break, as the start's proof of the limits
    reads them: a size limit's rules are the codes in the brackets after its number; another kind's, the codes in its limit's brackets, else those its
    row's tool cell names (where that cell may name a rule it does not take, as a reason)."""
    rows = stack.checks(read["stacked_"]) if read["stacked_"]["document"] else {}
    found = {}
    for kind, (with_, _command, limit) in rows.items():
        if kind not in start.PROVABLE or kind == "format" or re.match(r"not picked\b", with_, re.I):
            continue
        numbers, holders = stack.numbers(kind, limit), stack.holders(kind, limit)
        bracketed = " ".join(re.findall(r"[(\[]([^)\]]*)[)\]]", limit))
        for name in start.PROVABLE[kind]:
            held = holders.get(name, "") if kind == "size limits" else bracketed if start.RULE.search(bracketed) else with_
            rules = [] if stack.NOT_HELD.match(held) else list(dict.fromkeys(start.RULE.findall(held)))
            found[name] = {"kind": kind, "number": numbers.get(name), "rules": rules}
    return found


def said_limit(name, limit):
    return f"{name}" + (f" {limit['number']}" if limit.get("number") is not None else "") + (f" ({', '.join(limit['rules'])})" if limit["rules"] else "")


settings_given = start.settings_given         # each command run meanwhile given the register's made-up settings (`start.py`)


def code_hash(read, machine):
    """One mark of the project's code files as they stand (not the tests): whether a mend was tried between two runs of `check`."""
    whole = hashlib.sha256()
    for path in code_files(read, machine):
        whole.update(path.encode("utf-8") + b"\0" + (read["project"] / path).read_bytes() + b"\0")
    return whole.hexdigest()


def not_green(read, kept, number):
    """The tests seen red in this step that are not green as they stand."""
    reds = {each["test"] for row in kept["rows"] for each in row["stamps"] if each.get("what") == "red" and each.get("step") == number and each.get("test")}
    return [test for test in sorted(reds) if (read["project"] / test).is_file() and standing(read, kept, test) != "green"]


def run_check(read, machine, kept, out):
    """The stack's own check, run from the project with the made-up settings and recorded; where it refuses on a limit, each limit it names told with
    its purpose and what a mend is."""
    command = start.command_of(read, "check")
    if not command:
        raise Refused("the stack names no check command under `## Commands`: that goes back to the stack stage")
    code, said = machine.shell(command, timeout=WAIT)
    limits = stack_limits(read)
    named = [] if code == 0 else [name for name, each in limits.items() if any(re.search(rf"\b{re.escape(rule)}\b", said) for rule in each["rules"])]
    number = next((number for number, step in kept.get("steps", {}).items() if not step.get("commit")), None)
    (kept["steps"][number] if number else kept["step 0"]).setdefault("checks", []).append(
        {"at": start.now(), "passed": code == 0, "code": code_hash(read, machine), "limits": named})
    register.save(read["register"], kept)
    if code == 0:
        print(f"`{command}` passes, run with the register's made-up settings: recorded.", file=out)
        return 0
    print(f"`{command}` refuses:\n" + "\n".join(said.splitlines()[-60:]), file=out)
    for name in named:
        print(f"- {said_limit(name, limits[name])}: " + PURPOSES[name].format(n=limits[name]["number"]), file=out)
    sign = kept["entries"].get(ASSERTED, {}).get("value", "")
    if sign and re.search(sign, said, re.M):
        print("- a test failed inside the check: its data or the code is mended, whichever the plan says; nothing the product checks is taken out to fit "
              "a test's data", file=out)
    if wanted_setting(kept, said):
        print(f"- {wanted_setting(kept, said)}", file=out)
    if number and not_green(read, kept, number):
        print("While the row's tests are not all green, the limits of shape (the size limits, cognitive complexity and duplication) are mended once the "
              "row's test is green, with the tests green; what else it refuses is mended now.", file=out)
    print("Recorded. The code is mended so the check passes, and `check` run again.", file=out)
    return 1


def limit_named(words):
    """A limit as the stack's script names it, from the words given (`parameters`, `a function`, `function`)."""
    plain_ = " ".join(words.lower().split())
    return next((name for name in [*SHAPE, *PURPOSES] if plain_ in (name, name.removeprefix("a ").removeprefix("an "))), plain_)


def may_be_unmet(read, kept, number, held, row, name, path):
    """(the limit, the file as a path from the project's folder) where this limit may be knowingly not met in this file; else the refusal."""
    if row not in held["rows"]:
        raise Refused(f"{row} is not held by step {number} (it holds {', '.join(held['rows'])}): a limit is left unmet only for a row of the open step")
    if name not in SHAPE:
        raise Refused(f"'{name}' is no limit of shape: only the size limits (complexity, depth, parameters, a function, a file, a line), cognitive complexity and "
                      "duplication may be knowingly not met. Format, an unused import, a to-do, the tests, types, secrets, imports and cycles and coverage are "
                      "always mended: the code is mended so the check passes")
    limit = stack_limits(read).get(name)
    if not limit or not limit["rules"]:
        raise Refused(f"the stack's row names no rule for it ({name}), so no mark of the tool's can name it alone: the limit is the stack's to settle: "
                      f"`gap {row} stack what {name} refuses here and why no mend leaves the code clearer`")
    project = read["project"].resolve()
    whole = (project / path).resolve()
    if project not in whole.parents or not whole.is_file():
        raise Refused(f"there is no file '{path}' in the project: the file is given as its path, taken from the project's folder")
    path = whole.relative_to(project).as_posix()
    if among_tests(path):
        raise Refused(f"{path} is among the tests: a limit is left unmet only in the product's code, and the tests are mended")
    done = held.get("unmet", [])
    if any(each["limit"] == name and each["file"] == path for each in done):
        raise Refused(f"{name} is recorded already as knowingly not met in {path}: there is nothing more to record")
    if len(done) >= UNMET_AT_MOST:
        raise Refused(f"{len(done)} limits are knowingly not met in step {number} already, at most {UNMET_AT_MOST} in a step: where more will not be met, the step's "
                      "shape is the matter: `gap ROW design what the step's parts cannot hold and why`, or `gap ROW stack which limit is wrong for this code and why`")
    return limit, path


def tried(held, name):
    """Refuses a limit left unmet before `check` refused on it twice in this step, with the code changed between: a mend tried, and refused again."""
    refusals = [each for each in held.get("checks", []) if not each["passed"] and name in each["limits"]]
    if len(refusals) < 2:
        raise Refused(f"`check` has refused on {name} {len(refusals)} times in this step, and a limit is left unmet only after two, with a mend tried "
                      "between: the limit is mended first; `check` again")
    if len({each["code"] for each in refusals}) < 2:
        raise Refused(f"`check` refused on {name} {len(refusals)} times in this step, with the code the same each time: a mend is tried, and `check` again, "
                      "before the limit is left unmet")


def unmet(read, machine, kept, row, words, path, why, out):
    """One limit of shape knowingly not met in one file, and why: the one exit, earned by a mend tried and refused again."""
    number, held = open_step(kept)
    name = limit_named(words)
    limit, path = may_be_unmet(read, kept, number, held, row, name, path)
    tried(held, name)
    if len(why.split()) < WHY_AT_LEAST:
        raise Refused(f"why is said in {WHY_AT_LEAST} words or more: what was tried and why no mend leaves the code clearer")
    held.setdefault("unmet", []).append({"row": row, "limit": name, "file": path, "rules": limit["rules"], "why": " ".join(why.split()), "at": start.now()})
    register.save(read["register"], kept)
    print(f"{said_limit(name, limit)} is knowingly not met in {path}, for {row}: recorded, with why. The gate lets through one new mark of the tool's own "
          f"in {path} that names {' or '.join(limit['rules'])} and no other rule (as ruff writes it: `# noqa: {limit['rules'][0]}`), and refuses any other. "
          "It is drawn in the register, said at the gate, and listed at the slice's end for its readers.", file=out)
    return 0


def excused(found, held):
    """The findings of `loosened` less the marks the step's limits knowingly not met let through: one mark for each, in its file, naming only its rules."""
    left, open_ = [], list(held.get("unmet", []))
    for each in found:
        codes = set(start.RULE.findall(each["where"])) if each["kind"] == "mark" else set()
        match = next((one for one in open_ if one["file"] == each["file"] and codes and codes <= set(one["rules"])), None)
        if match:
            open_.remove(match)
        else:
            left.append(each)
    return left


def said_unmet(held):
    return [f"- {each['limit']} knowingly not met in {each['file']} ({each['row']}): {each['why']}" for each in held.get("unmet", [])]


# --- the gate ------------------------------------------------------------------------------------------------------------------

def gate_tests(read, machine, kept, number, held, moved, now):
    """Each test the step added has its red, whose content is its content now, and its green after it; and no test seen red in the step has left the project."""
    found, _helpers = tests(read, machine, kept)
    wrong = [f"{path} was removed, and it is a test an earlier step left: it is put back" for path, how in moved.items() if how == "D" and among_tests(path) and named_test(path)]
    wrong += gone_since_red(read, kept, number)
    wrong += asserting_less(read, machine, kept, held, moved)
    again = lambda path, was: f"resolve {was['on']} test {path}" if was.get("on") else f"red {path}"   # noqa: E731
    mine = [path for path in found if path in moved]
    waits = waiting(kept, number) if way_of(held) != "batch" else []
    for path in mine:
        mark, was, passed = found[path], seen(kept, path, "red"), seen(kept, path, "green")
        if isinstance(mark, str):
            wrong.append(f"{path}: {mark}")
        elif mark["row"] in waits and standing(read, kept, path) != "green":
            wrong.append(f"{path} is a test of {mark['row']}, which waits on a gap, and it is not green: it is taken out, with what was written for it, "
                         "since a test that fails cannot be committed")
        elif was is None:
            wrong.append(f"{path} has no recorded red: it is seen failing first (`red {path}`)")
        elif was["hash"] != content(read, kept, path):
            wrong.append(f"{path} is not the test that was seen red: its content changed since. It is put back, or seen red again as it stands (`{again(path, was)}`): "
                         "this script shows it red itself, and no code is taken out")
        elif passed is None or passed["n"] < was["n"]:
            wrong.append(f"{path} was seen red and never green: `green {path}`")
    return wrong, f"each of the {len(mine)} tests the step added or changed has its recorded red, on the content it has now, and its green"


def assertions(path, text):
    """How many things a test file asserts: Python's by its syntax tree (an `assert`, and a call whose name begins `assert` or `expect`), where it parses;
    another's, or one that does not parse, by the usual words of an assertion (`ASSERTS`) on its lines that are not all comment."""
    if path.endswith(".py"):
        try:
            tree_ = ast.parse(text)
        except (SyntaxError, ValueError):
            tree_ = None
        if tree_ is not None:
            called = lambda node: getattr(node.func, "attr", None) or getattr(node.func, "id", "") or ""     # noqa: E731
            return sum(1 for node in ast.walk(tree_) if isinstance(node, ast.Assert) or (isinstance(node, ast.Call) and called(node).lower().startswith(("assert", "expect"))))
    lines = lines_in(text)
    quiet, _known = comments(path, lines)
    return sum(len(ASSERTS.findall(without_comment(path, line))) for at, line in enumerate(lines) if at not in quiet)


def asserting_less(read, machine, kept, held, moved):
    """A refusal for each test file that carried a mark when the step began, that the step changed, and that asserts fewer things now than then: a test
    corrected keeps what it asserted (met at stage 22: a fix corrects a criterion's test that should have caught the finding)."""
    names, wrong = [row["name"] for row in kept["rows"]], []
    for path, how in sorted(moved.items()):
        if how != "M" or not among_tests(path):
            continue
        before = "\n".join(text_at(machine, held["base"], path))
        if not [mark for mark in marks(before, names) if mark["kind"] != "fake"]:
            continue
        was, now = assertions(path, before), assertions(path, text_of(read, path) or "")
        if now < was:
            wrong.append(f"{path} asserts {now} things where it asserted {was} when the step began (counted by "
                         + ("Python's syntax tree" if path.endswith(".py") else "the usual words of an assertion, a pattern") + "): a test corrected keeps what it "
                         "asserted, so what it asserted is put back beside what it asserts now")
    return wrong


def gone_since_red(read, kept, number):
    """A refusal for each test seen red in this step whose file is no longer in the project, but for a row that waits on a gap, whose tests are taken
    out. Met in the builder's paid runs: test files moved out of the project to get round the order of reds."""
    waits = waiting(kept, number)
    reds = {each["test"] for row in kept["rows"] if row["name"] not in waits for each in row["stamps"]
            if each.get("what") == "red" and each.get("step") == number and each.get("test")}
    return [f"{path} was seen red in this step and is no longer in the project: a test is never moved out of the project or set aside. "
            f"It is put back where it was, and made green (`green {path}`)" for path in sorted(reds) if not (read["project"] / path).is_file()]


def gate_names(read, machine, kept, number, held, moved, now):
    """Every row of the step is named by a test of its own (two may name it), and every test of the step names a row of the step or a branch of one."""
    found, helpers = tests(read, machine, kept)
    waits, wrong = waiting(kept, number), []
    holds = {}
    for path, mark in found.items():
        if isinstance(mark, dict) and mark["kind"] in OWN:
            holds.setdefault(mark["row"], []).append(path)
        if isinstance(mark, dict) and path in moved and not may_name(kept, held, mark["row"]):
            wrong.append(f"{path} names {mark['row']}, which step {number} does not hold: it names a row of this step, or is left for the step that holds that row")
    checked = []
    for row in held["rows"]:
        red_, _green = check_seen(kept, row, number)
        if red_ and not held_by_check(kept, row, number):
            wrong.append(f"{row} was seen red by the stack's check and never green: what it refuses is mended, then `green SLICE {CHECKED} {row}`")
        elif red_:
            checked.append(row)
        elif not holds.get(row) and row not in waits:
            wrong.append(f"{row} is named by no test: its reproduction is made a test and seen red (`kd-fixes: {row}`); or, where only the stack's check shows it "
                         f"(a lint line, a type error), `red SLICE {CHECKED} {row}`, the mend, and `green SLICE {CHECKED} {row}`" if way_of(held) == "fix" else
                         f"{row} is named by no test: its test is written and seen red (`kd-holds: {row}`), or what the plan lacks for it is recorded with the `gap` command")
    mine = [path for path in helpers if path in moved]
    corrected = sorted(path for path, mark in found.items() if isinstance(mark, dict) and path in moved and mark["row"] not in held["rows"] and mark["row"] in built_earlier(kept))
    if corrected and way_of(held) != "fix":
        held["corrected"] = corrected
    return wrong, ((f"CORRECTED in this step, tests of rows an earlier step built, for the slice's end to read: {', '.join(corrected)}; " if corrected and way_of(held) != "fix" else "")
                   + f"each of the step's {len(held['rows'])} rows is named by one test" + (f", but {', '.join(waits)}, which waits on a gap" if waits else "")
                   + (f" or held by the stack's check, seen red then green ({', '.join(checked)})" if checked else "")
                   + ", and every test names a row of the step or a branch of one" + (f"; taken as helpers, since they carry no mark and their names do not say test: {', '.join(mine)}" if mine else ""))


def defaulted(name):
    """The shapes of a read of the setting `name` with a fallback, as text: Python's `environ.get(NAME, x)`, `getenv(NAME, x)`, `... get(NAME) or x`;
    JavaScript's `process.env.NAME || x` and `?? x`, and the same by brackets."""
    quoted = r"""\(\s*["']""" + re.escape(name) + r"""["']\s*"""
    return re.compile(r"\b(?:environ\.get|getenv)" + quoted + r"(?:,|\)\s*or\b)|\bprocess\.env(?:\." + re.escape(name) + r"\b|\[\s*[\"']" + re.escape(name)
                      + r"[\"']\s*\])\s*(?:\|\||\?\?)")


def gate_defaults(read, machine, kept, number, held, moved, now):
    """No read of a made-up setting with a default in the product's code: a setting the product needs stops it at its start where it is missing. Met in
    the paid runs: an empty default given to a setting the product cannot run without, so that the earlier steps' tests started it without one."""
    names = sorted(start.made_up_settings(kept) or {})
    wrong = [f"{path}:{at} reads {name} with a default: a setting the product needs has no default; it stops at its start with the setting's name where it is "
             f"missing, and a test run by hand is given the made-up settings by `builder.py run SLICE -- COMMAND`"
             for path in code_files(read, machine) for at, line in enumerate(lines_in(text_of(read, path) or ""), 1) for name in names if defaulted(name).search(line)]
    return wrong, f"no setting of the register's `made-up-settings` ({', '.join(names) or 'none'}) is read with a default in the product's code"


READS_A_SETTING = re.compile(r"\bprocess\.env\b|\bos\.environ\b|\bgetenv\s*\(|\bENV\s*\[|\benv::var\b|\bDeno\.env\b|\bBun\.env\b|\benviron\b")
HOST = re.compile(r"https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def outside_hosts(read):
    """The hosts of the outside systems the plan's research names (each `https://HOST` its documents write), as text."""
    folder = read["folder"] / "006_research"
    texts = [path.read_text(encoding="utf-8", errors="replace") for path in sorted(folder.rglob("*.md"))] if folder.is_dir() else []
    return sorted({host.lower() for text in texts for host in HOST.findall(text)})


def gate_outside(read, machine, kept, number, held, moved, now):
    """No outside system's address written in the product's code but as the default of the setting that holds it: the product reaches an outside
    system through its address setting, so that a test and a stand-in put another address there. Met in the four arms' pass 3: a build wrote
    `const CARD_FORM = 'https://api.payright.example/card-form'` beside its address setting; its integration tests read the link and never followed
    it, its journeys intercepted that very address, all of them passed, and only the outside tests failed (15 of 36). The hosts are the plan's
    research's; a comment, a docstring and a line that reads a setting are passed over."""
    hosts = outside_hosts(read)
    wrong = []
    for path in code_files(read, machine) if hosts else []:
        whole = lines_in(text_of(read, path) or "")
        quiet = comments(path, whole)[0] | docstrings(path, whole)
        for at, line in enumerate(whole, 1):
            said = without_comment(path, line)
            if at - 1 in quiet:
                continue
            for host in hosts:
                written = r"(?<![\w.-])" + re.escape(host) + r"(?![\w-])"
                # Passed only as a setting's default, which the setting overrides (`process.env.PAYRIGHT_URL || 'https://HOST'`): a line that reads
                # some other setting and writes the address besides (a key read beside a fixed address) is no default of the address.
                default = READS_A_SETTING.pattern and re.search(r"(?:" + READS_A_SETTING.pattern + r")[^;\n]*?(?:\|\||\?\?|\bor\b|,)\s*[\"'`][^\"'`]*?" + written, said, re.I)
                if re.search(written, said, re.I) and not default:
                    wrong.append(f"{path}:{at} writes {host}, an outside system's address the plan's research names: the product reaches it through the "
                                 "setting that holds its address, so that a test or a stand-in can put another there; a test that reads or intercepts the "
                                 "address written here proves nothing of that setting")
    return wrong, f"no address of the {len(hosts)} outside hosts the plan's research names is written in the product's code but through its setting"


def wanted_setting(kept, said):
    """The line `check` and the gate add where a test failed for want of a setting: a `KeyError` of a name, or a made-up setting's name in the words."""
    names = sorted(start.made_up_settings(kept) or {})
    missing = list(dict.fromkeys(re.findall(r"KeyError: '([A-Za-z_][A-Za-z0-9_]*)'", said) + [name for name in names if name in said]))
    return (f"a test failed for want of a setting ({', '.join(missing)}): where the product needs it, a made-up value for it is written once in "
            "`made-up-settings` (`start.py set SLICE made-up-settings \"NAME=VALUE ...\"`); a command run by hand, the stack's tests among them, is given them "
            "by `builder.py run SLICE -- COMMAND`; the product keeps no default") if missing else ""


FIGURES_ALONE = re.compile(r"[\d\s.,:/-]+")
FIGURES_AT_LEAST = 5         # an example of figures alone is looked for from five figures: a lone 1, 12 or 2026 is in code for many reasons
CHARACTERS_AT_LEAST = 3      # and any other from three characters


def looked_for(value):
    """Whether an example's value is one the gate looks for in the product's code: long enough that it stands there for nothing but the example."""
    if len(value) < CHARACTERS_AT_LEAST:
        return False
    return not FIGURES_ALONE.fullmatch(value) or sum(each.isdigit() for each in value) >= FIGURES_AT_LEAST


def gate_examples(read, machine, kept, number, held, moved, now):
    """No example a page of the plan marks (`data-example`) is written in a line the step added to the product's code, but in a comment or a docstring.
    Met in the builder's paid runs: no one could tell a page's examples from its own words, and sentences of the plan's pages were typed whole."""
    screened = read["readiness"]["screened"]
    marked = {value: held for value, held in start.screens.examples(screened).items() if looked_for(value)} if screened.get("files") else {}
    wrong = []
    for path, lines in (code_lines(read, machine, held["base"], now)[0] if marked else {}).items():
        whole = lines_in(text_of(read, path) or "")
        quiet = comments(path, whole)[0] | docstrings(path, whole)
        for at, line in lines:
            if at - 1 in quiet:
                continue
            said = without_comment(path, line)
            for value, each in marked.items():
                if start.screens.standing(value).search(said):
                    wrong.append(f"{path}:{at} holds '{value}', the plan's example of {' / '.join(each['stands for'])}: the product shows its own data there, so that a test "
                                 "can put its own data in that place and no built file carries the example")
    return wrong, (f"no line the step added to the product's code holds one of the {len(marked)} examples the plan's pages mark" if marked
                   else "the plan's pages mark no example to look for in the product's code")


def gate_fakes(read, machine, kept, number, held, moved, now):
    found, allowed = fakes(read, machine, kept)
    return ([f"{where_(path, number, line)}: {why}" for path, number, line, _stands, why in found if why],
            f"{len(found)} lines of the tests fake something, none a stand-in for a part of the project (the design's `Faked:` line names " + (", ".join(allowed) or "nothing") + ")")


def gate_inner(read, machine, kept, number, held, moved, now):
    """The inner loop of the build's method (`DECISIONS.md`, 140, the owner's): a test of a branch (`kd-branch`) imports the code it checks, and the
    row's own test is the one that goes through the product. Refused: a `kd-branch` test file the step adds that drives the running product, by the
    audit's own reading (`integration_tests`). Only files the step adds: a test an earlier step committed is never refused after the fact."""
    marked = {path: mark for path, mark in tests(read, machine, kept)[0].items() if isinstance(mark, dict) and mark["kind"] == "branch" and moved.get(path) == "A"}
    through = integration_tests(read, machine, kept, read, now, list(marked)) if marked else {}
    return ([f"{path} is a test of a branch of {marked[path]['row']}, and it goes through the running product ({why}): a branch's test imports the code it "
             "checks and calls it directly, with what it needs made in the test (a fake of an outside system where one is faked), and the product as a "
             f"whole is left to the row's own test, marked `kd-holds: {marked[path]['row']}`" for path, why in sorted(through.items())],
            f"each of the {len(marked)} tests of a branch the step adds imports the code it checks, and none goes through the running product")


# --- the outer loop, the inner loop and the journeys, at the gate (the owner's method of 2026-12-17), where the stack picks a client --------------

def helpers_text(read, machine, path, among=None):
    """A test file's text with the text of each file among the tests it uses, however many lie between, read as `uses_of` reads them."""
    among = [each for each in files(machine) if among_tests(each)] if among is None else among
    seen, todo = {}, [path]
    while todo:
        each = todo.pop()
        if each in seen:
            continue
        seen[each] = text_of(read, each) or ""
        todo += [other for other, _names in uses_of(each, seen[each], among)]
    return "\n".join(seen.values())


def names_pick(text, pick):
    return any(re.search(r"(?<![\w.@/-])" + re.escape(name) + r"(?![\w-])", text) for name in pick["names"])


def gate_outer(read, machine, kept, number, held, moved, now):
    """The outer loop: each row's own test (`kd-holds`) the step adds goes through the product (`integration_tests`), and it, or a helper it uses,
    names the stack's integration client. Only where the stack picks one; only files the step adds."""
    client = start.client_of(read)
    if not client:
        return [], ""
    marked = {path: mark for path, mark in tests(read, machine, kept)[0].items() if isinstance(mark, dict) and mark["kind"] == "holds" and moved.get(path) == "A"}
    through = integration_tests(read, machine, kept, read, now, list(marked)) if marked else {}
    wrong = [f"{path} is {marked[path]['row']}'s own test and imports the code without going through the product: the row's own test speaks to the product "
             f"whole with {client['pick']}; what it imports now is a unit test of it, marked `kd-branch: {marked[path]['row']}: ...`" for path in sorted(marked) if path not in through]
    among = [each for each in files(machine) if among_tests(each)]
    wrong += [f"{path} goes through the product and neither it nor a helper it uses names the stack's integration client ({client['pick']}): a row's own test "
              f"speaks to the product with it" for path in sorted(through) if not names_pick(helpers_text(read, machine, path, among), client)]
    return wrong, f"each of the {len(marked)} rows' own tests the step adds goes through the product with {client['pick']}"


UNIT_FLOOR = 80             # percent of the lines a step adds or changes that its unit tests run, where the stack sets no other (decision 141)
UNIT_FLOOR_SAID = re.compile(r"\bunit\b[^|%]*?(\d+(?:\.\d+)?)\s*%", re.I)


def unit_floor(read):
    """(the floor, where it comes from): the stack's row of the coverage of changed lines may carry `unit 85%` in its last cell; a number under 80 is
    taken only with `looser: <why>` in that row, as the other limits are; else 80."""
    rows = stack.checks(read["stacked_"]) if read["stacked_"].get("document") else {}
    with_, command, limit = rows.get("coverage of changed lines", ("", "", ""))
    said = UNIT_FLOOR_SAID.search(limit)
    if not said:
        return UNIT_FLOOR, "the build's own"
    number = float(said.group(1))
    if number < UNIT_FLOOR and not stack.LOOSER.search(" ".join((with_, command, limit))):
        return UNIT_FLOOR, f"the build's own: the stack's {number:g}% is looser and says no why"
    return number, "the stack's"


def unit_lines(read, machine, kept, number, held, now, apart=None):
    """(why the gate refuses, or ''; the line said) of the floor by lines (decision 141, the owner's): the unit test files, each run alone by
    `test-one-covered` on the step as it stands, run at least the floor of the lines of product code the step adds or changes, whichever unit test
    reaches them, directly or through what consumes them. A line no report names is not counted (a declaration, a blank, a closing bracket), but a file
    no unit test's report names counts every line the step gave it. A file recorded with `whole` (the lines only the product whole reaches, and why)
    leaves its lines no unit test runs out of the share, counted and kept. Only where the stack picks the client and `test-one-covered` is written:
    else nothing is held, and said so. Run at the gate, after its tests: the lines are the step's own and the unit files' coverage is had in their
    runs alone, as the audit's map has it, with no session. `apart` ({a file: why}), the files the script itself leaves to the product whole (the
    principles way's entry points: the start file, the serving module, the composition root), counted apart as a `whole` is, with no exception."""
    apart = apart or {}
    if not start.client_of(read):
        return "", ""
    value, why = covered_entry(read, kept)
    if not value:
        held["unit lines"] = {"not held": why}
        return "", f"the floor of the lines unit tests run is not held: {why}"
    gained, _left = code_lines(read, machine, held["base"], now)
    gained = {path: lines for path, lines in gained.items() if path.rsplit(".", 1)[-1].lower() in CODE_KINDS
              and [line for _at, line in lines if line.strip()]}
    if not gained:
        held["unit lines"] = {"run": 0, "of": 0}
        return "", "the step adds or changes no line of the product's code"
    tests = [path for path in test_files(read, machine, kept, read, now)]
    through = integration_tests(read, machine, kept, read, now, tests)
    units = [path for path in tests if path not in through]
    ran = {}
    with tempfile.TemporaryDirectory(prefix="kd-unit-lines-") as folder:
        for at, test in enumerate(units):
            out = pathlib.Path(folder) / str(at)
            out.mkdir()
            machine.shell(placed(value, test, out), timeout=WAIT)
            for path, lines in lcov(reports(out) or "", read["project"]).items():
                into = ran.setdefault(path, {})
                for line, hits in lines.items():
                    into[line] = into.get(line, 0) + hits
    whole = {each["file"]: each for each in held.get("whole", [])}
    run, missed, left_whole, left_apart = 0, {}, {}, {}
    for path, lines in gained.items():
        named = ran.get(path)
        for at, line in lines:
            if not line.strip():
                continue
            if named is None or at in named:
                hit = bool(named) and named.get(at, 0) > 0
                if hit:
                    run += 1
                elif path in whole:
                    left_whole[path] = left_whole.get(path, 0) + 1
                elif path in apart:
                    left_apart[path] = left_apart.get(path, 0) + 1
                else:
                    missed[path] = missed.get(path, 0) + 1
    counted = run + sum(missed.values())
    share = 100.0 * run / counted if counted else 100.0
    floor, whose = unit_floor(read)
    held["unit lines"] = {"run": run, "of": counted, "floor": floor, "missed": missed,
                          "whole": [{"file": path, "lines": count, "why": whole[path]["why"]} for path, count in left_whole.items()],
                          **({"entry points": [{"file": path, "lines": count, "why": apart[path]} for path, count in left_apart.items()]} if apart else {})}
    said = (f"unit tests run {run} of the {counted} lines the step adds or changes ({share:.0f}%; the floor {floor:g}%, {whose})"
            + (f"; {sum(left_whole.values())} lines left to the product whole, each file with its why ({', '.join(left_whole)})" if left_whole else "")
            + (f"; {sum(left_apart.values())} lines of the entry points left to the product whole by the script ({', '.join(left_apart)})" if left_apart else ""))
    if share + 1e-9 >= floor:
        return "", said
    return (f"{said}: under the floor. The lines no unit test runs, by file: " + ", ".join(f"{path} ({count})" for path, count in sorted(missed.items()))
            + ". A unit test of the behaviour they hold, seen red first, imports the code it checks and starts nothing; where a line only the product "
            "whole reaches (the file that starts and wires it), `whole SLICE FILE WHY` records why, and it is counted apart"), said


def whole(read, machine, kept, path, why, out):
    """A file of the product whose lines the open step adds that only the product whole reaches (the file that starts and wires it): recorded with
    why, eight words or more, so that the floor of the lines unit tests run leaves them out, counted, kept in the step's record and in the pull
    request's text. The one exit from the floor: read, never hidden."""
    number, held = open_step(kept)
    project = read["project"].resolve()
    target = (project / path).resolve()
    if project not in target.parents or not target.is_file() or among_tests(start.relative(read, target)):
        raise Refused(f"'{path}' is no file of the product's code in the project: `whole` names a file the step adds or changes, from the project's folder")
    if len(why.split()) < WHY_AT_LEAST:
        raise Refused(f"why its lines are reached only through the product whole is said in {WHY_AT_LEAST} words or more: what the file does, and why no "
                      "unit test reaches it")
    name = start.relative(read, target)
    held["whole"] = [each for each in held.get("whole", []) if each["file"] != name] + [{"file": name, "why": why.strip(), "at": start.now()}]
    register.save(read["register"], kept)
    print(f"recorded: the lines of {name} that no unit test runs are left to the product whole in step {number}, counted apart, with why: {why.strip()}. "
          "They are listed in the step's record and in the pull request's text.", file=out)
    return 0


def journey_files(read, machine, kept, moved=None):
    """{each journey file among the tests (under `journeys-at`, or naming a browser's driver): its text}; with `moved`, only those the step adds."""
    at = journeys_at(kept)
    return {path: text_of(read, path) or "" for path in files(machine) if among_tests(path) and (moved is None or moved.get(path) == "A")
            and not no_code(read, path) and ((at and path.startswith(at + "/")) or DRIVERS.search(text_of(read, path) or ""))}


def gate_journeys(read, machine, kept, number, held, moved, now):
    """The journeys step: every journey `.kd/journeys.json` draws has its file (`kd-journey: J1`), and every row a state shows is a named step of a
    journey file the step adds, in the journey whose path passes its state. Seen red and green as any test (`gate_tests`)."""
    if way_of(held) != "journeys":
        return [], ""
    drawn = drawn_journeys(read)
    found = journey_files(read, machine, kept, moved)
    names = [row["name"] for row in kept["rows"]]
    marked = {mark["row"]: path for path, text in found.items() for mark in marks(text, names) if mark["kind"] == "journey"}
    stepped = {row for text in found.values() for row, _title in start.journeys.step_marks(text, names)}
    wrong = [f"the journey {name} ({' to '.join(held_['states'])}) has no file: one file of the journey tool marked `kd-journey: {name}`" for name, held_ in drawn.items() if name not in marked]
    for name, held_ in drawn.items():
        for state, rows in held_.get("rows", {}).items():
            wrong += [f"{row} is shown at {state} and no journey file the step adds names it as a step: in {marked.get(name, 'the file of ' + name)}, whose path "
                      f"passes {state}, `test.step('{row}: what the person sees there', ...)`" for row in rows if row not in stepped]
    return wrong, f"each of the {len(drawn)} journeys has its file, and every row a state shows is a named step of one"


def gate_journeys_placed(read, machine, kept, number, held, moved, now):
    """Journeys are written in their own step, after the rows are built: a test file the step adds that names a browser's driver, or sits under
    `journeys-at`, is refused in any other step but a fix. Only where the stack picks an integration client."""
    client = start.client_of(read)
    if not client or way_of(held) in ("journeys", "fix"):
        return [], "" if not client else "journeys are written in their own step"
    found = journey_files(read, machine, kept, moved)
    return ([f"{path} drives a browser in step {number}: journeys are written in their own step, after the rows are built; this row's own test speaks to "
             f"the product with {client['pick']}" for path in sorted(found)], "no test the step adds drives a browser: journeys are written in their own step")


def gate_plan(read, machine, kept, number, held, moved, now):
    inside = start.relative(read, read["planning"]) + "/"
    names = [path for path in moved if path.startswith(inside)]
    return ([f"{len(names)} documents of the plan are not as they were when the step began (the first: {names[0]}): each is put back (git checkout {held['base'][:7]} -- {names[0]}). "
             "A change to the plan is made at the stage whose it is, and a thing the plan lacks is a `gap`"] if names else []), "the plan's documents are byte for byte as they were"


A_README = re.compile(r"^readme(\.md|\.markdown|\.txt|\.rst)?$", re.I)       # as the end's scripts and the checks before the pull request read one
ASSUMED = "assumed.md"


def gate_handover(read, machine, kept, number, held, moved, now):
    """At the step that builds the last of the register's rows (and every step after it): the project holds at its top a README and `assumed.md`, which
    every pull request holds. Asked here, where a step's builder can still write them, and not first by the checks before the pull request (met on
    2026-12-14: no builder had heard of `assumed.md` until `request.py ready` refused the slice, after its end)."""
    steps = kept.get("steps") or {}
    built = {row for each, step_ in steps.items() if each != number and step_.get("commit") for row in step_.get("rows", []) if row not in (step_.get("waits") or [])}
    built |= {row for row in held.get("rows", []) if row not in waiting(kept, number)}
    left = [row["name"] for row in register.criteria(kept) if row["name"] not in built]
    if left:
        return [], f"the step does not build the last of the register's rows ({len(left)} are left): its README and `{ASSUMED}` are asked at the step that does"
    code, said = machine.git("ls-tree", "--name-only", now)
    names = said.splitlines() if code == 0 else []
    wanting = [what for what, there in ((f"a README (what a stranger runs first: the install, the checks, how the product is started)", any(A_README.match(name) for name in names)),
                                       (f"`{ASSUMED}` (each reply of a fake that no research holds, the fake that gives it and the question it leaves for research; or "
                                        "a line that there is none)", ASSUMED in names)) if not there]
    return ([f"with this step every row of the register is built, and the project holds at its top no {' and no '.join(wanting)}: the pull request holds both. "
             "Each is written and committed with this step"] if wanting else []), f"every row of the register is built, and the project holds its README and `{ASSUMED}`"


def gate_secrets(read, machine, kept, number, held, moved, now):
    return start.secrets(read, machine, kept, held["base"], now, moved)


def load_waits(kept, number, held):
    """Whether a `load` written and not proven may wait: its proof needs a page that shows a loaded value, and no step built so far, this one among
    them, holds a row a page shows. Met in the trial's second round (2026-12-19): a cut put the load's row in a step before any page, and the gate
    refused that step for a proof it could not make, twice. Its proof is asked at the first step that holds a row a page shows."""
    built = {row for other, step in (kept.get("steps") or {}).items() if other != number and step.get("commit") for row in step.get("rows", [])}
    shown = [row["name"] for row in register.criteria(kept) if row["shown"]]
    return bool(shown) and not [row for row in shown if row in built or row in held.get("rows", [])]


def gate_entries(read, machine, kept, number, held, moved, now):
    """An entry this script or the start's proves is proven as it stands: a `load` written and never proven is said here, and not passed over, but
    where no step built so far holds a row a page shows (`load_waits`): then it waits, recorded in the step (`load waits`), and is asked at the first
    step that holds one."""
    unproven = [name for name in ("load", ONE, ASSERTED, ERRORED) if kept["entries"].get(name, {}).get("value") and not kept["entries"][name].get("proven")]
    waits = "load" in unproven and load_waits(kept, number, held)
    if waits:
        unproven.remove("load")
        held["load waits"] = "no step built so far holds a row a page shows, and its proof needs one: it is asked at the first step that does"
    else:
        held.pop("load waits", None)
    wrong = [f"the register's `{name}` is written (`{kept['entries'][name]['value']}`) and not proven as it stands: {start.PROVEN_BY[name]}"
             + (", on a made-up file, with a value a page shows (an amount, a seat, a name)" if name == "load" else "")
             for name in unproven]
    if not start.named(machine):
        wrong.append(start.NO_NAME)
    return wrong, ("every entry of the register that a script proves is proven as it stands (`start` and `address` are proven again below, by starting the product), "
                   "and this copy's git is set a name and an address to commit as" + ("; the `load` written waits for its proof: no step built so far holds a row a "
                                                                                       "page shows, and its proof is asked at the first that does" if waits else ""))


def counts(read, machine, kept, number, held, moved, now):
    """What is recorded on the step and never gated, nor said to a builder: tests a criterion, branch tests, lines of test to lines of code. A line of
    test is a line of a file that carries a mark; a helper or a stand-in among the tests is counted apart."""
    found, _helpers = tests(read, machine, kept)
    branches = sum(1 for path, mark in found.items() if path in moved and isinstance(mark, dict) and mark["kind"] == "branch")
    lines = {"test": 0, "helper": 0, "code": 0}
    for path, how in moved.items():
        text = text_of(read, path) if how in ("A", "M") and not no_code(read, path) else None
        if text is not None:
            whole = lines_in(text)
            lines["code" if not among_tests(path) else "test" if path in found else "helper"] += sum(1 for at in added(machine, held["base"], now, path) if at <= len(whole) and whole[at - 1].strip())
    ratio = lines["test"] / lines["code"] if lines["code"] else 0.0
    again = sum(1 for row in kept["rows"] for each in row["stamps"] if each.get("what") == "red" and each.get("step") == number and each.get("again"))
    return (f"said, never gated: built {'the batch way (every test red first, then the code in one pass)' if way_of(held) == 'batch' else 'a criterion at a time'}; "
            f"one test a criterion; {branches} tests of a branch; {lines['test']} lines of test to {lines['code']} of code"
            + (f" ({ratio:.1f} to one" + (": over two to one, which is said in the pull request)" if ratio > 2 else ")") if lines["code"] else "")
            + f", and {lines['helper']} lines of helpers and stand-ins among the tests, counted apart"
            + (f"; {again} reds made again after a change to a test" if again else "")
            + ". Assertions a test are not counted: no script finds an assertion in every language")


def idle(read, machine, kept, moved):
    """The files the step added among the tests that carry no mark and that nothing needs: with each taken away in turn, the tests still pass.
    Such a file could hold tests of its own that no red was ever recorded for."""
    command, found = start.command_of(read, "test"), []
    for path in tests(read, machine, kept)[1]:
        text = text_of(read, path)
        if moved.get(path) != "A" or (text is not None and not text.strip()):
            continue        # an empty file holds no test
        with Altered(read, path, None):
            code, _said = machine.shell(command, timeout=WAIT)
        if code == 0:
            found.append(path)
    return found


CHECKS = (gate_tests, gate_inner, gate_outer, gate_journeys, gate_journeys_placed, gate_names, gate_fakes, gate_plan, gate_secrets, gate_entries, gate_loosened, gate_comments, gate_imports, gate_defaults, gate_examples,
          gate_handover)


def start_again(read, machine, kept):
    """Step 0's proof of `start` and `address`, made again at every step's commit: the product is started by the registered command, with the made-up
    settings the register gives it, and answers at the registered address. None where it does, else why not."""
    process, wrong = start.started(read, machine, kept)
    if process is None:
        return wrong
    machine.end(process)
    at, address = start.now(), start.page_at(kept)
    register.proved(kept, "start", at, f"started by it, the product answered at {address} (proven again at a step's commit)")
    register.proved(kept, "address", at, "the product answered there once started by `start` (proven again at a step's commit)")
    return None


def commit_of(read, machine, base, now, message, since):
    """A tree made a commit on `base` by this script, checked alone in a new folder, and only then the branch moved to it: (the commit's name, what the check
    said), or (None, why it is refused). `since` says what `base` is, for the refusal of a commit made by hand."""
    moved = start.moved_since(read, machine)
    if moved:
        return None, (f"outside the build's worktree, what was there when the step opened moved: {'; '.join(moved)}. A session leaves the owner's folder and every "
                      "other worktree as it found them: what it changed there is put back as it was. Where the owner moved it, they keep it as it is now with "
                      f"`python3 -I {_HERE.as_posix()}/builder.py still SLICE`, and the `gate` is run again")
    code, commit = machine.git("commit-tree", now, "-p", base, "-m", message.strip())
    if code != 0:
        return None, f"the commit could not be made ({last(commit)}): it is put right in the build's worktree, and the `gate` run again"
    if machine.git("rev-parse", "HEAD")[1].strip() != base:
        return None, (f"something was committed since {since} at {base[:7]}: a step is one commit, and this script makes it. The commit is taken back, keeping the files: "
                      f"git reset --soft {base[:7]}")
    commit = commit.split()[-1]
    code, said = clean_check(read, machine, commit)
    if code != 0:
        return None, (f"the stack's check is not green from a clean state: {said}. It is put right in the project, and the `gate` run again; "
                      "what passes only beside a file the commit does not hold does not pass")
    if tree(read, machine) != now:
        return None, "the project changed while the gate checked it: the `gate` is run again, on the project as it stands now"
    code, moved = machine.git("reset", "-q", commit)
    if code != 0:
        return None, f"the commit {commit[:7]} was made and the branch could not be moved to it ({last(moved)}): git reset {commit[:7]}"
    return commit, said


ZERO_CHECKS = (gate_fakes, gate_plan, gate_secrets, gate_entries, gate_imports, gate_examples)
WORDS_AT_LEAST = 3          # in a commit's message: fewer is no sentence. Met in the builder's paid runs: `gate SLICE "x"` called as a probe


def refused_by(read, machine, kept, number, held, moved, now, checks, out):
    """Each of a gate's checks said, a line each; then why the gate goes no further before the tests are run, or '' where nothing stops it."""
    found = [check(read, machine, kept, number, held, moved, now) for check in checks]
    for wrong, said in found:
        if wrong or said:       # a check that does not apply to this build (the method's, where the stack picks no client) says nothing
            print("\n".join(f"- NO: {each}" for each in wrong) if wrong else f"- yes: {said}", file=out)
    if any(wrong for wrong, _said in found):
        return "The tests and the stack's check were not run: what is refused above is put right first, each as its line says, then the `gate` again"
    if not moved:
        return f"{'step 0' if number == '0' else 'the step'} added nothing: there is nothing to commit"
    return "" if start.command_of(read, "test") else "the stack names no test command under `## Commands`: that goes back to the stack stage"


def a_sentence(message, what):
    """Refuses, before any check runs, a message too short to say what a commit does."""
    if len(message.split()) < WORDS_AT_LEAST:
        raise Refused(f"'{message.strip()}' is no sentence: the message is the commit's, and says what {what.removeprefix('what ')}, in a sentence of "
                      f"{WORDS_AT_LEAST} words or more: gate SLICE \"{what}, in a sentence\". Nothing was checked or committed")


def gate_zero(read, machine, kept, message, out):
    """Step 0's gate, before any step is opened: what a builder made of step 0 is checked as a step is (the plan as it was, no secret, the fake list, the
    entries proven, the tests, the product started, the stack's check on the commit alone in a new folder) and committed by this script, on the commit the
    build's branch was made from. A commit made by hand is refused, as at any step. Once step 0 has its commit, what changed of it before any step is
    committed the same way, on top of that commit."""
    done = kept["step 0"]
    a_sentence(message, "what step 0 now holds")
    base = done.get("commit") or kept.get("from") or done.get("head", "")
    since = "step 0 was committed" if done.get("commit") else "the build's branch was made" if kept.get("from") else "step 0 was proven"
    if not base:
        raise Refused("cannot be answered: the commit step 0 was made on is not known here, so what it added cannot be told. Step 0 is proven again in the build's worktree, "
                      "on the branch the start made (the start's `step0` command), then the `gate` again")
    if machine.git("rev-parse", "HEAD")[1].strip() != base:
        raise Refused(f"something was committed since {since} at {base[:7]}: step 0 is one commit, and this script makes it. The commit is taken back, keeping the files: "
                      f"git reset --soft {base[:7]}")
    start.keep_drawn(read, kept)            # the entries and each state's sentences, as the commit holds them
    now = tree(read, machine)
    moved, held = changed(machine, base, now), {"rows": [], "base": base}
    refuse = lambda text: (print(f"- NO: {text}\nThe gate refuses step 0: nothing is committed.", file=out), 1)[1]   # noqa: E731
    wrong = refused_by(read, machine, kept, "0", held, moved, now, ZERO_CHECKS, out)
    if wrong:
        return refuse(wrong)
    command, code, said = tests_run(read, machine)
    if code != 0:
        return refuse(f"the tests do not pass as step 0 stands (`{command}`: {last(said)}): they are made to pass first, then the `gate` again")
    if left_running(machine):
        return refuse(left_running(machine))
    print(f"- yes: the tests pass as step 0 stands (`{command}`)", file=out)
    wrong = start_again(read, machine, kept)
    if wrong:
        return refuse(f"step 0's proof of `start` no longer holds as it stands: {wrong}")
    print(f"- yes: started by `{kept['entries']['start']['value']}`, the product still answers at {start.page_at(kept)}; it is stopped again", file=out)
    commit, said = commit_of(read, machine, base, now, message, since)
    if commit is None:
        return refuse(said)
    print(f"- yes: {said}", file=out)
    done.update(base=base, commit=commit)
    register.save(read["register"], kept)
    start.write(read["made"] / "exists.md", start.exists(read, start.built(read, machine, "HEAD"))[0])       # the first step's builder is handed what step 0 made
    print(f"Step 0 is committed: {commit[:7]} {message.strip()}\nNext: the first step is opened with the `step` command, the rows it holds named.", file=out)
    return 0


def gate(read, machine, kept, message, out):
    if not kept.get("steps") and (not kept["step 0"].get("commit") or not_committed(read, machine, kept)):
        return gate_zero(read, machine, kept, message, out)       # before any step: step 0's commit, or what was changed of step 0 since it
    number, held = open_step(kept)
    a_sentence(message, "what the step now does")
    refuse = lambda text: (print(f"- NO: {text}\nThe gate refuses step {number}: nothing is committed.", file=out), 1)[1]   # noqa: E731
    again = step0_again(read, machine, kept, out)       # before the tree is taken: step 0's proofs draw what the commit holds
    if again:
        return refuse(again)
    start.keep_drawn(read, kept)            # the entries and each state's sentences as the commit holds them: drawn here, so never stale and never a hand's
    now = tree(read, machine)
    moved = changed(machine, held["base"], now)
    wrong = refused_by(read, machine, kept, number, held, moved, now, CHECKS, out)
    if keep_refused(read, held, gate_loosened(read, machine, kept, number, held, moved, now)[0]):
        register.save(read["register"], kept)
    if wrong:
        return refuse(wrong)
    fix = way_of(held) == "fix"
    command, code, said = tests_run(read, machine)
    if code != 0:
        hint = wanted_setting(kept, said)
        broke = broken(read, machine, kept, number, held) if fix else []
        if broke:
            held.setdefault(BROKE, []).append({"at": start.now(), "tests": broke})
            register.save(read["register"], kept)
        return refuse(f"the tests do not pass as the step stands (`{command}`: {last(said)}): they are made to pass first, then the `gate` again"
                      + (f". Run alone, what passed when the step began and fails now: {said_broken(broke)}. What the fix broke is mended, and it is kept in the step's "
                         "record as broken on the way" if broke else "") + (f"; {hint}" if hint else ""))
    leaked = left_running(machine)
    if leaked:
        return refuse(leaked)
    floor, floor_said = unit_lines(read, machine, kept, number, held, now) if not fix else ("", "")
    if floor:
        register.save(read["register"], kept)
        return refuse(floor)
    if floor_said:
        print(f"- yes: {floor_said}", file=out)
    lazy = idle(read, machine, kept, moved)
    if lazy:
        return refuse("\n- NO: ".join(f"{path} is among the tests, carries no mark, and the tests pass without it: where it holds a test, the test is put in a file whose name says test, "
                                      "marked `kd-holds: ROW` or `kd-branch: ROW: what the branch is`, and seen red; where nothing needs it, it is taken out" for path in lazy))
    earlier = earlier_reproductions(read, kept, number) if fix else []
    print(f"- yes: the tests pass as the step stands (`{command}`)" + (", the reproductions of the earlier fixes among them ("
                                                                      + "; ".join(f"{name}: {test}, fixed in step {step_}" for name, test, step_ in earlier) + ")" if earlier else "")
          + ", and no file the step added among the tests is one they pass without", file=out)
    wrong = start_again(read, machine, kept)
    if wrong:
        return refuse(f"step 0's proof of `start` no longer holds as the step stands: {wrong}")
    print(f"- yes: started by `{kept['entries']['start']['value']}`, the product still answers at {start.page_at(kept)}; it is stopped again", file=out)
    commit, said = commit_of(read, machine, held["base"], now, message, "the step was opened")
    if commit is None:
        return refuse(said)
    print(f"- yes: {said}", file=out)
    kept_anew(read, kept)
    waits = waiting(kept, number)
    held.update(commit=commit, at=start.now(), waits=waits, said=counts(read, machine, kept, number, held, moved, now),       # the figures are recorded, and not said to a builder
                fakes=[{"file": path, "line": line, "says": says, "stands for": stands} for path, line, says, stands, _why in fakes(read, machine, kept)[0]],
                **dict(zip(("not seen failing", BUILT_BEFORE, PASSED_AT_RED), (not_seen_failing(read, kept, number), *built_before(kept, number)))),
                **{WRITTEN_AFTER: written_after(kept, number), SHORTENED: shortened(read, kept, number)}, **({BROKE: held.get(BROKE, [])} if fix else {}))
    register.save(read["register"], kept)
    start.write(read["made"] / "exists.md", start.exists(read, start.built(read, machine, "HEAD"))[0])       # the next step's builder is handed what this step made
    print(said_committed(number, commit, message, waits, held), file=out)
    return 0


def earlier_reproductions(read, kept, number):
    """[(the finding, its test, the fix step that held it)] of each reproduction of an earlier fix its gate committed, still in the project."""
    steps, found = kept.get("steps") or {}, {}
    for row in kept["rows"]:
        if not row.get("fix") or row["fix"] == number or not (steps.get(row["fix"]) or {}).get("commit"):
            continue
        for each in row["stamps"]:
            if each.get("what") == "red" and each.get("kind") == "fixes" and each.get("test") and (read["project"] / each["test"]).is_file():
                found.setdefault(each["test"], (row["name"], each["test"], row["fix"]))
    return list(found.values())


def broken(read, machine, kept, number, held):
    """Each test that passed when the step began and fails now, run alone: [{test, row, kind, fixed in}]. A test passed at the step's base where the base
    holds it (every test there passed its gate) and the step did not see it red (a test the fix corrects is the step's own). An earlier fix's reproduction
    among them is its finding come back. [] where one test cannot be run alone (`test-one` not proven): the refusal then names none."""
    mine, found = set(reds_of(kept, number)), []
    try:
        for path, mark in sorted(tests(read, machine, kept)[0].items()):
            if isinstance(mark, str) or path in mine or machine.git("cat-file", "-e", f"{held['base']}:{path}")[0] != 0:
                continue
            code, _said = machine.shell(one_test(read, kept, path), timeout=WAIT)
            if code != 0:
                fixed_in = (register.row(kept, mark["row"]) or {}).get("fix") if mark["kind"] == "fixes" else None
                found.append({"test": path, "row": mark["row"], "kind": mark["kind"], **({"fixed in": fixed_in} if fixed_in else {})})
    except (Refused, start.Refused):
        return []
    return found


def said_broken(found):
    return "; ".join(f"{each['test']}, the reproduction of {each['row']} fixed in step {each['fixed in']}, fails again: that finding came back" if each.get("fixed in") else
                     f"{each['test']} ({'the criterion' if each['kind'] == 'holds' else 'a branch of'} {each['row']}) passed when the step began and fails now"
                     for each in found)


def tests_run(read, machine):
    """(the stack's test command, how it ended, what it said). What the run left running in its process group is ended (`start.left_behind`) and
    kept on the machine, for the gate to refuse (`left_running`)."""
    command = start.command_of(read, "test")
    machine.left = []
    code, said = machine.shell(command, timeout=WAIT)
    return command, code, said


def left_running(machine):
    """The gate's refusal of the processes the tests left running when they ended, ended now, or ''."""
    left = sum(each["processes"] for each in getattr(machine, "left", []))
    if not left:
        return ""
    return (f"the tests left {left} processes running once they ended, which are ended now: a test stops what it starts, the whole of it, started "
            "with no shell between or as a process group of its own that is ended whole (a product started through a shell and stopped by ending the "
            "shell runs on). The test's helper is mended, then the `gate` again")


def reds_of(kept, number, last=True):
    """{a test of the step: (its last red, or its first, its row)}."""
    found = {}
    for row in kept["rows"]:
        for each in row["stamps"]:
            if each.get("what") == "red" and each.get("step") == number and each.get("test"):
                other = found.get(each["test"], ({}, ""))[0].get("n")
                if other is None or (each.get("n", 0) >= other if last else each.get("n", 0) < other):
                    found[each["test"]] = (each, row["name"])
    return found


def not_seen_failing(read, kept, number):
    """[{test, row, why}] for each test of the step whose last red was not a failure seen on what it asserts: by an error (or not reached, the older
    word), or held already and passing on the project as the step found it too."""
    why = {HELD: HELD, "unreached": "not reached", "error": "by an error"}
    return [{"test": test, "row": row, "why": why[each["shown"]]} for test, (each, row) in sorted(reds_of(kept, number).items())
            if each.get("shown") in why and (read["project"] / test).is_file() and not (each["shown"] == HELD and failed_without(each.get("without")))]


def written_after(kept, number):
    """How many tests of the step were held already at their first red of the step and fail on the project as the step found it: written after their code.
    The first red and not the last: a later red that passed is no evidence of when the test was written (met in the builder's paid runs)."""
    return sum(1 for each, _row in reds_of(kept, number, last=False).values() if each.get("shown") == HELD and failed_without(each.get("without")))


def shortened(read, kept, number):
    """[{test, kind, was, now}] for each mark whose words are shorter now than at its test's first red in the step, mark by mark of each kind."""
    found = []
    for test, (first, _row) in sorted(reds_of(kept, number, last=False).items()):
        if not first.get("marks") or not (read["project"] / test).is_file():
            continue
        now = marks_of(read, kept, test)
        for kind in ("holds", "branch", "fake"):
            pairs = zip([each["said"] for each in first["marks"] if each["kind"] == kind], [each["said"] for each in now if each["kind"] == kind])
            found += [{"test": test, "kind": kind, "was": was, "now": is_} for was, is_ in pairs if len(is_) < len(was)]
    return found


def built_before(kept, number):
    """(the rows of the step whose own test was held already when first run: built before their test, how many tests of a file passed at its red)."""
    rows, passed = [], 0
    for row in kept["rows"]:
        reds = sorted((each for each in row["stamps"] if each.get("what") == "red" and each.get("step") == number and not each.get("again") and not each.get("on")),
                      key=lambda each: each.get("n", 0))
        own = [each for each in reds if each.get("kind") in OWN]
        if own and own[0].get("shown") == HELD:
            rows.append(row["name"])
        passed += sum((each.get("tests") or {}).get("passed", 0) for each in reds if each.get("shown") != HELD)
    return rows, passed


def said_committed(number, commit, message, waits, held):
    """The gate's closing words: the commit, the limits knowingly not met, and a gap the build stops at."""
    unmet_, unseen = held.get("unmet", []), held.get("not seen failing", [])
    return (f"Step {number} is committed: {commit[:7]} {message.strip()}"
            + (f"\n{len(unmet_)} limit{'s' * (len(unmet_) > 1)} knowingly not met: " + ", ".join(f"{each['limit']} in {each['file']}" for each in unmet_) + "." if unmet_ else "")
            + (f"\n{len(unseen)} test{'s' * (len(unseen) > 1)} not seen failing on what {'they assert' if len(unseen) > 1 else 'it asserts'}: "
               + ", ".join(f"{each['test']} ({each['why']})" for each in unseen) + ", listed at the slice's end for the mutation tool and the readers." if unseen else "")
            + ("\nEach row built before its test: " + ", ".join(held[BUILT_BEFORE]) + " (its own test held already when first run)." if held.get(BUILT_BEFORE) else "")
            + (f"\n{held[PASSED_AT_RED]} test{'s' * (held[PASSED_AT_RED] > 1)} of a file passed at its red." if held.get(PASSED_AT_RED) else "")
            + (f"\n{held[WRITTEN_AFTER]} test{'s' * (held[WRITTEN_AFTER] > 1)} written after {'their' if held[WRITTEN_AFTER] > 1 else 'its'} code, failing without "
               "the step's code." if held.get(WRITTEN_AFTER) else "")
            + ("\nMarks shortened since their red: " + "; ".join(f"{each['test']} (kd-{each['kind']}: \"{each['was']}\" to \"{each['now']}\")" for each in held[SHORTENED])
               + ", listed at the slice's end for the readers." if held.get(SHORTENED) else "")
            + (f"\nThe build stops here: {', '.join(waits)} waits on a gap, which goes to its planning stage; "
               "once it is settled there and the register made again, a step is opened for it." if waits else ""))


def row_held(kept, number, row):
    """Whether a row of a step is held in it: a test of its own (a criterion's, or a finding's reproduction) seen red in the step and green after it,
    or, for a finding, the stack's check seen red and then green."""
    tests_ = {each["test"] for each in (register.row(kept, row) or {"stamps": []})["stamps"] if each.get("what") == "red" and each.get("kind") in OWN
              and each.get("step") == number and each.get("test") and not each.get("set aside")}
    return any((seen(kept, test, "green") or {}).get("n", 0) > (seen(kept, test, "red") or {}).get("n", 0) for test in tests_) or held_by_check(kept, row, number)


def rows_lacking(kept, number, held):
    """The rows of a step neither held in it (`row_held`) nor waiting on a gap."""
    waits = waiting(kept, number)
    return [row for row in held["rows"] if row not in waits and not row_held(kept, number, row)]


def closing(read, machine, kept, number):
    """An open step as it stands for its closing: {held, lacking, waits, wrong, files, stamped}, `held` its rows held or waiting on a gap, `lacking` the
    others, `wrong` what the gate's checks refuse that can be seen without a run, `files` the files changed since it was opened (but what the scripts
    draw), `stamped` how many reds, greens and gaps are recorded in it. What the script that conducts reads to close a step a session left open
    (`conduct.py run`): where nothing lacks and nothing is refused, the gate alone closes it. Nothing is run or recorded."""
    held = kept["steps"][number]
    now = tree(read, machine)
    moved = changed(machine, held["base"], now)
    lacking = rows_lacking(kept, number, held)
    stamped = sum(1 for row in kept["rows"] for each in row["stamps"] if each.get("step") == number and not each.get("set aside"))
    return {"held": [row for row in held["rows"] if row not in lacking], "lacking": lacking, "waits": waiting(kept, number), "files": sorted(path for path in moved if not path.startswith(start.DRAWN)),
            "wrong": [each for check in CHECKS for each in check(read, machine, kept, number, held, moved, now)[0]], "stamped": stamped}


def next_(read, machine, kept, out):
    """What the open step lacks that can be seen without a run (each row neither held nor waiting on a gap, and each refusal of the gate's checks), and
    where each of its tests stands. Nothing is recorded."""
    number = next((number for number, step in kept.get("steps", {}).items() if not step.get("commit")), None)
    if number is None:
        gaps = standing_gaps(kept)
        print("No step is open. " + (f"The build stopped at a gap ({gaps[0][0]}), which went to the {gaps[0][1]['stage']} stage: no step is opened until it is settled there "
                                     "and the register made again." if gaps else "Step 0 is proven and not committed: its commit is made by `gate SLICE MESSAGE`, then the first step is opened."
                                     if not kept["step 0"].get("commit") else "The next is opened with the `step` command, the rows it holds named."), file=out)
        return 0
    held = kept["steps"][number]
    now = tree(read, machine)
    moved = changed(machine, held["base"], now)
    print(f"Step {number} ({', '.join(held['rows'])}), open since {held['opened']}, built " + ("the batch way: every test red first, then the code in one pass, then each test green:"
                                                                                           if way_of(held) == "batch" else "a criterion at a time:"), file=out)
    lacking = [name for name in held["rows"] if name not in waiting(kept, number) and not red_in(kept, name, number)] if way_of(held) == "batch" else []
    if lacking:
        print(f"- no code of the step yet: these rows have no test seen red: {', '.join(lacking)}", file=out)
    for path, mark in sorted(tests(read, machine, kept)[0].items()):
        if path in moved:
            names = "no mark that holds" if isinstance(mark, str) else f"holds {mark['row']}" if mark["kind"] == "holds" else f"fixes {mark['row']}" if mark["kind"] == "fixes" else f"a branch of {mark['row']}: {mark['words']}"
            print(f"- {path}: {names}: {standing(read, kept, path)}", file=out)
    wrong = [each for check in CHECKS for each in check(read, machine, kept, number, held, moved, now)[0]]
    unheld = [] if lacking else rows_lacking(kept, number, held)
    if wrong or not (lacking or unheld):
        print("\n".join(f"- NO: {each}" for each in wrong) if wrong else
              "- nothing is lacking that can be seen without a run: the `gate` runs the tests, and the stack's check from a clean state", file=out)
    if unheld:
        print(f"- no test of its own seen red and then green in this step, and no gap recorded: {', '.join(unheld)}", file=out)
    waits = waiting(kept, number)
    if waits:
        print(f"- waiting on a gap, and left out of this step's commit: {', '.join(waits)}", file=out)
    for line in said_unmet(held):
        print(line, file=out)
    return 0


# --- the commands ---------------------------------------------------------------------------------------------------------------

def keep_still_said(read, machine, out):
    """`still SLICE`: the owner's folder and the other worktrees kept as they are now, where the owner moved them during a step (`start.moved_since`)."""
    start.keep_still(read, machine)
    print(f"The owner's folder and the other worktrees are kept as they are now ({start.made_in(read)}/{start.STILL}): each step's commit is held against "
          "them from here on.", file=out)
    return 0


COMMANDS = {"whole": 4, "reopen": 3, "step": 4, "prove": 5, "red": 3, "green": 3, "gap": 5, "audit": 3, "resolve": 4, "fakes": 2, "next": 2, "gate": 3, "check": 2, "unmet": 6, "run": 3,
            "still": 2}
RUN = {"still": lambda read, machine, kept, rest, out: keep_still_said(read, machine, out),"whole": lambda read, machine, kept, rest, out: whole(read, machine, kept, rest[0], " ".join(rest[1:]), out),
       "reopen": lambda read, machine, kept, rest, out: reopen(read, machine, kept, rest[0], out),
       "step": lambda read, machine, kept, rest, out: step(read, machine, kept, rest[0], rest[1:], out),
       "prove": lambda read, machine, kept, rest, out: prove(read, machine, kept, rest[0], rest[1], rest[2], out),
       "red": lambda read, machine, kept, rest, out: (red_check(read, machine, kept, rest[1:], out) if rest[0] == CHECKED else red(read, machine, kept, rest[0], rest[1:], out)),
       "green": lambda read, machine, kept, rest, out: (green_check(read, machine, kept, rest[1:], out) if rest[0] == CHECKED else green(read, machine, kept, rest[0], out)),
       "gap": lambda read, machine, kept, rest, out: gap(read, machine, kept, rest[0], rest[1], " ".join(rest[2:]), out),
       "audit": lambda read, machine, kept, rest, out: audit(read, machine, kept, rest[0], out),
       "resolve": lambda read, machine, kept, rest, out: resolve(read, machine, kept, rest[0], rest[1], rest[2] if len(rest) > 2 else "", out),
       "fakes": lambda read, machine, kept, rest, out: say_fakes(read, machine, kept, out),
       "next": lambda read, machine, kept, rest, out: next_(read, machine, kept, out),
       "gate": lambda read, machine, kept, rest, out: gate(read, machine, kept, " ".join(rest), out),
       "check": lambda read, machine, kept, rest, out: run_check(read, machine, kept, out),
       "unmet": lambda read, machine, kept, rest, out: unmet(read, machine, kept, rest[0], rest[1], rest[2], " ".join(rest[3:]), out),
       "run": lambda read, machine, kept, rest, out: run_command(machine, rest[1:] if rest[:1] == ["--"] else rest, out)}


def run_command(machine, words, out):
    """Any command, run from the project with the register's made-up settings in its environment (`settings_given`, as every run of this script):
    the stack's tests run by hand get the settings the product needs, so that none is given a default to pass without one. Its exit is the command's."""
    if not words:
        raise Refused("no command was given to run: builder.py run SLICE -- COMMAND ..., the command as it is typed")
    code, said = machine.shell(shlex.join(words) if len(words) > 1 else words[0], timeout=WAIT)
    print(said, file=out)
    return code


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in COMMANDS or len(arguments) < COMMANDS[arguments[0]]:
        print(__doc__, file=out)
        return 2
    command, folder, rest = arguments[0], arguments[1], arguments[2:]
    if start.questions.absent(folder):
        print(start.questions.absent(folder), file=out)
        return 1
    read = start.load(folder)
    machine = machine or start.Machine(read["project"])
    try:
        back = start.put_back(read)
        if back:
            print(f"- {back} had been left changed or taken away by a run that was stopped: it is put back as it was", file=out)
        start.say_taken_away(read, out)
        try:
            kept = register.load(read["register"])
        except register.Unreadable as error:
            raise Refused(str(error)) from None
        if kept is None:
            raise Refused(f"the build of {read['folder'].name} has not started: there is no register yet. The start's `start` command makes it, on the user's own machine")
        kept = start.healed(read, machine, kept, out)        # stale only by the planner's answers: made again, keeping what the build wrote
        if start.state(read, kept).startswith("stale"):
            raise Refused("the plan changed after the register was made: the register is made again first, with the start's `register` command, and what the build wrote in it is kept")
        if not kept.get("step 0"):
            raise Refused("step 0 is not proven: no step is built on it until the start's `step0` command has proven it")
        machine.environ = {**machine.environ, REGISTER_AT: str(read["register"])}
        with settings_given(machine, kept):
            return RUN[command](read, machine, kept, rest, out)
    except (Refused, start.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
