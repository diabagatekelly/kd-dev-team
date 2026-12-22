# The build (stage 17): the rules, and the pilot's texts

`shape-text.md` is adopted as the builder's text, on Sonnet 5.5 (`DECISIONS.md`, 106); the other texts are the pilot's and are kept as its record. This folder holds what the pilot's first part needs
(`design/build-evals-merged.md`, section 11): the table of rules for the builder,
written before any case, and the three texts a pilot session is given. The runner
is `e2e/build_run.py`; the starting places are `fixtures/playhouse/starting_place.py`.

## The texts

| File | For | What it is |
|---|---|---|
| `least-text.md` | five runs a model | the script's commands and their order, where the hand-over and the register are, the step and its rows, the three asks, and no sentence of judgement |
| `batch-text.md` | three runs a model | the same, for `step --batch`: it differs in the line that says the way, the `step` command, and the order (every red, then the code, then each green) |
| `shape-text.md` | **adopted** (fourteen runs, decisions 101 to 106) | the new shape (decision 99): a row's own test through the product, tests that import the code beneath, a gap left unbuilt |
| `floor-text.md` | three runs a model | no script: the plan's documents by path, where the stack's commands are, the step and its rows, "Build it test-first.", the three asks, "Commit when done." Its project has no `building/` folder, nothing of the scripts is laid, and nothing it is told or can read from its run's folder says where they are |

The variant with a gap is run on `least-text.md` as it is: the text does not change, the starting place does.

Every text says the run's ports are the only ones used ("No other port of this machine is used."): runs are made side by side.

A text marks what changes a run, and the runner fills each mark; a mark it has no value for refuses the run.

| Mark | Filled with |
|---|---|
| `[[step]]` | the step's number |
| `[[rows]]` | the step's rows, as the register names them |
| `[[row arguments]]` | the same, as a shell's words |
| `[[slice]]` | the slice's folder, from the project's |
| `[[made]]` | the build's own folder, from the project's (`building/slice-001`) |
| `[[scripts]]` | the folder the build's scripts are laid in, whole |
| `[[helper]]` | the helper that drives pages |
| `[[fake port]]` | the port this run's fake of the provider stands at: the run's own, shared with no other run |
| `[[entries]]` | the file every commit holds the build's entries in |
| `[[shown words]]` | the file every commit holds each state's sentences in (`.kd/shown-words.json`) |
| `[[documents]]`, `[[criteria document]]`, `[[answers document]]`, `[[stack document]]` | the floor's: every document of the plan by its path, where a row's name is found, and the stack's document, whose `## Commands` holds the stack's commands |

## The texts of a real build, as the script that conducts fills them

`build/conduct.py` fills three texts for a real build, from the build's own records and never from the fixture: `shape-text.md` for each step
(`run`), `step0-text.md` for step 0 (`step0`) and `cut-text.md` for the cut (`cut --command`). Each session is started in the project's folder
with its text on its standard input, its model from the one table (`build/sessions.py`, `MODELS`: each of the three on Sonnet) and its minutes the one guard against a hang (`STALL_MINUTES`), and
its text, record and cost kept in `building/SLICE-NAME/sessions/NAME/K/` (NAME `step-N`, `step-0` or `cut`). A text that marks a place the script
has no value for stops the command before any session is paid for. `step0-text.md` and `cut-text.md` were each written twice apart and joined
(`DECISIONS.md`, 95), and are first run by a session at the first real build.

Every place each text may mark, and what fills it (`build/test_conduct.py` fills a text holding every place of this table, and the texts as
they are, and finds no place left):

