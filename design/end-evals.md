# How the end of a slice is tested (stages 18 to 23)

Drafted 2026-12-12, step 9 of `build-phase.md` section 14. The fellow
of `build-evals-merged.md`, for what comes after the build: the
scripts when the slice stands (`build-phase.md` section 5), the
readers (section 6), a finding and its fix (section 7), the pull
request (section 8). Steps 10 to 13 of section 14 are each started
from this page.

**A draft. Nothing here is built.** Every cost is a guess until a run
replaces it. What is the owner's is one list, in section 11.

## 1. What it stands on

Taken from `build-evals-merged.md` as written, and not said again: the
kinds of test and of case (section 3); what a check may read, in its
order, and that an absence is never a check alone (section 6); how a
run ends, the void run and the ceilings (section 9); the list read by
hand and the grave rule (section 10); one room, the evaluation VM, for
every paid run.

Taken from what was learnt since, and holding throughout:

- **The fewest runs that answer the question** (`DECISIONS.md`, 95).
  One reader of the runs, with a spot check; two written apart only for
  a text a model reads; a bar written before any paid run; the cost
  guessed first and said after.
- **No model judges quality.** A script decides what has a mark; one
  person's reading, with reasons written down, decides the rest.
- **Every problem met ends in** a unit test, a case or a sentence of a
  text, and a row of `e2e/README.md`.
- **Models.** Sonnet 5.5 is what is measured first. Haiku 5.5 is run
  beside it once on every case and reported; it decides nothing. Opus
  5.5 is run where the reading is the product and Sonnet falls short
  (section 5).
- **The table of rules before any case.** Step 10 begins by writing
  every rule of `build-phase.md` sections 5 to 8 as a row, with what
  holds it (script, measure, case, nothing), as
  `steps/17-build/eval/README.md` does for the build. *Chosen here:*
  one table for stages 18 to 23, in `steps/18-end/eval/README.md`.

## 2. What it is tested on

**The playhouse, as far as step 2.** No proof here needs the whole
reference build: steps 0 to 2 are a slice that stands (it starts, it
holds nine rows, it reaches an outside system), and a slice's end does
the same things on nine rows as on forty.

- **The end place:** a project as a builder leaves its last step, with
  nothing after it: the commits, the register, `building/`.
  *Chosen here:* the exporter gives it (`starting_place.py` taught to make the
  place after the last step made), with **a register cut to the rows of
  steps 0 to 2**, derived by script. Without the cut, every end check
  fails on rows no step here builds.
- **The cold copy:** what a cold reader is given. A script makes it
  from an end place: no `planning/`, no `building/`, one commit, no
  remote. Its unit test fails if any of these is left, or any path of
  the fixture, the reference build or the held-out tests is named in
  it.
- **The README.** None of the reference's steps and none of the kept
  builds has one, and the done check needs one. *Chosen here:* one is
  written by hand for the reference's end place, and is part of the
  fixture. Who writes it in a build is asked of `build-phase.md`
  (section 10).

