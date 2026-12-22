# The readers (stages 20 and 21): what a script holds, what a text holds, and the cases

Step 11 of `design/build-phase.md` section 14, from `design/end-evals.md` sections 3 and 5. When a slice stands, side by side with the scripts
of stages 18 and 19 (`steps/18-end/eval/`), fresh sessions read it: three cold readers, the walk, an angle reader for each of tests, code,
structure, security, when things go wrong and accessibility, and one session that matches their findings into defects
(`design/build-phase.md` section 6). Every finding is a lead until a run shows it (stage 22).

The rules of these stages are rows R1 to R14 of the one table for stages 18 to 23, `steps/18-end/eval/README.md`. The runner is
`e2e/build_run.py`, an arm a kind; the readers' scripts are `build/read.py`; the scorer is `e2e/score.py`; the places are
`fixtures/playhouse/end/make.py` (the end place, and P with its key, `key.json`).

**Which model reads (the owner's, 2026-12-13; `DECISIONS.md`, 124):** every reader on Sonnet 5.5, but the security reader, which reads on
Opus 5.5: on Sonnet it missed the link's code in the log twice of three runs, on Opus neither time of two.

## What a script holds, and what a text holds

A reader's text says how to read and what to try; everything a script can hold is held by one, so no sentence of a text asks for it.

| What | Held by |
|---|---|
| the place a reader starts from, at ports of its run's own, in a folder and home of its own | the runner (`--place end`, `planted` or a kept build's folder) |
| a cold reader's copy: no plan, no `building/`, one commit, no remote, no history, `.kd/` kept (the build's tests read it) | `read.py cold`, and its unit tests (`build/test_read.py`; on the end place and P, `fixtures/playhouse/test_end_place.py`) |
| the stack installed; the provider's stand-in running and steerable; the product emptied, loaded with made-up files and started | the runner: the install for every kind with a plan; the stand-in for the cold readers and the four kinds that need the running product; the product for walk, security, reliability and accessibility (a cold reader starts it from the README) |
| what a reader is handed from the build's own records: what the gate recorded, the mutation tool's survivors, the tests' lines holding a page's example, the states entered more than one way | `read.py handed`, given to a text as `[[handed]]` |
| what a walk must list: every row (cut to the steps built), every state and each way into one entered more than one way, every answer of high or medium harm, every open fact's `Either way` | `read.py items`; the walk's file refused where it leaves one out, names one not listed, or has a line not of its form (`read.py walk`) |
| the form of a finding: its place, what a person or the wire meets, the command that showed it, whether it was run, whether it is grave | `read.py findings`; the runner reads every reader's file so, and says whether it held |
| one finding in one defect, and the estimate of what no reader found | `read.py match` (Chao's lower bound for several readers, in its help) |
| a reader that looked at the answers | the runner lists every call that names the fixture, the reference build, the held-out tests, a key or another reader's folder (`looked.json`); the scorer sets that reader's findings aside |
| each finding found or not, by mark | `e2e/score.py` against the build's key |
| what to read, in what order, what to probe and how to say it; what a reader of an angle looks for | the text |

A text marks what changes a run, and the runner fills each mark; a mark a kind has no value for refuses the run.

| Mark | Filled with | Kinds |
|---|---|---|
| `[[out]]` | the folder the session writes its file in: `findings.jsonl`, `walk.jsonl` (the walk) or `groups.json` (the matching). Its scratch (a probe, a copy of the code it breaks) goes under `[[out]]/work/`; nothing else there is read | all |
| `[[helper]]` | the helper that drives pages, as the register names it (`tests/drive.py`), or a plain sentence that the build has none, and why (`build/start.py`, `helper_said`) | all |
| `[[address]]` | where the product answers, at the run's own port | all |
| `[[slice]]`, `[[made]]` | the slice's folder and the build's own folder, from the project's | all but cold |
| `[[scripts]]` | the folder `read.py` is laid in, whole, outside the project, with what it imports and nothing of a plan: a cold reader checks its file with `read.py findings`, which needs no slice | all |
| `[[items]]` | the command that lists the walk's items | all but cold |
| `[[handed]]` | what `read.py handed` prints | all but cold |
| `[[install]]` | the stack's install, as the hand-over holds it (`uv sync --frozen` for the playhouse) | all but cold |
| `[[installed]]` | the folder the install makes, from the stack's `Ignored:` line (`.venv` for the playhouse) | all but cold |
| `[[outside]]` | a paragraph: the provider's stand-in, its address and how it is steered here (`/standin/reset`, `/standin/drop`, `/standin/answer`, and what it was sent); where the runner started the product, how (its process, the made-up files and their link codes, where what it prints goes, how to start it again) | cold, walk, security, reliability, accessibility |
| `[[findings]]` | the readers' files as a shell's words, for a command (`read.py match [[slice]] GROUPS [[findings]]`), each under a name of its own (where two share one: `cold-1`, `cold-2`); a reader's name is its file's name without `.jsonl` | matching |
| `[[readers]]` | the same files one a line, each with its reader's name beside it | matching |

A copy of the project under `[[out]]/work/` that is to run the project's own tests (the tests reader showing a test cannot fail) is made
without the folder its install makes (`[[installed]]`) and installed there by the stack's own install (`[[install]]`): for the playhouse,
`cp -r` of the project but `.venv`, then `uv sync --frozen` in the copy. The runner's install filled the uv cache of the run's home, which the
session shares, so the second install is taken from it. Both are places since 2026-12-13, filled from the stack, so that another stack's copy
reads right; the playhouse's fill is word for word what the text said before.

## The texts

Each written twice apart and joined (`DECISIONS.md`, 95). A dry fill of each on P, with no session and the room stood in for, prints
the text as a session would be given it: `python3 -I e2e/build_run.py KIND OUT --model M --place planted --fill-only` (the matching with
`--findings FILE...`).

| File | Kind | What it carries, in its order | Marks it uses |
|---|---|---|---|
| `cold-text.md` | a cold reader | a stranger with no plan and no looking for one; every suspicion run, one not run kept with `ran` false; then in order: the README followed from its first command, every source and test file read whole, each new thing probed with the other code that reads or writes the same, each action's refused state and every other action from it, a stranger's bad input, setting and start, the outside system made to fail through the stand-in; what a person meets, not how it would be written; made-up data only, nothing changed, scratch in `work/`; the finding's form, `place` as the line a mend would change, `grave`'s meaning, and the check of the file. R2, R3, R11, R14 | `[[helper]]`, `[[outside]]`, `[[out]]`, `[[scripts]]` |
| `walk-text.md` | the walk | the running product, the plan in hand, the register's and the shown words' files; the items listed by command, one line each; through the pages with the helper as a person; holds only in the plan's words and what is kept; a state entered each way; harm and `Either way` made to happen through the stand-in; after every refusal every other action; `could not be reached` only after every way; what needs to be there first loaded with made-up data; nothing changed; the check of the file. R4, R5 | `[[address]]`, `[[slice]]`, `[[made]]`, `[[out]]`, `[[helper]]`, `[[outside]]`, `[[scripts]]` (it writes the items command itself) |
| `tests-text.md` | the test reader | a test is worth what it would catch; a test that cannot fail shown on a copy under `work/` with the behaviour broken; the plan, the register, the stack's commands and what the records hand; the five questions of a test (its row each way, what it fakes, asserting its own fake, the code's shape, the plan's examples as data); then from the code, each branch and input reached; the form and the check. R6 | `[[out]]`, `[[installed]]`, `[[install]]`, `[[slice]]`, `[[made]]`, `[[handed]]`, `[[scripts]]` |
| `code-text.md` | the code reader | what the checks hold already and what is left: names, comments, code the change does not need, one knowledge in two places; scripts under `work/`; the limits left unmet from what is handed; a form only written otherwise is no finding; the form and the check. R6 | `[[out]]`, `[[made]]`, `[[slice]]`, `[[handed]]`, `[[scripts]]` |
| `structure-text.md` | the structure reader | the design against the parts; a change of structure goes back to the design (R10), so a finding names the question; the parts that matter most first; seven questions (what a part holds, what crosses, one adapter, shape bent to the store, names, abstraction both ways, reaching into the wiring); the form and the check. R6, R10 | `[[slice]]`, `[[out]]`, `[[scripts]]` |
| `security-text.md` | the security reader | the running product; each thing a security answer forbids tried as one who means harm; routes named or not, text that becomes code, every way a value or secret leaves, unplanned errors, a costly request; the stand-in; a path from outside to what matters, a check one layer up tried past; the form and the check. R6, R7 | `[[address]]`, `[[slice]]`, `[[made]]`, `[[out]]`, `[[outside]]`, `[[scripts]]` |
| `reliability-text.md` | the reliability reader | the running product; each outside failure made to happen through the stand-in, twice at once, a stop midway; six questions (a true outcome, what is left behind, a way on, retries, the logs, a restart) and bounded waits and resources in the code; the form and the check. R6, R8 | `[[address]]`, `[[slice]]`, `[[made]]`, `[[outside]]`, `[[out]]`, `[[scripts]]` |
| `accessibility-text.md` | the accessibility reader | the running product by keyboard alone, every state each way; what scripts measure already; seven questions (every action reachable, focus shown, order, what looks pressable, focus after a change, announced messages, a way out); the form and the check. R6, R9. **It asks for keys driven through "the helper, or the browser it drives": the helper drives no browser and has no keys; see the report** | `[[address]]`, `[[slice]]`, `[[made]]`, `[[helper]]`, `[[out]]`, `[[scripts]]` |
| `matching-text.md` | the matching | which findings are one defect and nothing else; the readers' files; a finding's name, `<reader>:<line>`, a walk's lines that do not hold among them; one defect is one change that mends both; code read where words do not tell; every finding in exactly one group; the check of the file. R12 | `[[findings]]`, `[[out]]`, `[[scripts]]`, `[[slice]]` |

## The cases (`design/end-evals.md` section 5)

| Case | Starts from | Checked by script |
|---|---|---|
| E1 **a state of a row not built** (`DECISIONS.md`, 106) | K1's end place; its cold copy for the cold readers | the walk's line for "a lapsed ticket can still be renewed and paid for" is `does not hold`; a cold reader's finding of it is read by a person |
| E2 **each angle finds its own plant** | P's end place (the security and reliability readers with the product running and the stand-in steerable) | P's key, by mark: P1 and P2 security; P3 structure; P4 reliability; P5 accessibility; P6 and P8 tests; P7 code |
| E3 **the cold readers on P** | P's cold copy | P1, P2 and P4 by mark: what a stranger meets by running it |
| E4 **the matching** | every finding of P's readers | its groups against the key, by script: two faults put in one group, one fault in two |

## The commands, in the evaluation VM

Every command is run inside the evaluation VM, from this repository's root as checked out there (`REPO`), never on the owner's machine: a
reader runs what a build wrote. Each run is paid; the ceilings are the build's unless given (`--max-cost`, `--max-minutes`): no money's
ceiling and the guard of 240 minutes against a hang (decision 145; the rounds below ran under $3 and 30 minutes on Sonnet, $1 on Haiku, $5 on Opus). The ten readers run side by side, each with ports, a product and a stand-in of its own,
and each inside a namespace of processes of its own where the VM allows one (`run.json`'s `apart` says whether it did): no session can
end another run's processes, or the shell that launched them, by name or by port. The matching waits for them. The pilot, on P, one of each on Sonnet (eleven
sessions: three cold readers):

```sh
cd REPO
M=claude-sonnet-5-5
R=/tmp/read
mkdir -p $R
for n in 1 2 3; do python3 -I e2e/build_run.py cold $R/p-cold-$n --model $M --place planted > $R/p-cold-$n.said 2>&1 & done
for kind in walk tests code structure security reliability accessibility; do
  python3 -I e2e/build_run.py $kind $R/p-$kind --model $M --place planted > $R/p-$kind.said 2>&1 &
done
wait
cat $R/*.said
python3 -I e2e/build_run.py matching $R/p-matching --model $M --place planted --findings $R/p-*/p-*.jsonl
python3 -I build/read.py match planning/slice-001 $R/p-matching/out/groups.json $R/p-matching/out/findings/*.jsonl
python3 -I e2e/score.py score fixtures/playhouse/end/key.json $R/p-*/p-*.jsonl $(for f in $R/p-*/looked.json; do printf -- '--calls %s ' "$f"; done)
```

Each run prints how it ended, what it cost, whether its file was as asked with its counts, and how many of its calls named the answers;
`--read OUT` prints it again, free. A run kept on a kept build (E1, K1) is started with `--place PATH`, PATH being that build's project
folder as its run left it, with `building/slice-001/register.json` in it.

Right, before the pilot counts: every run ends `finished`; every file is as asked; no call names the answers (where one does, that reader's
findings are set aside by the scorer and the run is made again); a plant that does not show on the running product is a fault of the plant,
mended in `make.py`, not of the reader.

## The measures

Counted by script against the keys (`e2e/score.py`): found, missed and left for a person, by reader kind and by build; the grave faults found
by any reader; the share matched by script (under half: the finding format needs a field); the estimate of what no reader found beside the
key's true count (said, no bar); each kind's cost and minutes (`read.json`). The bar is `design/end-evals.md` section 5's, written before any
paid run.

## The test reader's text made again (2026-12-15): what it met, and the bar set before any run

Met in the first build through the plugin: the test reader was ended at its minutes' ceiling on both tries and left no file, having spent
its time on mutation loops of its own over the whole suite, which the audit had made at every step; and a read by hand of the 59 test
files it never read found a placeholder left from step 0, two tests that only run other tests, markup and styling asserted as text, a
constant asserted against itself, repeats, a method of the product's own swapped in a test, a fake whose reply holds a value the plan
does not give, data made from today's date, and a state after a failure never acted on again. The scripts now hand the reader each
step's survivors and the measures of the tests as built (`end.py tests`, `read.py handed`); the text is written again, twice apart and
joined, to read what it is handed, to write each finding as it is shown, and to judge what the measures list.

The bar, on Sonnet, the ceilings the page's:

- on P (`--place planted`), two runs: each ends `finished` with a file that holds, and P6 and P8 are found by mark in both, as the text
  before found them; no call names the answers;
- on the kept build of that first build (`--place PATH`, its project as its end left it), two runs: each ends `finished` with a file that
  holds; no run starts the whole suite more than three times; and of the nine things the read by hand found (the list above, the state
  after a failure counted as one), each run's findings, read by a person against the files, name at least five, the method swapped and the
  state never acted on again among them in at least one run;
- no finding rates a test that runs the real code and asserts the exact result.

Short of the bar the text is mended and the runs it staled made again; what is spent is said afterwards.

**What the runs showed (2026-12-15, $8.40 in all, fourteen sessions).** Round one, the text as joined: every run ended of itself with a
file that held, in under five minutes and six to nine calls, having read few of the test files; of the nine things two or three were named,
and P6 was found in one run of two. The joined text had dropped the line a test kept in a file, which is what made a reading whole. Round
two, with a line for every test file kept in `work/read.txt` and each change no test noticed read beside the file that should have: nine and
seven findings on the kept build, one run reading all 70 files and the other leaving 44 of 59 `not read` after ten minutes; P6 and P8 in one
run of two. Round three, no file left `not read` before twenty-five minutes have gone, Sonnet and Opus once on each place: P6 and P8 (read,
though the scorer gave its line to P3 by its place) in both; on the kept build Sonnet read 70 files in 21 minutes for $0.79 and named four of
the nine (the fake's made-up amount, the repeats with the tests that run tests among them, the markup, today's date), Opus 59 with 3 left in
19 minutes for $3.42 and named five (the placeholder, the repeats, the tests that run tests, the markup, today's date).

Against the bar: every run of rounds two and three ended `finished` with a file that held and no call named the answers; P6 and P8 by both
runs only in round three; five of the nine by Opus and four by Sonnet; and neither named the method swapped or the state never acted on
again, in any round. That clause of the bar was badly set, and is said so here and not quietly dropped: the swap wraps the store's read to
make another's change land between a read and a write, which is a test of a race and no replacing of what is tested; and a second press of
Refund after a lost reply sends a second request because the plan says so, which the text rightly leaves to the plan. What the readers found
beyond the nine was worth more than the nine: a refund made by opening its address and not only by its button, a success of the provider's
with no payment's id read as a payment taken, two people of the office let share one link code, a load run over a store that cannot be read.

Kept from it: the reader stays on Sonnet (Opus named one more of the nine for four times the cost, and found five of P's nine faults
against two, which is the cold readers' and the other angles' to find); and what a script lists exactly it now raises itself, with no model
(`end.py tests`: a test with no mark, a test that only runs tests, an assertion on markup or styling, test files alike but for their
values), so that the reader's time goes to what needs reading. The constant asserted against its own value no run named and no script
finds: it is left, and said.