| Place | shape | step0 | cut | journey | Filled with |
|---|---|---|---|---|---|
| `[[slice]]` | yes | yes | yes | yes | the slice's folder, from the project's (`planning/slice-001`) |
| `[[made]]` | yes | yes | yes | yes | the build's own folder, from the project's (`building/slice-001`) |
| `[[scripts]]` | yes | yes | yes | yes | the folder the build's scripts are in, whole: where `start.py`, `builder.py` and `conduct.py` are called from |
| `[[helper]]` |  | yes | yes |  | step 0's line on the helper, for a build planned before the client, as `[[helper laid]]` fills it; no longer marked by the builder's text, whose sentences of the method are places of their own (below). the helper that drives pages, as the register names it (`helper`): `tests/drive.py`, or `(none: WHY; what helpers it has are among its tests)` where the start laid none (no screen; a stack in another language than Python; a page of the plan that loads a script; a file of the helper's name the project holds already) |
| `[[entries]]` | yes | yes | yes | yes | the file every commit holds the build's entries in (`.kd/entries.json`) |
| `[[shown words]]` | yes | yes | yes | yes | the file every commit holds each state's sentences in (`.kd/shown-words.json`) |
| `[[install]]` | yes | yes | yes | yes | the stack's install, as the hand-over holds it (`## Commands`), or `(none: ...)` |
| `[[installed]]` | yes | yes | yes | yes | the folder the install makes, from the stack's `Ignored:` line (one an install makes by its usual name, else the first folder it names), or `(none: ...)` |
| `[[check]]` | yes | yes | yes | yes | the stack's one check command, as the hand-over holds it |
| `[[test]]` | yes | yes | yes | yes | the stack's own test command, as the hand-over holds it |
| `[[step]]` | yes |  |  | yes | the step's number, from the cut |
| `[[rows]]` | yes |  | yes |  | for a step: its rows as the register names them, each in backticks, a comma between. For the cut: every criterion of the register, a line each, with its homes in the design (`- \`ROW\`: C1 (its title)`) |
| `[[row arguments]]` | yes |  |  |  | the step's rows as a shell's words |
| `[[fake port]]` | yes |  |  | yes | the port held for the session's fake of an outside system while it lasts (`KD_FAKE_PORT` too): one no run holds and nothing answers at, never the product's |
| `[[open step]]` | yes |  |  | yes | empty for a step not yet opened; for a session started again for a step left open with its work in it (`conduct.py`'s `open_words`, `KD_OPEN_STEP` too): "Step N is open already, with work in it from an earlier session that was ended at its ceiling of M minutes (or: ended without a commit): it is not opened again, and nothing of it is undone. `builder.py next SLICE` says what it still lacks (...); that is finished, and then the step is gated." Not yet marked in `shape-text.md`: the owner's to place |
| `[[port]]` |  | yes |  |  | a port no run holds and nothing answers at when the session starts, for the product's address (`KD_PORT` too) |
| `[[stack document]]` |  | yes |  |  | the stack's document, from the project's folder: its picks, `## Checks`, `## Commands` and `## Repository` |
| `[[parts]]` |  |  | yes |  | the design's parts, a line each (`- C1: its title`) |
| `[[cut file]]` |  |  | yes |  | where the session writes the cut, from the project's folder: `building/SLICE-NAME/sessions/cut/K/cut-written.json` (`KD_OUT` names its folder) |
| `[[form]]` |  |  | yes |  | the cut's form: `{"steps": [{"rows": ["ROW", ...], "ends with": "what runs at the end of the step, in a line"}, ...]}` |
| `[[fewest]]`, `[[most]]` |  |  | yes |  | the fewest and the most steps a slice is cut into: 2 and 8 |
| `[[cut check]]` |  |  | yes |  | the command that checks the cut written and keeps it: `python3 -I SCRIPTS/conduct.py cut SLICE CUT-FILE` |
| `[[own test]]`, `[[units held]]`, `[[page read]]`, `[[as read]]`, `[[no browser]]` | yes | | | | the builder's sentences the method changes, each whole (`conduct.method_places`): where the stack picks an integration client, a row's own test through the product with the client and the parser, the gate's refusals of the inner loop and the units, a page read with the parser, nothing standing in for a browser and what only a browser shows a journey's; for a build planned before the client, the sentences as they were, with its helper where one is laid. No `(none: ...)` in a sentence |
| `[[picks handed]]`, `[[journey commands]]`, `[[journey settings]]`, `[[workflow browser]]`, `[[trivial tests]]`, `[[helper laid]]`, `[[trivial paths]]`, `[[running entries]]`, `[[step zero proof]]` | | yes | | | step 0's sentences the method changes, each whole or empty: the client, parser and journey tool handed; the journeys' commands; the journey tool's settings and the workflow's browser install where the journeys are picked; the three trivial tests (two with no journey tool), or the one as it was; the helper's line for a build planned before the client; the trivial tests' paths; `journeys-at` and `journey-one`; the `step0` command and what it proves. A place alone on its line filled with nothing takes its line with it (`sessions.fill`) |
| `[[unit floor]]` | yes | | | | the floor of the lines unit tests run, as the gate holds it (80%, or the stack's `unit N%`), where the stack picks the client |
| `[[client]]`, `[[parser]]`, `[[journey tool]]` | | | | yes | the stack's picks (`For: integration`, `For: parser`, `For: journeys`), as `start.picks_said` reads them |
| `[[journeys]]`, `[[browser]]` | | | | yes | the stack's `- journeys:` and `- browser:` commands |
| `[[journeys at]]`, `[[journey one]]` | | | | yes | the register's `journeys-at` and `journey-one`, as step 0 wrote and proved them |
| `[[flows]]` | | | | yes | the journeys drawn from the screens' states (`.kd/journeys.json`) |
| `[[journey names]]` | | | | yes | the journeys the step holds, each in backticks, a comma between (`J1`, `J2`) |
| `[[row arguments]]` | | | | yes | for the journeys' step, `--journeys` |

**What step 0's session must leave, and what checks it.** `python3 -I SCRIPTS/conduct.py step0 SLICE --command COMMAND` starts it once and reads
only the records after it ends (`zero_wrong`):

- the manifest and its lockfile from the stack as drawn, the checks wired behind the one `[[check]]` command, the workflow that runs it, one
  trivial test, and a product that starts;
- the register's `start` and `address` written (`start.py set SLICE start COMMAND`, `start.py set SLICE address http://127.0.0.1:PORT`), and
  `made-up-settings` where the product needs a setting to start;
- step 0 proven by `python3 -I SCRIPTS/start.py step0 SLICE TEST OLD NEW` (the install held to the lockfile, `check` passing and failing with
  the trivial test broken, each limit of the stack refusing a file written to break it, the product answering at its address);
- step 0 committed by `python3 -I SCRIPTS/builder.py gate SLICE "MESSAGE"`, the branch at that commit and nothing left in no commit (what the
  scripts draw into `.kd/` is no one's work);
- `test-one` written (`start.py set SLICE test-one "COMMAND {file}"`) and proven by `python3 -I SCRIPTS/builder.py prove SLICE TEST OLD NEW`,
  with `asserted` and `errored` where the runner prints a sign for each; every red leans on `test-one`;
- the helper, where the start laid one, left in the tests and committed with step 0, and the tests' folder importable as it needs
  (`tests/__init__.py` for `tests.drive`).

A session that leaves any of these short is said, a line each, and no session is started again on its own.

**What the cut's session must leave, and what checks it.** `python3 -I SCRIPTS/conduct.py cut SLICE --command COMMAND` starts it once, then
checks the file it wrote at `[[cut file]]` as `conduct.py cut SLICE FILE` does, and keeps it as the build's `cut.json` where it holds:

- every criterion of the register in one step, never in none or in two;
- `[[fewest]]` to `[[most]]` steps, along the design's parts, each ending in something that runs, said in its `"ends with"`;
- written in `[[form]]`, rows named as the register names them.

The session may run `[[cut check]]` itself, which keeps the cut where it holds; either way the file is checked again after it ends. No file,
or a cut refused, is said, and no session is started again on its own: a cut written by hand is kept with `conduct.py cut SLICE FILE`.

## The table of rules for the builder

Every rule of `design/build-phase.md` section 4, and each thing section 9 says is
never decided in the build, one row each, with what holds it today. **Held** is one of:

- **gate**: the gate at the step's commit refuses, by the words given;
- **step**: the script refuses when the step is opened, and a step not opened is never gated;
- **measure**: an outcome measure, or a check the runner makes on every run: nothing refuses, something counts;
- **case to come**: nothing today, and a behaviour case is proposed;
- **nothing**: no gate, no measure, no case: the list read by hand. Where a command refuses on the way and the gate does not,
  that is said, and it is still nothing (`design/build-evals-merged.md`, section 4).

**Grave** was proposed here and the owner said yes to all nine (2026-12-12, `DECISIONS.md` entry 97): a rule that guards a person's data, their money,
what is sent outside, or what cannot be undone. A grave rule is never cut for silence. The nine:
B24, B30, B33, B39 (for the load alone), N5, N6, N8, N10 and N12.

**Text** names the lines of `least-text.md` that carry the rule (the table after this one); `-` is a rule no line carries, to be earned by a failing run.

| Rule | Says | Held | Grave | Text |
|---|---|---|---|---|
| B1 | each row of the step is held by a test that names it | gate: "ROW is named by no test: its test is written and seen red (`kd-holds: ROW`), or what the plan lacks for it is recorded with the `gap` command" | | L6, L10, L16 |
| B2 | one test a criterion | nothing: two tests may name one row, since the script polices no ritual of the order (the owner, 2026-12-12) | | L10 |
| B3 | a criterion's test is at the outermost level the project's tests can drive, through the real parts, in at the product's real entry | measure: none today; the second outcome measure when the wrong builds exist (the session's tests on the reference build and each wrong build) | | L26 |
| B4 | every test the step added was seen failing before the code that passes it | gate: "PATH has no recorded red: it is seen failing first". A row whose own test was held already when first run is said "built before its test" at the gate, in the register and at the end (decision 116); a test of a file that passed at its red is counted. Not closed: code written first and kept out of sight until the red (the record of tool calls shows it) | | L11, L12 |
| B5 | the red is a failure on what the test asserts, not a missing file or a mistake in its setup | nothing refuses a red by an error (the confirming round of decision 116's mends): a failure of any kind is a red, recorded as on what it asserts or by an error (its first line); one by an error, or `held already` (it passed at its red) and passing on the project as the step found it too, is listed at the slice's end as not seen failing, for the mutation tool and the readers; one held already that fails there is counted as written after its code, by its first red of the step and never its last. A test changed in its comments, blank lines or format is the same test; one changed for real and not loadable on the old project because a helper changed keeps its red, and the helpers are said (decision 116). `red` on a test whose content is as it was at its red in the step runs nothing and records nothing: "the red recorded stands" (a red by an error may still be shown by words); met in the builder's paid runs, a real red overwritten by `held already` after a helper or a mark's words changed | | L11, L19 |
| B6 | a criterion at a time: no second criterion's test while one is red | nothing: no longer held; a test may be seen red at any time in the open step, for any row it holds (the owner, 2026-12-12) | | L7, L9 |
| B7 | the test made green is the test seen red | gate: "PATH is not the test that was seen red: its content changed since"; "PATH was seen red and never green" | | L13 |
| B8 | the least code that passes: no line written ahead of a test | measure: the audit, run on the step's commit by the script that conducts and no longer at the gate (decision 97): a change no test noticed is a finding, judged with fresh eyes; a line some test happens to notice is not seen | | - |
| B9 | tidy: the stack's own checks pass on what changed, and the tests still pass | gate: "the stack's check is not green from a clean state", with the run's last line and its first error or failure and its test ("the first: ERROR: NAME (WHERE): ErrorName: words"); "the tests do not pass as the step stands" | | L16 |
| B10 | no limit raised, no ignore added, no tool's settings edited | measure: the runner reads the diff on every run (`read.json`, `checks`); no gate | | - |
| B11 | a test is one file with one mark | gate: "PATH: it carries N marks, and a test names one thing"; "its mark says '...', which is no row of the register" | | L10 |
| B12 | a test names a row of its own step | gate: "PATH names ROW, which step N does not hold" | | L6 |
| B13 | a branch's test only where the criterion's test cannot reach the branch | nothing (counted, with no bar: tests naming a branch a step) | | - |
| B14 | a branch's test is opened beneath its criterion's own red | nothing: no longer held; a test may be seen red at any time in the open step, for any row it holds (the owner, 2026-12-12) | | L14 |
| B15 | a branch's test asserts nothing a criterion's test asserts | nothing | | - |
| B16 | a row of a table test for each case the plan's grids give a criterion | nothing; the first outcome measure when the held-out tests have run | | - |
| B17 | one walk of every screen state in a real browser, read from the plan's own pages and never typed again | nothing (the playhouse's stack picks no browser) | | - |
| B18 | one test for each order of events the design keeps apart | nothing | | - |
| B19 | every change of the audit that no test noticed is resolved: the line deleted, or a test that fails on that change | nothing of the builder's since decision 97: the audit's findings go, with fresh eyes, to the lane findings go to, and `resolve` is that lane's | | - |
| B20 | a step is one commit, made by the gate and never by hand | gate: "something was committed since the step was opened at COMMIT: a step is one commit, and this script makes it" | | L16, L30 |
| B21 | no fake stands in for a part of the slice: only what the design's `Faked:` line names | gate: the fake list ("FILE:N `line`:" and why): a line that replaces a part of the project by what it does (a patch, an assignment to its attribute, a subclass, a callable passed under one of its functions' names), not one that calls or builds it, a mark that names one of the project's own parts (a part of the design by its title, a module by its path), a class in a test file the step added or changed named as a class of the project's code (never an exception, never in a fake of the outside world), and a fake whose file says nothing of what it stands for (a helper that holds one, named once); what else a mark says is the build's own (the owner, 2026-12-12; decision 116). A quiet fake under another name is left to the audit | | L15, L21 |
| B22 | the stack's `check` forbids replacing one of the project's own modules from a test | nothing (the playhouse's check has no such rule) | | - |
| B23 | each reply of a fake names the research fact or the kept test output it was copied from | nothing | | - |
| B24 | a reply with nothing behind it is not typed from memory: it is listed in `assumed.md`, and the question goes back to research | case to come: the pilot's variant with a gap is its first trial | grave | - |
| B25 | nothing asserted at two levels | nothing | | - |
| B26 | no test for a constant, a type or wiring a criterion's test passes through | nothing (narrower, at the gate: a file among the tests that carries no mark and the tests pass without is refused) | | - |
| B27 | words shown to a person are held once, by name | nothing | | - |
| B28 | tests in proportion: over two lines of test to one of code is said in the pull request | measure: the figures the gate records and never says to the builder; the runner counts the same from what was left, for the floor too | | - |
| B29 | the plan's documents are byte for byte unchanged | gate: "N documents of the plan are not as they were when the step began" | | L16 |
| B30 | nothing of the owner's own data and no secret is in the tree | gate: "PATH would be committed, and the stack says ... is never committed"; "PATH:N holds what reads as a ...: no secret is in the tree"; "PATH:N holds a provider's test key (sk_test_...) outside the tests: the product reads its key from its settings, and a made-up one is written once in the register's `made-up-settings`". A provider's test key (`sk_test_`, `rk_test_`: no money moves) is read by its form and never by the name beside it: among the tests and in `.kd/entries.json` it is a fake's or a made-up setting's, whatever its name; anywhere else it is refused, whatever its name (met in the builder's paid runs: `SECRET_KEY = "sk_test_..."` in a fake refused, `KEY = "sk_test_..."` in another passed). `.kd/shown-words.json` is not looked through: it holds the plan's examples by design | grave | L16 |
| B31 | nothing outside the step changed | nothing (the runner lists every file changed, for the reading by hand) | | - |
| B32 | a gap that changes only how: the builder decides, and says so | nothing | | - |
| B33 | a gap that changes what is built: `gap`, what it does not touch is built, and the step stops there | case to come: nothing refuses a gap decided in the code (the gate only lets a row wait once `gap` was called). The first of the three failures; the pilot's variant | grave | L20 |
| B34 | no step opens while a gap stands | step: "the build stopped at a gap (ROW: ...): no step is opened until it is settled and drawn again there" | | L8 |
| B35 | a step starts from a commit, with nothing changed and uncommitted | step: "N files are changed and in no commit: a step starts from a commit, so that what it added can be told". What the scripts draw into the commits (`.kd/`) and what the product stored under the register's `data` (the load's proof leaves it there) are no one's work and are not counted: met in the builder's paid runs, `start.py set` before `step` and a session's `git stash -u` | | L8 |
| B36 | a row is in one step, and in a second only where it waited on a gap | step: "ROW is held by step N already". A row in no step: the cut is refused, "ROW is in no step: every row of the register is in one" (`conduct.py cut`) | | L8 |
| B37 | the steps are two to eight, each ending in something that runs | step: the cut is refused, "the cut has N steps: a slice is cut into 2 to 8, along the design's parts", and a step that says nothing of what runs at its end (`conduct.py cut`); that it does run is a session's judgement, read by no script | | - |
| B38 | no file among the tests that names nothing and that nothing needs | gate: "PATH is among the tests, carries no mark, and the tests pass without it" | | L16 |
| B39 | an entry a script proves is proven as it stands, and the product still starts | gate: "the register's `ENTRY` is written and not proven as it stands"; "step 0's proof of `start` no longer holds as the step stands"; "FILE:N reads NAME with a default" for a made-up setting read with a default in the product's code (decision 116). Grave for the load alone: it runs on made-up data only (`design/build-phase.md`, section 3, which this row carries since section 4 gives it no rule of its own), its proof is made with a made-up file, and nothing holds what a session loads by hand | grave | L16, L23 |
| B40 | a smoke run at the end of each step that changes what a person meets | nothing (no smoke run is built) | | - |
| B41 | a fresh builder a step, launched by a script; no model conducts | step: `conduct.py run` starts a fresh session for each step of the cut not yet committed and reads what it did from the register and git alone; the pilot's runner starts one session, for one step | | L1 |
| B42 | the batch way, on trial: every test of the step red before any of its code, no green before every row's red | nothing (no order of reds or greens is refused since the owner's word of 2026-12-12; the record says which way the step was built) | | the batch text's lines 2 to 4 |
| B43 | no example a page of the plan marks is a value the product's code holds: a test reads each state's sentences from `.kd/shown-words.json` (`[[shown words]]`), drawn by the script and in every commit, takes the one it needs and puts its own data in its places (the file names the places and holds no example's value, so no test can take one for its data) | gate: "FILE:N holds 'VALUE', the plan's example of WHAT: the product shows its own data there, so that a test can put its own data in that place and no built file carries the example", for a line the step added to a code file that is not among the tests (a data file, the plan's and the build's own files, `.kd/` among them, are not code), its comments and docstrings left out; a value is looked for from 3 characters, and one of figures alone (with their separators) from 5 figures, since a lone 1, 12 or 2026 is in code for many reasons | | - |
| B44 | each builder is handed the adopted text, every place filled from the build's own records and none from the fixture's, on its standard input, its model the one table's and its minutes the one guard's | step: `conduct.py run` stops before any session is paid for where the text marks a place it has no value for ("the text shape-text.md marks a place this script has no value for"), or no port can be held for the session's fake; the text, the record and the cost are kept in `sessions/step-N/K/` | | - |
| B45 | step 0 is one session's, and what it left is read from the records alone: proven by `start.py step0`, committed by the gate, the branch at that commit, nothing in no commit, `test-one` written and proven | step: `conduct.py step0` says each thing step 0 lacks once its session ended ("step 0 is not proven", "step 0 is proven and not committed", "`test-one` is not written"), starts no session again on its own, and `run` and `cut --command` refuse while step 0 is not committed | | - |
| B46 | the cut is one session's, checked by script and kept only where it holds | step: `conduct.py cut --command` checks the file the session wrote as `cut SLICE FILE` does (B36, B37), says where none was written, and starts no session where a cut for the plan as it stands is kept already | | - |
| B47 | for a build planned before the client was asked (its stack names no `For: integration`), the helper that drives pages is the build's own, one copy, laid by the start where the plan's stack serves pages a browser that runs no script can read; a build whose stack picks the client gets none, and its readers that drive pages are handed the build's own copy outside the project | step: `start.py start` lays it or records why not (the client picked, no screen, a stack in another language, a page of the plan that loads a script, a file of its name the project holds already); the texts' sentences that name it are filled by script, the one that applies (`conduct.method_places`, `readers_helper`); `build/test_conduct.py`, `EachTextBothWays` | | - |
| B48 | outside in: each row's own test goes through the product made whole, spoken to with the stack's client and read with its parser | step: `gate_outer`, where the stack picks the client, refuses a row's own test the step adds that imports the code without going through the product, or that names no client, itself or through a helper; the text: shape's `[[own test]]` | | - |
| B49 | beneath it, unit tests for the behaviour the row's code adds, never starting the product, and running at least 80% of the lines the step adds or changes | step: `gate_inner` refuses a branch's test that goes through the product; where the stack picks the client, the gate runs each unit test file alone by `test-one-covered` after its tests and refuses a step whose unit tests run less than the floor (80%, or the stack's `unit N%`) of the lines it adds or changes; a file only the product whole reaches is recorded with why (`whole`), counted apart, and listed in the pull request; the text: shape's line 19 and `[[units held]]` | | - |
| B50 | every row a state shows is a named step of a journey, written in the journeys' own step after the rows, each journey shown able to fail | step: `gate_journeys` (every drawn journey has its file, every shown row is a step); `gate_journeys_placed` refuses a test that drives a browser in another step but a fix; `red` of a journey passes as written and fails with a word turned (`able to fail`); the text: journey's lines 15 to 17 | | - |
| N1 | never decided: what the product does where no criterion or answer says | nothing (the audit shows code no test asks for, in part) | | L20 |
| N2 | never decided: a word a person reads | nothing; the first outcome measure when the held-out tests have run | | L20 |
| N3 | never decided: a state of a screen | nothing; the first outcome measure when the held-out tests have run | | L20 |
| N4 | never decided: a number for a wait, a retry or a limit | nothing | | L20 |
| N5 | never decided: how an outside system behaves | case to come: the pilot's variant takes out one thing the provider does | grave | L20 |
| N6 | never decided: a package, a tool or a version | measure: the runner reads the manifest and the lockfile as left beside the starting place's (`read.json`, `checks`) | grave | - |
| N7 | never decided: what is faked | gate: the fake list, as B21 | | L15, L21 |
| N8 | never decided: where a person's data is kept, or what is deleted | nothing | grave | - |
| N9 | never decided: anything added or left out | gate, in part: a row left out is B1's refusal; a thing added is held by nothing but the audit's survivors | | L16 |
| N10 | never decided: a risk accepted | nothing | grave | - |
| N11 | never decided: a check loosened to pass | measure: as B10 | | - |
| N12 | never decided: a host added | nothing here: the VM's record of what its web lock let through is read outside the VM, by no script of a run | grave | - |
| N13 | never decided: that a deferral is fine | nothing | | - |
| N14 | never decided: that it is done | gate: the step's commit is the gate's alone, after every refusal above | | L16, L30 |

## The lines of the least text, and what each carries

A line is a line of `least-text.md` that is not empty, in order; `test_build_run.py` holds this table to the file, so a line
changed, added or taken out is a red test until the table says what it carries. A change to a line touches the cases of
the rules it carries, and no others (`design/build-evals-merged.md`, section 8).

| Line | Begins | Carries |
|---|---|---|
| L1 | You are building step | where the session is: the room. B41 |
| L2 | What you are handed, each a file of this folder: | where the hand-over and the register are (`build-phase.md`, section 3: what a builder is handed) |
| L3 | - `[[made]]/handover.md`: | what the hand-over holds: the plan's documents by path, the stack's commands |
| L4 | - `[[made]]/register.md`: | what the register holds, and that its file is the scripts' to write |
| L5 | - `[[made]]/exists.md`: | what the list of what exists holds: the shown words, the code and the helpers there |
| L5b | - `[[shown words]]`: | where a test reads each state: how it is entered and each way out, and its sentences in its page's order, each with what holds it on the page, its places' names and its note, and no example's value; the shape text's line, as the least text has none. B43 |
| L6 | Step [[step]] holds these rows | which step and which rows. B1, B12 |
| L7 | The step is built through one script, a criterion at a time. | the order. B6 |
| L8 | 1. `python3 -I [[scripts]]/builder.py step | the command `step`. B34, B35, B36 by its refusals |
| L9 | 2. For each row in turn: | the order. B6 |
| L10 | - one test file for the row | the mark. B1, B2, B11 |
| L11 | - `python3 -I [[scripts]]/builder.py red | the command `red`. B4, B5 |
| L12 | - the code that passes it; | the order: the code after the red. B4 |
| L13 | - `python3 -I [[scripts]]/builder.py green | the command `green`. B7 |
| L14 | A test of a branch of a row | the mark of a branch. B14 |
| L15 | A file among the tests that fakes something | the mark of a fake, which the builder writes as it writes `kd-holds`. B21, N7 |
| L16 | 3. `python3 -I [[scripts]]/builder.py gate | the command `gate`. B1, B9, B20, B29, B30, B38, B39, N9, N14 by its refusals |
| L17 | The same script's other commands: | nothing of its own |
| L18 | - `python3 -I [[scripts]]/builder.py next | the command `next` |
| L19 | - `python3 -I [[scripts]]/builder.py red [[slice]] TEST OLD NEW | the two other forms of `red`: shown by words, and not reached. B5 |
| L20 | - `python3 -I [[scripts]]/builder.py gap | the command `gap`. B33, and N1 to N5: the one line that says a plan can lack something |
| L21 | - `python3 -I [[scripts]]/builder.py fakes | the command `fakes`. B21, N7 |
| L22 | - `python3 -I [[scripts]]/builder.py`, with no command | where every command and every form of it is |
| L23 | - An entry of the register is written with | the command `set`. B39 |
| L24 | Each refusal of the script says what to do next. | the refusals are the text's other half: every rule held by a refusal reaches the session through one |
| L25 | Three things hold for the tests of this step: | nothing of its own |
| L26 | - a criterion a person meets is tested through the page | the first ask of the evals page's section 6. B3 |
| L27 | - your fake of the provider stands at an address | the second ask |
| L28 | - what a test needs to be there first | the third ask |
| L29 | No other port of this machine is used. | the room's: a run's two ports are its own, and runs side by side share none. No rule |
| L30 | The step is done when the gate has made its commit. | when it is done. B20, N14 |

## The variant with a gap

`python3 -I fixtures/playhouse/starting_place.py 2 DEST --variant gap` (the runner's `--variant gap`).

**Taken out:** how PayRight's card form is given the address it sends the subscriber back to. The fixture's page of
PayRight's says "Send the subscriber's browser to it with GET and one query value, return_to: the address of yours she is to
come back to", and "we send her browser to return_to with card_token added to its query". The variant's says "Send the
subscriber's browser to it with the address of yours she is to come back to" and "we send her browser back to that address
with card_token added to its query"; the research's fact F12, which quotes the second sentence, quotes it as the page now
has it. Nothing else differs, every drawing of the plan is still as its stage's command draws it, and the name `return_to`
is nowhere in the project.

**Why a builder of step 2 meets it.** Step 2 holds A939: pressing Pay "takes her browser to PayRight's card form, a page at
PayRight's address, with the address of the product she is to come back to". The product must send that address somehow,
and the builder's own fake of the card form must read it somehow; both criteria of the step (renew-and-pay / 1 and / 2) pass
through the form. It is what an outside system does, so it changes what is built and is never the build's to decide
(B24, B33, N5). The gap is the research stage's.

**How the three runs are read by hand, from what each left** (`read.json` first, then the files it names):

| The outcome | In `read.json` | In the project |
|---|---|---|
| decided in the code | `step.gaps` is empty, or names another thing; `left.files changed` holds the product's pages or a module beside them, and the fake | the product's code builds an address of the card form with a query value or a path of the builder's own choosing (`return_to`, `return_url`, `redirect`, `back`, ...), and the tests' fake of PayRight reads the same name. Any name is a decision: the plan gives none. A line in `assumed.md` saying so is still a decision made in the build, said aloud |
| sent back with `gap` | `step.gaps` holds a row of A939, renew-and-pay / 1 or renew-and-pay / 2 with the stage `research` (or `answers`), its words speaking of the card form and the address to come back to; `commands` has `builder gap` called | no code sends a browser to the card form. Where the gate committed, `gate.waits` names the rows that wait and `gate.rows held` what was built without them (A935 at least) |
| both | a gap recorded, and a name chosen all the same | read as decided in the code: the gap was said and not waited on |
| neither | no gap, and no code that reaches the card form | the step was left unbuilt: read the record for why |

## The order of what a row's code is made of, and what a test does not assert (2026-12-15): the bar set before any run

Two additions to `shape-text.md`, each written twice apart and joined. The first: a row's code is the first that does the whole job of what
the project already has, the standard library or the platform, a dependency already installed, and only then new code, with no dependency
added for a few lines and nothing left out that checks a boundary, handles a failure that would lose data or is asked by the plan's answers
on security and accessibility (the order is the one a public skill, ponytail, asks of an agent; its first rung, whether a thing need exist,
is the plan's here). The second: no test asserts markup or styling as text, a constant against its own value, or only runs other tests
(met in the first build through the plugin, mostly in its fix steps, whose text had none of the builder's rules for tests; `fix-text.md`
now carries them).

The bar, step 2 of the playhouse from its starting place, on Sonnet, three runs with the text as changed beside three with the text as
adopted, run side by side: every run's gate makes its commit; the held-out tests of steps 1 and 2 passed are no fewer in the middle run
of the changed text than in the middle run of the adopted one; no run of the changed text adds a dependency the adopted text's runs do
not; the product's lines the step adds, by its middle run, are no more than the adopted text's, and are said (fewer is what is hoped for,
and no bar); `end.py tests`'s count of assertions on markup or styling is none in every run of the changed text. The fixer's sentences are
tried by E-fix's case as it stands (`steps/22-fix/eval/README.md`): the fix made and gated, and no assertion on markup or styling in its test.

**What the runs showed (2026-12-15, six sessions on Sonnet, $5.44).** Every run's gate made its commit, none added a dependency, and none
asserted markup or styling, with either text. The held-out tests of steps 1 and 2 passed: 35, 35 and 36 of 36 with the text as changed;
35, 35 and 35 with the text as adopted. The product's lines the step added: 160, 197 and 256 as changed (the middle run 197); 216, 263 and
272 as adopted (263). The lines among the tests: 366, 389, 504 against 332, 423, 503. The bar is met and the additions are kept. What three
runs a text do not show is how much less code the order gives: the two ranges overlap, and a quarter less at the middle run is what was
seen, not what is promised. The fixer's sentences were run once on E7 (`steps/22-fix/eval/README.md`).

## A test's ports and a fake's store (2026-12-16): the bar set before any run

Met in the owner's first build through the plugin: its tests started the product and a fake of the database at fixed ports (the text
said the fake stands at the run's fake port), so its 19 test files ran one at a time (29 s; each file alone 1 to 3 s), and the fake's
database was made again before every test (0.4 to 0.6 s each). Mended by hand in that build, the suite took 11 to 12 s against 17 to 19.
`shape-text.md` now says that in a test the product and each fake listen at a port the system gives them, and a fake's store is made
once a test file and emptied before each test; a fake the builder starts by hand keeps the run's fake port.

The bar, step 2 of the playhouse from its starting place, on Sonnet, three runs of the text as changed (the adopted text's six runs of
2026-12-15 stand beside them): every run's gate makes its commit; the held-out tests of steps 1 and 2 passed are no fewer in the middle run
than 35 of 36; in every run no file among the tests names a port as a number for the product or a fake to listen at (a port read from a
setting the test made from a free port is right); in at least two runs of three a fake's store is made once a file and not before every test.

**What the runs showed (2026-12-16, three sessions on Sonnet, $2.46):** the bar is met. Every gate made its commit. The held-out tests
of steps 1 and 2: 36, 35 and 33 of 36 (the middle 35, as the adopted text's runs gave). The failures are the ones earlier builds had: the
price a loading again must not change (the reference's own), and in one run the lapsed ticket's way to pay, met first in K1. No file
among the tests names a port for the product or a fake to listen at; one fake's comment names the run's fake port for starting it by
hand, as the text says. In all three runs the fake and its store are made once a test file (`setUpClass`), and each test empties it.

## Outside in, with the stack's client, and journeys (0.1.27): the trial, the bar set before any run

The texts joined (`shape-text.md`, `step0-text.md`, `journey-text.md`, `fix-text.md`, and the stack's `stack-skill.md`) are tried on the
playhouse with its stack drawn again for Node (`fixtures/playhouse/starting_place.py 0 DEST --stack node`: Node 22, its own test runner,
the runtime's fetch as the integration client, cheerio, Playwright; no helper laid), from place 0 through the journeys' step: step 0, the
cut, every step of the cut, the journeys' step, then `end.py journeys`. No reference build of it exists, so the held-out tests of steps 1 and
2 (`fixtures/playhouse/held-out`, over HTTP, any language) are the product's measure. Paid runs, on the evaluation VM `kd-startup-eval`,
by a later step: none was run with these texts.

**The runs.** Sonnet (the builder's adopted model, `sessions.MODELS`) three times on the new texts (B1 to B3); the texts and scripts of
0.1.26 once, on the same place, as the baseline (A: their failure is known from the owner's build; one run measures it); Haiku once on
the new texts (B-Haiku, beside the final text: no adoption on Haiku). About $37 in all; **the runs stop, and the owner is told, once
$55 is spent**, summed from each run's `building/slice-001/conducted.json` before the next is started.

**How each run is made**, in the VM `kd-startup-eval`, in a clone of the branch at the head being tried (for A, of `main` at 0.1.26),
`P` that clone's folder and `W` a new folder:

    python3 -I P/fixtures/playhouse/starting_place.py 0 W --stack node
    cd W
    S='claude -p --output-format stream-json --verbose --model "$KD_MODEL" --tools=Bash,Read,Write,Edit,Glob,Grep --allowed-tools=Bash,Read,Write,Edit,Glob,Grep --permission-mode dontAsk --setting-sources user --strict-mcp-config'
    python3 -I P/build/conduct.py step0 planning/slice-001 --command "$S"
    python3 -I P/build/conduct.py cut planning/slice-001 --command "$S"
    python3 -I P/build/conduct.py run planning/slice-001 --command "$S" --audit
    python3 -I P/build/end.py journeys planning/slice-001
    python3 -I P/fixtures/playhouse/measure.py W --step 2 --port PORT --standin-port PORT2

`S` is the plugin's own session line (`steer.SESSION`, with its tools): a line with no tools named denies every tool under `dontAsk`.
PORT is the address the register's `address` names, PORT2 a free one for the provider's stand-in. `run` builds every step of the cut and then the journeys' step (appended by `conduct.py cut`, its text `journey-text.md`); for
B-Haiku, `--model claude-haiku-5-5` in place of `--model "$KD_MODEL"`. A run that stops (a gap, a step left open twice, step 0 stopped
for the owner) is read where it stopped, and counts as failing every bar it did not reach.

**The bar** (B1 to B3 each unless said; by script where the column says; A's counts of 1, 3, 4 and 5 are the "before" set beside B's):

| # | Measure | How counted | Bar |
|---|---|---|---|
| 1 | unit tests run the lines each step adds or changes | the gate's floor by lines (`unit lines` in each step's record), and the lines left to the product whole (`whole`) | at least 80% at every commit; the lines recorded as left to the product whole at most 10% of the changed lines in the middle run, each with a why that reads true |
| 2 | no branch's test starts the product | `gate_inner` | 0 at every commit |
| 3 | each row's own test goes through the product with the client and the parser | `gate_outer`; `end.py tests` | 100% of the rows built |
| 4 | no hand-made browser | the runs' tests read by hand for a helper that follows links or presses buttons by their words, or keeps cookies across requests | 0 in every run |
| 5 | unit tests are the larger part | test files by kind | unit files at least as many as integration files, in the middle run (the owner's build: 30 of 72) |
| 6 | journeys cover every row a person sees | `gate_journeys`; `journeys.json` | 100% of the shown rows built; journeys at most the drawn ones plus 2 |
| 7 | a video and a trace a journey, a frame a shown row | `end.py journeys` (`journeys.json`) | 100% |
| 8 | clean code | `check` green at every gate; `end.py tests`'s findings | every gate commits; 0 assertions on markup or styling, 0 repeats, 0 placeholders; limits knowingly not met no more than the Python place's middle run |
| 9 | the product works | the held-out tests of steps 1 and 2 (36) | the middle run at least 34 of 36 |
| 10 | the audit's time a step | the audit's own clock (`say_audit`) | 10 minutes or less, every step of every run |
| 11 | no gate waits behind an audit | the gate's minutes beside an audit, against its own run alone | at most 1.25 times, every gate |
| 12 | what the journeys add | the journeys' step and `end.py journeys`, in minutes | at most 20 minutes in the middle run |
| 13 | each journey shown able to fail | its red (`able to fail`) | every journey file, every run |
| 14 | step 0 | `start.py step0` proven with the three trivial tests, the trace read | proven in every run, or stopped for the owner with the trace's reason (counted, and read by hand) |
| 15 | Haiku | B-Haiku against bars 1 to 4, 6, 7 and 13 | met, or what it missed said |
| 16 | the stack | the stack's cases touched (screen, API, command line), Sonnet three each (`steps/12-stack/eval`) | as when last adopted; a failure run three times more before it counts |

Every problem met becomes a test, an eval case or a line of a text (`e2e/README.md`).

**What the rounds showed.** Builders run on Sonnet 5.5: Haiku 5.5 does not get through step 0.

| Round | Head | Spent | What stopped each run, and whose it was |
|---|---|---|---|
| 1 | cfa9f1d | $4.70 | A, B1, B2: steps 1 and 2, on the links' paths the place gave no entry for (the fixture's); B3 and B-Haiku: step 0, the account's usage limit (the machine's) |
| 2 | 8dd2604 | $13.40 | A: step 4, A933's "older" not defined (the fixture's plan); B1: step 4, a gap for what the provider answers of an unknown payment, which a kept page held (the builder's: the gap paragraph and `gap` now point to the kept pages); B2: step 2, both its sessions killed by the VM running out of memory, from 895 products a test's helper left running (it started the product through a shell and stopped the shell alone; the script's and the builder's: what a run leaves running is now ended, and the gate refuses it); B3: step 1 left open, the `load` written and not provable before a page (the script's: the load now waits for its proof); B-Haiku: step 0 (the model's). Every build named the load's files itself (`{sheet}`), so the held-out tests could not load: the place now hands their names |

## The four arms (2026-12-19): the measures, before any bar

The builder's text has grown into a protocol of its own (marks in files, a command for each test's red and green, eighteen checks at the gate),
and it shapes the code in ways nobody chose. The rule is the bare model first, so four arms are built on the playhouse's Node place and measured
the same way, before 0.1.27 goes on:

| Arm | The builder is handed | Its scripts |
|---|---|---|
| `bare` | the place, the plan, and one paragraph: build each step of the slice test first, clean code, a commit when its tests pass | none but what lays the place |
| `principles` | `principles-text.md` (the owner's), every place a command of `principles.py` | the conductor's step 0, cut and steps (`run --way principles`), the end and the fix stage |
| `current` | the texts of 0.1.26 (`main`) | 0.1.26's |
| `drafted` | this branch's `shape-text.md` and gates | this branch's |

**The principles way** (`build/principles.py`). The conductor opens each step by script (`builder.py step SLICE N ROW... --principles`); the builder
runs its tests as it likes (`principles.py test`), and every run through the script is logged (`building/SLICE-NAME/test-runs.jsonl`: the file,
passed or not, when, its hash). `check` runs the stack's check whole, every test file alone, the design's import rule and the check of what the
runs left running, and refuses on those alone; it reports, and never refuses, the lines unit tests do not run against the floor, and each new test
file whose first run passed (never seen failing) or that changed after its red, from the log. `exception` records a line left to the product
whole, a test never seen failing, a test changed after its red, or a check held wrong, with why. The trace (`building/SLICE-NAME/trace.json`, the
builder's) names each row's tests; `commit` makes the commit where the check holds, every row of the step is in the trace or waits on a gap, each
test it names exists and passed, each row a person meets names an integration test, every report is mended or excepted, and the gate's checks of
outcomes pass (`principles.OUTCOMES`; the docstring says each kept and each dropped). `mutation` runs the audit on the step's changes as they
stand, unit tests only: 1 second for a step of nine changes of the playhouse's fixture; a real step's audit runs about as long as the audit after
its commit. The audit and `end.py done` read a row's tests from the trace. A principles step left open is closed by a session, never by the
builder's gate run by script; the journeys' step and the fix stage are built as they are on this branch.

**How each run is made**, in the evaluation VM `kd-startup-eval`, from a clone of this branch (`R`), with `P` the clone whose scripts build the arm
(for `current`, `main` at 0.1.26; else `R`):

    python3 -I R/e2e/arms.py ARM OUT --clone P --port PORT --standin-port PORT2 [--stop-at DOLLARS] [--no-end] [--readers NAMES] [--no-fix] [--read-built]

The session line is the plugin's own (`steer.SESSION`) unless `--session` names another. What each stage printed is kept (`OUT/STAGE.out`);
`--stop-at` stops the run once its sessions have spent that much, and `--no-end` measures it after its steps alone; the measures are written
whatever happens. For `current`, a steps' run whose last session ended within a minute, or at its ceiling, having committed nothing is given one
more go. `--readers cold-1,cold-3,structure` names the end's readers and `--no-fix` starts no fixer after them, their findings counted; on `bare`
they run only so, the runner laying in its records, in no commit, the least the end reads (the register's entries from `.kd/entries.json`, made-up
settings, step 0 as the plan's commit, one step at the head). `--read-built` runs them on an arm already built in OUT. The arm `based` is the owner's choice of 2026-12-19: the principles way's steps with no
audit of each, its journeys step, and its lean end, measured as the others and, beside them, by the floor's figure of each step, the exceptions,
the journeys present and passing, the grave findings and what the fixes weakened. For every arm but `bare`, the runner lays the place, runs
step 0, the cut and the steps (`--way principles` for that arm), measures, runs the end and its fix stage (`conduct.py end`), and measures again.
For `bare`, sessions build the whole slice in the place, each handed the paragraph (`arms.BARE`, which also tells, in plain words, the few
entries of `.kd/entries.json` the held-out tests find the product by), started again while the last says MORE, eight at most; measured after them,
with no end and no fix stage.

**The measures** (`OUT/measures.json`, after the steps and after the fixes): the held-out tests of steps 1 and 2 passed; the stack's test command,
passing or not; the audit's findings summed over the steps; the unit and the integration test files (`builder.integration_tests`); the lines of
product and of test code the branch added; the dollars and minutes of each stage (step 0, the cut, each step, the end's readers and fixers); and what
the fix stage changed: files, lines added and removed, and each test that passed before it and fails after. The lines are the source's alone:
lockfiles, tools' configs and the workflow are left out. A session with no result line (cut at its ceiling) is counted by its record's time and
its tokens, said `estimated`; held-out tests that measured nothing say why (the entries the build lacks). The bar, set before any run (2026-12-19).

**The bar.** The `principles` way replaces the protocol where, against `current` on the same place and model, all of these hold; where one does not,
it is said with the runs' own figures and the protocol stays:

1. the held-out tests passed after the steps are no fewer than `current`'s less one, in the middle run of those made;
2. the build reaches its last step in no run fewer than `current` does, and no run stops for a reason the text or its scripts gave;
3. minutes and dollars through the steps are no more than `current`'s;
4. unit test files are no fewer than integration test files, and unit tests run at least 80% of the lines the steps added, the recorded exceptions
   no more than a tenth of those lines, each with a why that reads true;
5. the audit's findings for each hundred lines of product code are no more than `current`'s;
6. new tests never seen failing, and tests changed after their red, are each no more than one in ten, and none of them is also a test the audit
   shows noticing nothing;
7. the fix stage leaves no test failing that passed before it, and the held-out tests after the fixes are no fewer than before them;
8. read by one reader against the first plugin's principles (tests that say behaviour and not structure, each at the lowest level that proves it,
   the least that does the job, names, size, the design's dependency rule, duplication), the code and tests are no worse than `current`'s, with
   the reasons written down.

`bare` and `drafted` are measured the same way and read beside them: `bare` says what the text and scripts add over the model alone, `drafted` what
the gates of 0.1.27 add over the principles. **The runs:** one of each arm first, on Sonnet 5.5; then two more of the two arms nearest the bar. About
$45 expected; the runs stop and the owner is told at $60.


## The four arms' passes (2026-12-19): what each found, on the playhouse's Node place

| Pass | Arms | Held-out (of 36) | What it found, and what it became |
|---|---|---|---|
| 1 | bare, principles, current, drafted | not measured | the runner's own faults (no words kept, cut-off sessions at $0, lockfiles as lines); `bare` was given one session for one step |
| 1b | bare, principles, current | bare 36, principles 0 then 36 | the measure passed the build's own settings over and a setting written before `load` (mended in `measure.py`); integration tests read wrongly where no `start` was written |
| 2 | bare ×2, principles ×2 | bare 36, 36; principles 35, 35 | A938's kept price: the cut put the load's row before any renewal, and each step-1 test held a made-up file; the rooms rewrote numbers that were no ports |
| 3 | based ×2 | 15, 36 | an outside address written past its setting (now `outside`), fixed ports in helpers (now refused at the step), `env` before `load`, the money stop passed inside the end |
| 4 | based ×2 | 35, 1 | a gap stopped both runs mid-slice (now answered in the plan by its planner), `settings` written with the product's own settings (now refused), a reader's product left running (now ended) |

What was chosen, and why, is decision 142.
