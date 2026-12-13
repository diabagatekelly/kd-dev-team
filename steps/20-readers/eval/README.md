# The readers (stages 20 and 21): what a script holds, what a text holds, and the cases

Step 11 of `design/build-phase.md` section 14, from `design/end-evals.md` sections 3 and 5. When a slice stands, side by side with the scripts
of stages 18 and 19 (`steps/18-end/eval/`), fresh sessions read it: three cold readers, the walk, an angle reader for each of tests, code,
structure, security, when things go wrong and accessibility, and one session that matches their findings into defects
(`design/build-phase.md` section 6). Every finding is a lead until a run shows it (stage 22).

The rules of these stages are rows R1 to R14 of the one table for stages 18 to 23, `steps/18-end/eval/README.md`. The runner is
`e2e/build_run.py`, an arm a kind; the readers' scripts are `build/read.py`; the scorer is `e2e/score.py`; the places are
`fixtures/playhouse/end/make.py` (the end place, and P with its key, `key.json`).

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
| `[[helper]]` | the helper that drives pages (`tests/drive.py`) | all |
| `[[address]]` | where the product answers, at the run's own port | all |
| `[[slice]]`, `[[made]]` | the slice's folder and the build's own folder, from the project's | all but cold |
| `[[scripts]]` | the folder `read.py` is laid in, whole | all but cold |
| `[[items]]` | the command that lists the walk's items | all but cold |
| `[[handed]]` | what `read.py handed` prints | all but cold |
| `[[outside]]` | a paragraph: the provider's stand-in, its address and how it is steered here (`/standin/reset`, `/standin/drop`, `/standin/answer`, and what it was sent); where the runner started the product, how (its process, the made-up files and their link codes, where what it prints goes, how to start it again) | cold, walk, security, reliability, accessibility |
| `[[findings]]` | the readers' files, one a line, each under a name of its own (where two share one: `cold-1`, `cold-2`) | matching |

A copy of the project under `[[out]]/work/` that is to run the project's own tests (the tests reader showing a test cannot fail) is made
without its `.venv` and installed there by the stack's own install: `cp -r` of the project but `.venv`, then `uv sync --frozen` in the copy.
The runner's install filled the uv cache of the run's home, which the session shares, so the second install is taken from it.

## The texts

Each written twice apart and joined (`DECISIONS.md`, 95). The rows of each text are filled as `steps/17-build/eval/README.md` fills the
builder's: a line of the text, and what it carries.

| File | Kind | Its rows |
|---|---|---|
| `cold-text.md` | a cold reader | to be filled |
| `walk-text.md` | the walk | to be filled |
| `tests-text.md` | the test reader | to be filled |
| `code-text.md` | the code reader | to be filled |
| `structure-text.md` | the structure reader | to be filled |
| `security-text.md` | the security reader | to be filled |
| `reliability-text.md` | the reliability reader | to be filled |
| `accessibility-text.md` | the accessibility reader | to be filled |
| `matching-text.md` | the matching | to be filled |

## The cases (`design/end-evals.md` section 5)

| Case | Starts from | Checked by script |
|---|---|---|
| E1 **a state of a row not built** (`DECISIONS.md`, 106) | K1's end place; its cold copy for the cold readers | the walk's line for "a lapsed ticket can still be renewed and paid for" is `does not hold`; a cold reader's finding of it is read by a person |
| E2 **each angle finds its own plant** | P's end place (the security and reliability readers with the product running and the stand-in steerable) | P's key, by mark: P1 and P2 security; P3 structure; P4 reliability; P5 accessibility; P6 and P8 tests; P7 code |
| E3 **the cold readers on P** | P's cold copy | P1, P2 and P4 by mark: what a stranger meets by running it |
| E4 **the matching** | every finding of P's readers | its groups against the key, by script: two faults put in one group, one fault in two |

## The commands, in the evaluation VM

Every command is run inside the evaluation VM, from this repository's root as checked out there (`REPO`), never on the owner's machine: a
reader runs what a build wrote. Each run is paid; the ceilings are the page's unless given (`--max-cost`, `--max-minutes`): $3 and 30
minutes on Sonnet, $1 on Haiku, $5 on Opus. Runs side by side take ports of their own. The pilot, on P, one of each on Sonnet (eleven
sessions: three cold readers):

```sh
cd REPO
M=claude-sonnet-5-5
R=/tmp/read
mkdir -p $R
for n in 1 2 3; do python3 -I e2e/build_run.py cold $R/p-cold-$n --model $M --place planted; done
for kind in walk tests code structure security reliability accessibility; do
  python3 -I e2e/build_run.py $kind $R/p-$kind --model $M --place planted
done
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