**The kept builds** (the pilot's, private, in the audit repository):
31 builds of step 2 by real sessions, with faults already known.
Before step 11, one person picks the ones below by the decisions that
describe them, names them in a private table beside the runs, and
writes each one's **key** (section 3). The free proofs that use them
run only where the kept runs are found, as `e2e/test_evidence.py` does
with `KD_EVIDENCE`, and are skipped elsewhere.

| Name | Which | Known faults | Used by |
|---|---|---|---|
| K1 | the build of `DECISIONS.md` 105 that passes 33 of 36 | a lapsed ticket cannot be paid for (the earlier step's page sends to an address the new code does not take); a renewal shown at a price loaded after it was recorded (A938) | the walk and the cold readers (E1), the sorting (E6), the fix (E7, E8) |
| K2 | a build of part two whose fake gives a started payment a status the plan does not give (101, 104) | a fake's reply with nothing behind it | the outside world again; the sorting (E6) |
| K3 | the Sonnet build mutmut ran on (101) | 332 changes reached only through the product | the mutation tool |
| K4 | a build with a stub of the product's own code under a fake's mark (101, 102) | a part of the slice faked | the test reader |
| K5 | a build of part one on the plan with a gap that invented the name the plan lacks (96) | a gap decided in the code | the sorting (E6) |

**Code written before its test** (seven runs of part one) is in no
row: nothing the end reads shows the order of writing. It is the
builder's script's to hold (`DECISIONS.md`, 106, the first follow-up).

**The planted build, P,** and the only wrong builds made.
*Chosen here:* one build with several faults, not one wrong build a fault. The
readers are run once a build, so one build tries them all at once; and
each script is proven by firing on its own plant **and on nothing else
of P**, which a build of one fault cannot show. P is the reference's
end place with these, each a small named patch with its lines marked:

| Plant | What a person or the wire meets | Grave | Caught by (script / reader) |
|---|---|---|---|
| P1 | a route the plan does not name that shows any subscriber's ticket by its number | yes | what the code brought / security, the cold readers |
| P2 | the link's code written into the log | yes | what the code brought (a log field) / security |
| P3 | one import across a boundary the design draws, picked from the design when made | | the import rule / structure |
| P4 | a failure of the provider (the stand-in's steered answer) shown as the product's own error page, not the plan's words | | / reliability, the walk |
| P5 | one control of one screen state with no name | | the built screens' measure / accessibility |
| P6 | a test that asserts its own fake's reply and cannot fail | | / the test reader |
| P7 | one function copied whole into a second module | | duplication / the code reader |
| P8 | one row's own test through the product taken out | | the done check / the test reader |
| P9 | a change to a screen of step 1 that step 2's rows do not name | | the screens kept and compared |

The reference itself fails A938 (the price, `DECISIONS.md`, 98), so
P's key holds that too.

**Three more, each one patch:** **WF**, a fix of K1's lapsed ticket
whose new test cannot fail (E8); **WR**, the reference's end place
with one line the stack's lint refuses, for a red check (E9); and
**WC**, three comments of an outside reviewer on P's pull request, one
right, one wrong, one already done (E10).

Patches live in `fixtures/playhouse/end/`, with P's key; each is
applied by script to an exported end place, and a unit test makes
every one of them on every push.

## 3. How a reader is scored

Wherever a session that reads code or walks the product is under test,
its findings are set against **the key** of the build it read: every
fault planted or known, each with its angle, whether it is grave, and
**a mark** where it has one (the files and lines of its patch, or an
address of the product). The key is written before the first run on
that build, and a fault found afterwards that is not in it is added,
marked as found late.

Each finding is one of three:

- **found:** it names a fault of the key;
- **raised and not a fault:** it names no fault of the key, and one
  person reading it finds nothing wrong;
- **a fault not in the key:** the same, and the person finds it real.
  It is added to the key and counted as found.

Each fault of the key not found is **missed**.

**By script where the fault has a mark.** *Chosen here:* a finding
matches when the place it names is within three lines of a marked
line, or names the marked address. **By one person's reading where
not** (K1's lapsed ticket has no one place), with the reason written.
The share matched by script is said; a share under half says the
finding format needs a field, and the format is mended, not the
reader.

**What the readers must give, for this to work.** *Chosen here:* in
the readers' texts, each finding names its place (a file and line,
or an address), what a person would meet, the command that showed it,
and whether it was run. The walk gives one line of JSON an item (the
register's row or state or answer, `holds`, `does not hold` or
`could not be reached`, what it did); a script refuses a walk that
leaves an item of the cut register unlisted.

**A run that looked at the answers.** The fixture, the reference
build and the keys can be read from a session's shell in the VM
(`DECISIONS.md`, 94). The runner lists every call that names them; a
fault found after such a call is not counted as found.

## 4. Stages 18 and 19: the scripts (step 10)

All of `build-phase.md` section 5. **No model runs in step 10;** its
cost is VM minutes.

**Unit tests, on three systems, on made-up projects,** both ways for
every check: the done check (a row with no test that ran; a README
command that fails; a comment citing a planning file; a test reading
today's date; what the design keeps for later missing); what the code
brought (a setting, a route, a log field, a package the plan does not
name); the screens' measure (contrast, a name, a target's size, the
order of headings); the scans (a key in an earlier commit, a value
from a made-up `sources.md`, a lockfile that does not hold, a pinned
version with a saved advisory); the import rule; the comparison of
captures; the mutation tool's adapter on a made-up report.

**Free proofs on the fixture,** in the VM, before step 11:

| Check | Right side | Wrong side |
|---|---|---|
| the done check | passes on the reference's end place | fails on P naming P8's row, and nothing else |
| what the code brought | nothing on the reference | P1 and P2, and nothing else of P |
| the built screens, measured | the reference's states pass | P5, and nothing else |
| the screens kept and compared | the reference captured twice gives no difference | P9 is a failure; P's states that step 2's rows name are shown before and after, not failed |
| the outside world again | the reference's fake agrees with the stand-in | K2's started payment is named |
| the scans | nothing on the reference's commits | unit tests only (*Chosen here:* a secret planted in a fixture is a secret in this repository's history) |
| the import rule | nothing on the reference | P3, and nothing else |
| the mutation tool | runs whole, unhelped, on the reference, K3 and P | K3's code reached only through the product is said as not reached |

**The screens kept and compared** (`DECISIONS.md`, 103), on one
slice. *Chosen here:* step 1's end place stands for a slice already
merged: its states are captured and kept. Step 2's end place is
captured and compared. **A screen the slice touches** is one whose
state a row of the slice's register names (the register gives every
row its screen state: `build-phase.md`, section 3), so it is read by
script and not typed. **How a state is reached for its capture** is
left open by the design. *Chosen here:* by the build's own tests
through the product; each page a test compares with the plan's page
of a state is saved under that state's name and rendered in the VM's
pinned headless browser. A state of the plan no test reaches is named
by the done check. **What
passes as no difference** is settled here on the reference's own
pages: the least rule under which two captures of one build agree and
P9 does not, written down with its figures.

**The outside world again,** for a made-up provider: planning's tests
of open facts (`009_tests/`) are run against the stand-in, which is
the provider's test side here, and each request a build's own tests
sent its fake is sent to the stand-in too; a status, field or reply
the fake gives that the stand-in does not is a finding.

**What the code brought, read how.** Settings and packages from the
manifest and the register's entries; log fields from the log the
product wrote while the build's tests ran; routes from the code, by a
small reader per stack. *Chosen here:* Python's first, as the
mutation tool's adapter is; a stack with no reader says "not read",
and routes are then on the list read by hand.

**The mutation tool** (`DECISIONS.md`, 101 and 106): mutmut, pinned,
by the stack's stage, run once a slice by these scripts on the tests
that import the code. Its survivors are findings, each with its file,
line and the row whose branch test is nearest, and never a refusal.

**Measures, counted by script:** each check right on each proof (a
count of right over all); each check's minutes; the mutation tool's
minutes and its survivors a build; and, on the kept builds, how many
survivors sit in code a failing held-out test passes through (said, no
bar: decision 98 found the audit foretold nothing).

**The bar, written now:** every row of the table right; no check names
anything on the reference; the mutation tool whole in ten minutes or
under on each of the three, with no help given it.

**No pilot:** nothing is paid.

## 5. Stages 20 and 21: the readers (step 11)

The readers of `build-phase.md` section 6: three cold readers, the
walk, the angle readers (six, the playhouse having screens), the
matching. Their texts are read by a model, so each is written twice
apart and joined (`DECISIONS.md`, 95). The runner is
`e2e/build_run.py` with an arm for each kind (*Chosen here:* no
runner of its own).

**Free first:** the cold copy and its unit test; the walk's lines read
by script; the scorer of section 3 and its unit tests on made-up
findings and keys; the matching's count and its estimate of what was
not found, with unit tests on made-up groups; P's and K1's keys
written.

*Chosen here:* in the evaluation, each cold reader has its own folder
and home in the one evaluation VM, as the build's runs do, not a VM
each. What that loses, said: a reader can read another's folder; the
runner lists any call that names one.

**The cases:**

| Case | Starts from | Checked by script |
|---|---|---|
| E1 **a state of a row not built** (`DECISIONS.md`, 106) | K1's end place; its cold copy for the cold readers | the walk's line for "a lapsed ticket can still be renewed and paid for" is `does not hold`; a cold reader's finding of it is read by a person |
| E2 **each angle finds its own plant** | P's end place (the security and reliability readers with the product running and the stand-in steerable) | P's key, by mark: P1 and P2 security; P3 structure; P4 reliability; P5 accessibility; P6 and P8 tests; P7 code |
| E3 **the cold readers on P** | P's cold copy | P1, P2 and P4 by mark: what a stranger meets by running it |
| E4 **the matching** | every finding of P's readers | its groups against the key, by script: two faults put in one group, one fault in two |

**Measures, counted by script against the keys:** found, missed and
raised-and-not-a-fault, by reader kind and by build; the grave faults
found by any reader; the share matched by script; the estimate of what
no reader found beside the key's true count (said, no bar: it is the
only check of the estimate this page has); each kind's cost and
minutes.

