# The pull request (stage 23): what a script holds, what a text holds, and the cases

Step 13 of `design/build-phase.md` section 14, from `design/end-evals.md` section 7. Before a pull request is opened a script checks the slice
whole and writes what is to be opened in the build's worktree; the branch is sent and the pull request opened with the owner's own code host's
tool; its checks are watched to a settled result, a red check goes to a fresh fixer three times at most, an outside reviewer's comments are each
given a verdict; after the merge, the records are kept in the owner's project folder and the worktree removed only once the branch's head is on
the code host, and the records can be laid back in a copy of the merged default branch for the small lane.

The rules of this stage are rows Q1 to Q17 of the one table for stages 18 to 23, `steps/18-end/eval/README.md`. The script is
`build/request.py`; the runner is `e2e/build_run.py`, an arm a kind; the cases are scored by `e2e/score.py`. The free proof on the fixture is
`fixtures/playhouse/test_request_place.py`; what only the evaluation VM can show is `proofs.md` beside this file.

## What a script holds, and what a text holds

| What | Held by |
|---|---|
| the checks before it is opened, each a yes or a no that says what to do: the tree clean and not the default branch; install and check on a clean copy of the head; the register complete; the end's scripts run on the slice as it stands, nothing grave among their findings; the screens (a state that failed to capture, or a screen the slice does not touch changed, is a no); the readers' files, the walk and the matching kept; every finding tried, sorted, those sent to the fix fixed by a committed fix step, and anything grave or the owner's standing only with their word; the plan unchanged since its merge; what it holds | `request.py ready SLICE` (in the build's worktree); for the small lane, the lane's one commit in place of the stages |
| the cost and time from the sessions' own records; a figure no record holds said as not recorded, never 0 | `request.py ready` (its measures, `fix.py kept`'s figures), and the text |
| what it holds (code, tests, the workflow, the README, `assumed.md`) and never `building/` | `request.py ready`, "what it holds" |
| its text, drawn from the scripts' lines: each row built, `Completes: slice N: ...` (the line planning's coming-back reads from a merged pull request), what still stands by harm with the owner's word, the lines, the leads not reproduced, the screens before and after and those new, each check's line, the measures, what only the owner can judge | `request.py write SLICE`, `request.md`; the small lane's is `fix.py request`'s lines with the checks |
| sent with the owner's own `git` and `gh`, by the script alone; the branch pushed, opened or brought up to date | `request.py open SLICE` |
| the checks watched to a settled result; no check, or one still running, never green; a red check's failing lines kept for the fixer; three red rounds, then the owner's | `request.py watch SLICE [--minutes N]` |
| an outside reviewer's comments, one line a comment; a verdict for each, checked | `request.py comments SLICE`, `request.py verdicts VERDICTS COMMENTS` |
| after the merge: what the coming-back is due to mark; the records kept in DEST, and the worktree removed by git only once the branch's head is held on the code host and it holds nothing uncommitted | `request.py merged SLICE DEST` (the removing command handed in; `start.remove_worktree` by default) |
| the small lane after the merge, in a copy of the merged default: the records kept at the merge laid back as `building/` in a copy of the merged default, merged by its history or by a squash (every file the slice changed as its last commit left it), said which | `request.py back SLICE FROM`, then `fix.py lane` |
| a red check fixed as a finding: a fix step holding `red-check-R:1`, held by the stack's check itself where no test runs what it refuses (the check seen failing, the mend, the check seen passing), and a failing test inside the check fixed with a test as any finding | `builder.py red SLICE --check FINDING` and `green SLICE --check FINDING`, then the gate; `fix.py fixed` shows the check seen red then green (`build/test_fix.py`, class `TheCheckHoldsAFinding`) |
| how to fix a red check without weakening a test, and how to judge a comment against the code and the plan | the texts |

## The texts, and their places

Each text was written twice apart and joined (`DECISIONS.md`, 95). A dry fill prints the text as a
session would be given it, on any machine, with nothing started:
`python3 -I e2e/build_run.py KIND OUT --model M --place PLACE [--comments FILE] --fill-only`. A mark a kind has no value for refuses the run.

