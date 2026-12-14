# The end of a slice (stages 18 to 23): the rules

The table of rules `design/end-evals.md` section 1 asks for before any case: every rule of
`design/build-phase.md` sections 5 to 8, one row each, with what holds it today. Written at
step 10, part one, beside `build/end.py` (the scripts at the end of a slice). The free proofs
of section 4 of the page, as commands for the evaluation VM, are in `proofs.md` beside this file.

**Held** is one of:

- **script**: a command of `build/end.py` names it, in the finding form of `design/end-evals.md` section 3,
  proven both ways by `build/test_end.py`;
- **script to come**: a script the page assigns to a later step (11 to 13), not written;
- **case to come**: a paid case of the page (E1 to E10), not run;
- **nothing**: no script and no case: the list read by hand.

**Grave**, decided by the owner (`DECISIONS.md`, 119; `design/end-evals.md` section 11, point 4): a rule that guards a
person's data, the owner's own, what is sent outside, or what cannot be undone. The page names
five; they are six rows here, since its first names two scans: **S18, S19, F4, F12, Q9, Q14**.
Nothing else is grave by rule: a finding a script gives may still be marked grave by the check
(a secret, the owner's data, a field the plan keeps out of the log).

## Stages 18 and 19: the scripts (`build-phase.md` section 5)

| Rule | Says | Held | Grave |
|---|---|---|---|
| S1 | every row of the register is held by a test that ran | script: `end.py done`: "ROW is held by no test"; "TEST, the test of ROW, does not pass" (each `kd-holds` file run alone by the register's `test-one`); "ROW waits on a gap" | |
| S2 | the README is followed from its first command on a clean clone | script: `end.py done`: "the project has no README"; "`COMMAND` fails on a clean clone"; the register's `start` is started and asked at its address. Who writes the README is not said by the design (`end-evals.md` section 10) | |
| S3 | no comment cites a planning file | script: `end.py done`: "a comment cites a planning file". A file with a `kd-fake` line may cite the research its replies were copied from (a research stage's file, a page research kept, a test of an open fact), as section 4 of the design asks: counted, not named | |
| S4 | what the design keeps for later slices is there | script, in part: `end.py done` finds each name the design's `## Kept for later slices` writes in backticks in the code; where it writes none (the playhouse) it says "read by hand" | |
| S5 | a test never reads today's date | script: `end.py done`: "a test reads today's date". The reference's test of A944 read it, the reference's fault (the design fakes the clock), and was changed by hand: `proofs.md`, "The reference's clock" | |
| S6 | every setting the code brings that the plan does not name | script: `end.py brought`: a setting the code reads (Python) that neither the register's `settings`/`made-up-settings` nor the plan names; other languages "not read" | |
| S7 | every route the code brings that the plan does not name | script: `end.py brought`, Python's reader alone (a framework's decorators, a handler's `do_` methods): a route whose first part begins no address of the register or the plan. Another stack: "not read", on the list read by hand | |
| S8 | every log field the code brings that the plan does not name | script: `end.py brought`: the log the product wrote while the build's tests ran in a clean copy; a field the plan keeps out of the log is grave | |
| S9 | every package the code brings that the plan does not name | script: `end.py brought`: the manifests (`pyproject.toml`, `package.json`, `requirements*.txt`) | |
| S10 | each thing brought is held against the plan's rules | script, in part: the plan's "the X is kept out of the log"; for the rest a thing brought is listed, and judged by hand | |
| S11 | every state of the plan reached and captured in a real browser | script: `end.py screens`: a state the register's rows name with no page saved is named; each saved page captured behind `capture`. A build's helper that saves each page under its state's name is **not built** (`end-evals.md` section 10); for the playhouse's proofs, `fixtures/playhouse/end/pages.py` reaches each state the reference builds and saves it, in the VM | |
| S12 | each state measured as planning measured its pages (contrast, names, target sizes, order of headings) | script: `end.py screens` calls `screens/screens.py`'s own measure: its markup reading (`page_problems`) and its measure as drawn (`opened`, behind `measure`) | |
| S13 | each state set beside its planned page | nothing here: the build's own tests compare a page's markup with the plan's (decision 103); how it looks beside the plan's is the walk's and the owner's | |
| S14 | from the second slice, each state compared with the capture kept at the merge of the slice that built it; a difference on a screen this slice's plan does not touch is a failure | script: `end.py compare`: a failure where no row of the slice names the state; listed for the owner as before and after where one does; a state kept and not captured now is a failure. The rule of no difference is `no_difference`, figures `CHANNEL` and `SHARE`, provisional | |
| S15 | the outside world again: planning's tests of open facts run again, the fakes' replies compared | **script to come**: what it needs (a record of what each fake was sent, the provider's test side, the comparison) is in `proofs.md`, "Left for a later step" | |
| S16 | known advisories | script: `end.py scans`, against a saved list (`--advisories`, else `advisories.json` in the build's folder); none saved is said | |
| S17 | the lockfile held | script: `end.py scans`: the stack's install on a clean copy fails, or changes a file the repository holds | |
| S18 | no secret in any commit to be pushed | script: `end.py scans`: every commit of the branch since it was made, by the start's own shapes of a secret | grave |
| S19 | none of the owner's own data in any commit to be pushed | script: `end.py scans`: each file `sources.md` lists, read where it is; a value named by its column, never shown. A file not readable where the scan runs is said | grave |
| S20 | who may import whom, from the design's parts | script: `end.py imports` (Python): a module is the part whose title holds its name; a module of no part is said | |
| S21 | the mutation tool once a slice on the tests that import the code; its survivors are findings with file, line and nearest row, never a refusal (decisions 101, 106) | script: `end.py mutation`: mutmut's settings written in a clean copy, the tool behind `mutate`; "not run: no tool for this stack" elsewhere. Code reached by no such test is listed as not reached. Beside the survivors, however the tool ran, each test the build never saw failing on what it asserts (held already at its red, or not reached there) is a finding with its file and row, never grave; so are each test written after its code, each row built before its test, each mark shortened since its red and each limit of shape knowingly not met, all in this one place | |
| S22 | the stack's checks run once a slice: its security reading, its advisories and licences (decision 108) | script: `end.py once`: each picked row's own command run once in the project, each place it refuses a finding; a row not picked said as not run, with the stack's reason | |

## Stages 20 and 21: the readers (`build-phase.md` section 6)

| Rule | Says | Held | Grave |
|---|---|---|---|
| R1 | three blind cold readers (two for a light slice), each on a clean copy with no plan, no history and no remote | script: `read.py cold`: the project as it stands but its planning folder and `building/`, in one commit with no remote (`build/test_read.py`; and on the end place and P, naming nothing of the fixture, the reference, the held-out tests or a key: `fixtures/playhouse/test_end_place.py`); the runner's `cold` arm starts from it, in a folder and home of its own; case to come: E1, E3 | |
| R2 | each cold reader reads all the code and tests, follows the README from its first command, and probes every suspicion by running it | case to come: E3 | |
| R3 | three things added to kad's brief: the older code each new thing runs beside, probed as a pair; the state where each action is refused, and what the person can still do; malformed input, a wrong setting, a bad start | case to come: E3 | |
| R4 | the walk: every criterion and every screen state on the running product, as a person would; each answer with real harm and each `Either way` made to happen: holds, does not hold, could not be reached | script: `read.py items` lists the rows, each state (each way in where there are two), each answer of high or medium harm and each open fact's `Either way`, cut to the steps built; `read.py walk` refuses a walk that leaves one unlisted, names an unknown one or a line not of the form; the runner's `walk` arm starts the product and the stand-in for it; case to come: E1 | |
| R5 | after every refusal the walk tries every other action | case to come: E1 | |
| R6 | the angle readers, once a slice, each with its angle's principles and nothing else | case to come: E2 | |
| R7 | the security reader works on the running product and tries what each security answer forbids | case to come: E2 (P1, P2) | |
| R8 | the reliability reader makes each outside failure happen on the running product | case to come: E2 (P4) | |
| R9 | the accessibility reader drives every state by keyboard alone | case to come: E2 (P5) | |
| R10 | a change of structure the structure reader proposes is never a fix: it goes back to the design stage | nothing | |
| R11 | every finding is a lead until a run shows it | case to come: E5 | |
| R12 | matching: one session says which findings are one defect; a script counts them and prints the estimate of what no reader found | script: `read.py match` refuses a finding in two groups or none, and prints the defects, the readers of each and Chao's lower bound of what no reader found; the runner's `matching` arm; case to come: E4 | |
| R13 | each angle's yield is counted per slice | script: `fix.py kept`: each reader's findings, the defects it is in and those it alone found, from the readers' files and the matching's groups kept in the build's folder (`read/`); not recorded where they are not kept | |
| R14 | the cold readers are never shown the plan; a blind finding that contradicts a criterion goes back to planning | script, the first half: the cold copy holds no plan (`build/test_read.py`), and the runner lays the place for a cold reader outside its run's folder and gives it no script and no `[[handed]]`; the second half: nothing | |

## Stage 22: a finding and its fix (`build-phase.md` section 7)

| Rule | Says | Held | Grave |
|---|---|---|---|
| F1 | a finding is fixed only once a run confirms it | case to come: E5 | |
| F2 | a finding to verify, and every angle reader's, is tried once by a fresh session: reproduced, or listed as not reproduced and shown | script: `fix.py leads` refuses a file of leads that leaves an angle reader's finding, or one its reader did not run, untried, and prints each not reproduced with its command and what it gave; the runner's `lead` arm; case to come: E5 | |
| F3 | each confirmed finding goes one of five ways (the fix; planning; research; the owner; a line in the pull request) | script: `fix.py sort` refuses a sorting that leaves a confirmed finding out, sorts one not confirmed, or goes back to planning naming no stage; the runner's `sorting` arm; case to come: E6 | |
| F4 | the plan wrong about the outside world goes back to research and the tests of open facts, and is never fixed on a guess | case to come: E6 (K2's fake reply) | grave |
| F5 | one fresh fixer, each confirmed finding handed with its reproduction and no mechanism | case to come: E7 | |
| F6 | the reproduction becomes a test seen red by the script, then the fix, then green | script: `builder.py step SLICE N --fix FINDING...` holds findings in place of rows; a test marked `kd-fixes: FINDING` is seen `red` and `green` as any step's; `fix.py fixed` records each red with the code changed before it (`build/test_fix.py`) | |
| F7 | a criterion's test that should have caught it is corrected and keeps what it asserted | script: a fix step may correct, and see red, any criterion's test; the gate refuses, at every step, a test file that carried a mark and asserts less than when the step began (Python's syntax tree, else the usual words of an assertion); case to come: E7 | |
| F8 | a change of structure is never a fix | nothing | |
| F9 | the fix passes the same gate as a step | script: a fix step's gate is `builder.py gate` with every one of its checks (`build/test_fix.py`, `test_a_fix_steps_gate_runs_every_check_a_steps_gate_runs_and_nothing_is_skipped`) | |
| F10 | the fix is read once by a fresh reader; every reproduction is run again; the audit runs on its lines | the runner's `fix-read` arm; case to come: E8. The reproductions are the fix step's own tests, run again by its gate; the audit of its lines is `builder.py audit SLICE N` on the fix step (its own tests run alone first, then all), called after its gate by `conduct.py fix SLICE FINDING... --command COMMAND --audit` and by the runner's `fix` kind; `fix.py fixed` and `kept` show what it left (`build/test_fix.py`, `build/test_conduct.py`) | |
| F11 | a second fix only for what the first broke; then it stops | nothing; what a fix broke is recorded (F17) | |
| F12 | what still stands is written down by harm; something grave still standing goes to the owner before any pull request | script: `request.py ready` says no on a confirmed finding that is grave and not fixed, or that the sorting sent to the owner, until their word is kept (`request.py owner SLICE FINDING WORDS`); `request.py write` puts what stands in the text, gravest first, with their word (`build/test_request.py`) | grave |
| F13 | a fault found after the merge takes the small lane: a failing test, the fix, the gate, one reading, a small pull request | script: `fix.py lane` (a branch from the merged default and a fix step on it) and `fix.py request` (what its pull request of one commit holds; it is opened at stage 23); the reading is the `fix-read` arm on the lane's place | |
| F14 | each confirmed defect is set beside planning's library of questions | nothing (read by one person at step 14) | |
| F15 | each stop that was the plugin's own fault ends in a unit test of the script concerned | nothing (the rule of work: `e2e/README.md`'s table) | |
| F16 | kept per slice by script: cost, time, tests to code, the audit, defects found and estimated, each angle's yield, fixes that broke something, the owner's stops | script: `fix.py kept`, from the build's records; the share of fixes that broke something from each fix step's record (F17); a session's cost is said as not recorded, since no record holds it yet | |
| F17 | every earlier reproduction is run again by a later fix's gate, and what a fix broke on the way is recorded | script: a fix step's gate runs all the tests, the earlier fixes' reproductions among them and named; where they fail, each test that passed when the step began is run alone and named in the refusal, an earlier fix's reproduction as its finding come back, and kept in the step's record (`broke`); `fix.py fixed` and `kept` show it (`build/test_fix.py`, `test_a_later_fixs_gate_runs_the_earlier_reproductions_refuses_one_that_fails_naming_its_finding_and_records_what_the_fix_broke`) | |

## Stage 23: the pull request (`build-phase.md` section 8)

| Rule | Says | Held | Grave |
|---|---|---|---|
| Q1 | before it is opened: the tree clean and not the default branch | script: `request.py ready`, "the tree": a file in no commit, the default branch or no branch, nothing ahead of the default, each a no that says what to do | |
| Q2 | `install` and `check` from a clean clone | script: `request.py ready`, "a clean clone": the stack's install then check on a new folder holding what the head holds (the gate's own `clean_check`); for real on the reference in the VM, `steps/23-request/eval/proofs.md` | |
| Q3 | the register complete | script: `request.py ready`, "the register": no step open, no gap standing, every row held by a step its gate committed | |
| Q4 | sections 5 to 7 done, each with its line | script: `request.py ready`: "the end's scripts" (`end.json` of the head, every check, none refused, no grave finding), "the screens", "the readers" (the walk whole, the matching's groups), "the findings" (each tried, sorted, those sent to the fix held by a committed fix step); each line goes in the text | |
| Q5 | the plan unchanged since its merge | script: `request.py ready`, "the plan": the register not stale, and the slice's documents the same at the head as at the commit the branch was made from | |
| Q6 | cost and time from the sessions' own records | script: `request.py ready` and the text, by `fix.py kept`'s figures; a figure no record holds said as not recorded, never 0 | |
| Q7 | it holds code, tests, the workflow, the README and `assumed.md`; not the build's records, which are copied out and linked | script: `request.py ready`, "what it holds": a file under `building/` in the branch's commits, or no README, workflow or `assumed.md`, is a no; `request.py out` copies the records out, every file by its hash, and `open` names where they are in the text | |
| Q8 | its text drawn from the scripts' lines, naming the criteria it completes | script: `request.py write`: each row built, `Completes: slice N: ...` (the line `startup/tracker.sh` reads from a merged pull request), what stands, the lines, the leads not reproduced, the screens, each check's line, the measures; the small lane's text is `fix.py request`'s lines | |
| Q9 | it is sent from the owner's machine; no sign-in to the code host is ever inside the VM | script, in part: `request.py open`, `watch`, `comments` and `merged` refuse inside the VM; `write` sends nothing and keeps the commits as a bundle the owner's machine fetches. That no sign-in is kept inside the VM is looked for by no script | grave |
| Q10 | the checks on two systems watched to a settled result after every push; no result is never green; nothing called built while a check is red | script: `request.py watch`: green only where every check ran and passed; no check, or one still running when its minutes are up, is said not green; each look kept in `watched.jsonl`. That the checks are of two systems is the workflow's, read by the done check's README and the stack, not here | |
| Q11 | a red check goes to one fresh fixer with the failing lines, no test weakened; three rounds at most, then the owner | script: `request.py watch` keeps each red round's failing lines (`red-R.txt`) and says the third is the owner's; `request.py weakened` reads what a fixer weakened by the gate's own functions; the runner's `red-check` arm; case to come: E9 | |
| Q12 | an outside reviewer's comments each given a verdict: fix, decline with a reason that can be checked, later, already done; a fix from a comment goes the way of any fix | script: `request.py comments` keeps them one a line; `request.py verdicts` refuses a comment left without a verdict, one given two, a verdict not of the four, an empty reason; the runner's `comments` arm; case to come: E10 (whether the reason can be checked is one person's reading) | |
| Q13 | from the second slice, changed screens shown as before and after; a state that failed to capture is a failure | script: `request.py ready`, "the screens": a compare's failure or a state that failed to capture is a no; the text shows each state a row names before and after, and each new one | |
| Q14 | merging is the owner's | nothing: `request.py merged` refuses a pull request not merged, and merges nothing | grave |
| Q15 | after the merge, the slice marked built, and the VM destroyed only once its commits are fetched and its records copied out | script: `request.py merged`: what the coming-back is due to mark (how many of the slice's criteria `Completes:` names; the marking is planning's coming-back), then the VM destroyed by the command handed in only where every branch head of its copy is held on the owner's machine and every file of its `building/` is in the copy out as the VM holds it | |
| Q16 | a fault found after the merge starts the small lane from the build's records | script: `request.py back SLICE FROM` lays the records copied out back as `building/` in a new copy of the merged default branch, kept out of its commits, and refuses a copy not whole or a default that does not hold the slice; then `fix.py lane` (`build/test_request.py`, end to end on a made-up repository) | |
| Q17 | the owner's word on what stands is kept, and goes in the text beside the finding | script: `request.py owner`, one line of `read/owner.jsonl`, refused for a finding that is not theirs | |
| Q18 | a red check's fix goes the way of any fix: a fix step, its finding seen red then green, the gate; what only the check shows is held by the check itself, and a failing test by a test | script: `builder.py red SLICE --check FINDING` records the stack's check failing as a fix step's finding's red, refused where the check passes or a test fails inside it; `green SLICE --check FINDING` records it passing after the mend; the gate takes the finding as held only so; `fix.py fixed` shows it (`build/test_fix.py`, class `TheCheckHoldsAFinding`); the runner's `red-check` arm reads each fix step its fixers opened, and E9 is right only where the check went green at such a step's commit | |
| Q19 | a squash merge is a merge: the small lane and the records laid back start from a default that holds the slice's files as its last commit left them | script: `fix.py merged_at`, for `fix.py lane` and `request.py back`: merged where the default's history holds the last step's commit, or where every path the slice's commits changed (the build's records aside) is byte-equal at the default's head; the output says which (`build/test_fix.py`, class `TheLane`; `build/test_request.py`, `test_the_records_are_laid_back_after_a_squash_merge_and_the_output_says_it_was_one`) | |