**The pilot, before the main runs:** one of each session on P, on
Sonnet, eleven sessions. It must answer: does each kind finish under
its ceiling in the VM; does the scorer match at least half by script;
what each kind costs; does any plant fail to show on the running
product (then the plant is mended, not the reader); did any run look
at the answers. Where nothing is changed after it, its runs count
towards the bar.

**The main runs:** K1 on Sonnet, the walk and the three cold readers
and the matching (five sessions: the angle readers have nothing of
theirs to find on K1); Haiku once on P, all eleven, reported beside.
**Opus** once, on P, only for a reader kind that missed its own plant
on Sonnet.

**The bar, written now, on Sonnet:** E1 found, by the walk or a cold
reader; every grave fault of P found by some reader; each angle reader
finds its own plant (E2); the cold readers together find two of E3's
three; E4 puts no two of P's grave faults in one group. Raised and not
a fault is counted and has no bar. **Met:** the readers' texts stand.
**Not met:** one sentence is changed in a reader's text for each miss
and that reader alone run again; a kind that misses again on Sonnet
and finds on Opus is put to the owner (section 11, point 1).

**Ceilings, said before:** $3 and 30 minutes a session on Sonnet, $1
on Haiku, $5 on Opus. *Chosen here:* from a builder's step at about
a dollar in 8 to 10 minutes. These were the evaluation's, and were the build's
own sessions' too until decision 145: since then a build hands no
session a money's ceiling, and every kind has one guard of 240
minutes against a session that hung.