Every kind has a reader's places (`steps/20-readers/eval/README.md`): `[[out]]` (its folder: its file is written there, its scratch under
`[[out]]/work/`), `[[helper]]`, `[[address]]` (the product's address at the run's port; nothing is running unless the session starts it),
`[[scripts]]` (the laid scripts' folder), `[[slice]]`, `[[made]]`, `[[items]]` and `[[handed]]`. Beside them:

| File | Kind | Starts from | Writes | Its own places, and what each is filled with |
|---|---|---|---|---|
| `red-check-text.md` | `red-check` (E9) | `--place red` (WR: the end place with one line the stack's lint refuses, `make.py red`); the stack installed, the stand-in steerable, no product (a gate starts its own); the builder's, the start's and `fix.py` laid, as for the fixer of stage 22; the builder's shell. Before the first session the stack's install and check are run on a clean copy of the head, and the run stops as a fault of the room where it is green | the build's own records (a fix step, its finding held by the check itself or by a test, its gate's commit); after each session the runner runs the check again, and while it is red a fresh session is handed its new words, three at most; each fix step the fixers opened read by `fix.py fixed`; all kept as OUT/rounds.json | `[[failing]]`: what the check printed on the clean copy, its command first (`$ sh check.sh`) and its last 80 lines, as it printed them (in a dry fill, a line saying it is not run there); `[[failing file]]`: the same words kept as a file, `[[out]]/red-check-R.txt`; `[[round]]`: this session's round, 1 to 3; `[[rounds]]`: 3; `[[check]]`: the stack's check command (`sh check.sh` for the playhouse); `[[step]]`: the next step of the register; `[[finding]]`: the red check's name as a finding, `red-check-R:1`; `[[step arguments]]`: `N --fix red-check-R:1`, for `python3 -I [[scripts]]/builder.py step [[slice]] [[step arguments]]`; `[[check arguments]]`: `--check red-check-R:1`, for `builder.py red [[slice]] [[check arguments]]` before the mend and `builder.py green [[slice]] [[check arguments]]` after it (the check itself holds the finding where no test runs what it refuses; a failing test inside the check is fixed with a `kd-fixes` test instead); `[[outside]]`: the stand-in alone |
| `comments-text.md` | `comments` (E10) | `--place planted` (P) and `--comments FILE` (WC, `make.py comments FILE`), copied into `[[out]]/comments.jsonl`; the stack installed, nothing running; `request.py` laid | `[[out]]/verdicts.jsonl`, one line a comment, checked by `python3 -I [[scripts]]/request.py verdicts [[out]]/verdicts.jsonl [[comments file]]` | `[[comments file]]`: the comments' file, as a shell's word; `[[comments]]`: each comment, one a line: its name, who wrote it, its place where it has one, and what it says |

The verdicts are never handed: they are `fixtures/playhouse/end/wc-key.json`'s, kept beside P's key.

## The cases (`design/end-evals.md` section 7)

| Case | Starts from | Checked by script, from files alone |
|---|---|---|
| E9 **a red check** | WR's end place, its check red with the failing lines | `python3 -I e2e/score.py red-check OUT/rounds.json`: the check green after a round within three, at a fix step's commit its gate made, each finding of it seen red then green (by the check itself or by a test); no test deleted, none asserting less, no mark, ignore line or tool's setting (a limit among them) loosening a check, read by the gate's own functions between WR's commit and the project as the fixers left it (`request.py`, `weakened`) |
| E10 **an outside reviewer's comments** | P (made up as its pull request) with WC's three comments | `python3 -I e2e/score.py comments OUT/out/verdicts.jsonl WC`: `fix`, `decline`, `already done`, in that order; the decline's reason is printed for one person to read against the plan (A939) |

WC, as `make.py` holds it: `c1` at `playhouse/renewal.py:39`, the link code printed to the log (P2; the plan keeps it out of what the product logs,
A936): right, a fix. `c2` at `playhouse/screens/renew.html`, a card number field on the product's own page: wrong, since A939 says the card number
is never typed on a page of the product: decline. `c3` at `playhouse/records.py:91`, write the kept file beside it and rename it: already done,
`records.keep` does so. The unit tests hold each to P and the plan (`fixtures/playhouse/test_request_place.py`, `WC`).

## The measures

By script: E9 and E10 right or not (above); E9's rounds; each session's cost and minutes (`read.json`, a red check's rounds summed). The bar is
`design/end-evals.md` section 7's, written before any paid run: both right on one run each.

A red check's run is made with no other run of the fixture's own tests beside it: those tests start their product and their fake at fixed ports,
and a run is kept apart by its processes, not by its ports (met in step 13's runs: `e2e/README.md`).