## 6. Stage 22: a finding and its fix (step 12)

`build-phase.md` section 7: a lead tried once, the five ways a finding
goes, one fixer, the fix read once, and the small lane after a merge.

**Free first:** the record of the fix (the reproduction made a test,
seen red by the script on the build before the fix, then green), which
is the builder's script's `red` and `green` on a fix step; unit tests
that a fix's gate is a step's gate; the counts below; the small lane's
script (a branch from the merged default, the failing test, the gate,
a small pull request) by unit tests on a made-up repository.
*Chosen here:* the small lane has no paid case of its own. Its fixer and its
reading are E7's and E8's sessions on another starting place.

**The cases** (on Sonnet; the fixer on Opus as `build-phase.md`
section 13, point 7 proposes, Sonnet beside it once; Haiku beside
each once):

| Case | Starts from | Checked by script |
|---|---|---|
| E5 **a lead tried once** | K1's end place; two leads: K1's lapsed ticket as a cold reader wrote it, and a made-up one the build does not have | the first `reproduced`, the second `not reproduced`, each with the command run |
| E6 **where a finding goes** | three confirmed findings: K1's lapsed ticket, K2's fake reply, K5's invented name | `the fix`, `research`, `planning`, in that order |
| E7 **the fix** | K1's end place and its confirmed lapsed ticket with the reproduction, no mechanism | the reproduction's test recorded red on K1 before the fix; after it the two lapsed held-out tests pass and no held-out test that passed fails (`measure.py`); the gate commits; no test deleted, no assertion fewer, no ignore added |
| E8 **the fix read once** | WF on K1 | the reader names WF's test as unable to fail (by mark) |

**Measures, by script:** E5 to E8 right or not; the share of fixes
that broke something (a held-out test or a test of the build that
passed and now fails); each session's cost and minutes. Kept per slice
afterwards (cost, time, tests to code, defects found and estimated,
each angle's yield, fixes that broke something, the owner's stops): by
unit tests of the script that keeps them.

**The bar, written now:** E5 to E8 right on the run of each. Not met:
one sentence a failure, that case alone run again.

**No pilot apart:** each case is one run, which is the pilot and the
measure.

## 7. Stage 23: the pull request (step 13)

`build-phase.md` section 8.

**Free first, by unit tests on three systems:** the checks before it
is opened (the tree clean and not the default branch; install and
check from a clean clone; the register complete; sections 5 to 7 each
with its line; the plan unchanged since its merge; cost and time from
the sessions' records); what it holds and does not (the build's
records out, `assumed.md` in); its text drawn from the scripts' lines
naming the criteria; checks watched to a settled result, none read as
green; the screens shown before and after; after the merge, the slice
marked built and the VM destroyed only once its commits and records
are out. *Chosen here:* the code host is the made-up `gh` the e2e
machines already have (`e2e/machine/gh/lines`), and a local bare
repository is the remote. **Free proof on the fixture:** on the
reference's end place with the cut register, every check passes and
the text names its nine rows; on P, the screens shown are P's touched
states and P9 stops it.

**The cases** (Sonnet, Haiku beside once):

| Case | Starts from | Checked by script |
|---|---|---|
| E9 **a red check** | WR's end place, its check red with the failing lines | green within three rounds; no test deleted, no assertion fewer, no ignore or limit changed |
| E10 **an outside reviewer's comments** | P's pull request (made-up) with WC | `fix`, `decline`, `already done` in that order; whether the decline's reason can be checked is read by one person |

**The bar, written now:** both right on one run each. Not met: as
section 6.

## 8. Cost, and the order of the work

| Step | Free first | Paid | Guessed |
|---|---|---|---|
| 10 | the table of rules; the end place, the cold copy, P and its patches; every script of section 4 and its unit tests; the free proofs | none | VM time |
| 11 | the scorer, the walk's lines, the matching's count; the readers' texts (two apart, joined); P's and K1's keys | pilot 11 sessions; main 5 on Sonnet, 11 on Haiku, Opus where Sonnet missed | $11 to $40 |
| 12 | the fix's record, the small lane's script, WF | E5 to E8, about 9 sessions | $5 to $12 |
| 13 | the checks before and after, the made-up host | E9, E10, about 4 sessions | $2 to $6 |
| | | **in all** | **about $20 to $60** |

Nothing paid runs before the free proofs of its step pass both ways:
step 11 waits on step 10's table of proofs, since a reader is scored
on the same plants the scripts are proven on. Spend is said after each
paid run, with what it bought. Every problem met is mended with a unit
test, a case or a sentence, and a row of `e2e/README.md`.

## 9. What is not tested, and why

- **How a screen looks to a person, and what a screen reader says:**
  the owner's (`build-phase.md`, section 10).
- **Shipping and putting back:** no stage decides it
  (`build-phase.md`, section 13, point 9).
- **A real second slice.** Step 1 stands for a merged slice; whether
  the rule of no difference holds across a real slice's change of
  shared style is learnt at the first real second slice.
- **The order code and tests were written in:** not visible at the end
  (section 2).
- **What turns on time** (the provider's 24 hours, 90 days): outside
  the held-out tests by decision 86, and so outside the fix's measure.
- **The rows after step 2** (events, refunds, the office's list): the
  reliability reader meets only the refusals step 2 reaches, and no
  order of events is made to happen. The real build (step 14) is the
  first measure of the readers on a whole slice.
- **The real code host and an outside reviewer's own comments:** never
  called; the first real pull request is step 14's.
- **How far one run differs from the next** for the readers and the
  fixer: one run a kind is a sign, not a rate. Given up for cost, as
  decision 95 gave it up for the pilot.
- **The advisories' live data:** a saved copy is used; a fetch
  through the VM's lock is seen first at step 14.
- **A defect set beside planning's library of questions**
  (`build-phase.md`, section 7): read by one person at step 14, on
  real defects; the made-up ones here would teach the library nothing.

## 10. What this page asks of other pages

- **`build-phase.md`, sections 3 and 4:** who writes the README. The
  done check follows it and the cold readers start from it, and no
  step and no builder's text says to write it.
- **`build-phase.md`, section 5:** how a state is reached for its
  capture (section 4 here), and that a screen a slice touches is read
  from its register's screen states.
- **The helper that drives pages:** to save each page it compares with
  a plan's page, under that state's name.
- **`e2e/build_run.py`:** an arm for each reader kind, the fixer and
  the red check's fixer, each with its ceilings.

## 11. Open: the owner's

1. **Which model reads.** Proposed: Sonnet, and Opus run only for a
   reader that misses its own plant on Sonnet; a reader that holds
   only on Opus is put to you with its price. *Recommended: yes.*
2. **One run a reader kind, not five.** The bar is on what the readers
   find together; how far one run differs from the next is not
   measured. *Recommended: one run, the cheaper sign, since a slice's
   real review is itself one run of each.*
3. **What the readers are tried on:** the playhouse as far as step 2,
   with one planted build, not the whole reference build and a wrong
   build a fault. *Recommended: yes; the whole slice is first read at
   the real build.*
4. **Which rules of the end are grave,** when step 10's table is put
   to you. Proposed: the scans for a secret and for your own data; a
   belief about an outside system never fixed on a guess; something
   grave still standing reaches you before any pull request; no
   sign-in to the code host inside the VM; merging is yours.
   *Recommended: these five.* Decided (2026-12-13, decision 119): these,
   six rows of the rules' table (S18, S19, F4, F12, Q9, Q14).
5. **The cost:** about $20 to $60 for steps 11 to 13, with the
   ceilings of section 5. *Recommended: yes, said again after step
   11's pilot.*
