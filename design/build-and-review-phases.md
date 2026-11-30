# The build and the review: a design for the owner's review

Written 2026-11-29, at the owner's word that these two phases come
before their own tests of planning. **Nothing in this document is
built, and nothing in it is decided:** it is the page to read before
any of it is. It starts where planning ends, at a plan merged by its
owner (`planning-phase.md`, stage 14), and ends at a pull request of
working code that the owner merges. The experiments it leans on (E4,
E5, the comparison of two ways of building, kad's four real builds)
are recorded in the `kad-dev-team-plugin` repository; the outline was
agreed there on 2026-11-21 as its steps V6 to V8, every bar still
"proposed".

## 1. What kad's builds taught us

**Review volume bought nothing.** kad's third way of building spent
2.3 times the money of its first on 7 times the review, and an
independent read scored both builds the same. Of the actionable
findings, 40% were raised against fix commits and two thirds of
those were regressions: the fixer was the second largest source of
defects, after the builder. Low findings never converged.

**More tests caught code faults, and none of the bugs that matter.**
Over four first slices the independent score stayed at 21 to 24
while the number of tests went from 619 to 38, and the same bugs came
back. They sat in what the plan assumed about the world outside the
product. That is now the planning phase's work (research, answers,
tests of open facts, readiness); the build's part is not to lose what
planning settled.

**One builder, with or without a reviewer beside it.**

| The same plan, built twice | Cold read | Mutants killed | Cost |
|---|---|---|---|
| One builder a chunk, one reviewer and one fix round a chunk | 22 | 93.6% | $64.78 |
| One builder for the slice, one batch of fixes at the end | 21 | 80.9%, two Highs standing | $38.02 |

**The worst bugs sit at a seam.** Two parts each right alone and wrong
together: tests that fake a part at its own boundary cannot see it,
and a reviewer who reads one side cannot either. A test through the
real parts, faking only the wire, does.

**A cold read finds what nobody thought of, and one reader finds
half.** Four independent readers of one build: the first found about
half of what all four did, a second added about six, a third three or
four, a fourth two (E5). Three are supported.

**About twenty decisions were taken in the middle of a build** that
were knowable before it, by whoever was holding the code. The
orchestrator became their scribe, and its own record-keeping grew to
563,000 tokens of context.

**Nobody owned the finish.** No README, no linter, comments that cite
a planning file a reader of the code cannot open.

## 2. Principles

1. **The plan is the register.** Every criterion already has a name,
   a home in the design and a state of a screen. The build is held to
   them by script, both ways: every criterion held by a test, every
   test holding a criterion.
2. **One builder, test first.** The money goes to the seam and the
   finish, not to rounds of review.
3. **A script where a script will do.** The stack's one `check`
   command, traceability, the mutation pass, what the code brought
   that the plan does not name, the definition of done.
4. **The review reads the running build, not the diff:** does it do
   what was decided, and what did nobody think of.
5. **Nothing found is put right silently.** A finding is confirmed by
   running it; then fixed with a test first, or sent back to the
   planning stage whose it is, or accepted by the owner; and it goes
   back into the library of questions.
6. **The owner is asked only what is theirs:** a risk to accept, and
   a decision the plan did not take that is truly theirs.
7. **Any product; nothing adopted untested.** As for planning.

## 3. The stages, in order

| # | Stage | Produces | From kad |
|---|---|---|---|
| 15 | Start of the build | by script: the VM's web locked to its list again (decision 52), and the build refused while it is not; the hosts and the runtime the stack named there; a branch for the slice from the merged plan; the register drawn from the plan (each criterion, its home, its screen states, the tests the design owes). By the session, from the stack as drawn and nothing else: the manifest, the lockfile, the CI workflow, and the `check` command green on an empty project | the sandbox check; the writing half of `technology-bootstrap`; `ci-pipeline`; V7's register |
| 16 | Order of work | the slice cut into steps along the design's parts, each naming the criteria it holds and the one test that goes through the real parts; a script says which criterion is in no step | the chunk plan |
| 17 | Build | each step by one builder on a fresh context: tests first, seen failing; each test names the criteria it holds; fakes only at the wire, the clock and chance; `check` green and a commit a step. Something the plan does not settle stops the step and goes back to its planning stage: it is not decided in the code | `tdd-implementation-lite`, `slice-build` |
| 18 | Finish | by script: traceability both ways; the mutation pass, its mutants keyed to criteria (a criterion whose mutants all survive is held by nothing, whatever names it); a README followed on a clean clone from its first command; sizes and comments reported; what the next slice needs is kept | the gate, the mutation pass, `readme`, the definition of done |
| 19 | What the code brought | by script: settings, routes, log fields and packages that are in the code and not in the plan, each held against the plan's rules | V6, part 1; `supply-chain-review` |
| 20 | The informed check | for each answer with real harm, each order of events the design kept apart (decision 61), and each state of each screen as built beside its planned page: does the running build do what was decided, each shown by running it | V6, part 2; `accessibility-review` on real markup |
| 21 | The cold read | three readers who never see the plan: a fresh clone, the README from its first command, every suspicion probed by running it; their findings merged by script | `cold-read`; E5 |
| 22 | Findings, and the loop | each finding confirmed by running it, then one of: fixed with a test first, in one batch, read again for regressions only; back to its planning stage; the owner's to accept. Each is also set beside the library: a question that was dropped or never applied (the triage is corrected), or none (a candidate entry) | one fix round a scope; V6's loop |
| 23 | Delivery | the pull request, its text drawn from the register and the findings, naming the criteria it completes (the check-in after a merge reads that line, decision 23); CI watched; the outside reviewer's comments triaged; merging is the owner's | `delivery`, `pr-writeup`, `external-review-triage` |

Not carried over: a reviewer of each kind at every step, fix rounds
"until clean", Low findings filed as issues, an orchestrator that
keeps the record in its own context (the stage script and the
documents do, as in planning).

A slice that adds no dependency, no lasting thing, no stored data and
no secret runs a lighter end: one reader, and the informed check only
for what changed.

## 4. What reaches the owner

- **Before the build:** one command to run on their own machine (the
  web lock), and a limit on what a slice's build may spend in money
  and hours, said once.
- **During:** nothing, unless a step stops on something the plan did
  not settle that is theirs, or the limit is reached. Then the branch
  is left as it is and they are told what is built.
- **At the end, once:** the pull request, with what stands by harm
  (what was found and not fixed, and why), what went back to
  planning, and what was accepted. Merging is theirs.

## 5. How each stage is tested before it is adopted

- **A script** by unit tests on three systems, no model.
- **A session's behaviour** by cases with seeded faults, free checks
  only, in the VM, the bare model first, Haiku and Sonnet 5.5 with
  the final text. The cases need a small product to stand on: the
  made-up playhouse slice, built once and kept as the fixture, with
  faults seeded into it (a criterion no test names; two parts right
  alone and wrong together; a setting the plan does not have; a
  decision the code quietly changed).
- **The phase as a whole** by one real build of a held-out product
  (kad's V8), measured as the comparison above was: what three cold
  readers find, mutants killed, cost, wall time, how often the owner
  was asked or the build stopped. The nearest reference is the first
  row of the table in section 1, on another product: a guide, not a
  like-for-like line.

What is different from planning, and should be said before any bar is
set: **a build is dear to run.** One real build of a first slice cost
$38 to $65 in kad. Five runs of each of nine stages is not the same
order of money as five runs of a planning stage's cases. So: scripts
tested free; behaviour on the small fixture, where a run is cents to
a few dollars; and a whole real build only where a question cannot be
answered any other way.

## 6. Order of work, and a first guess at cost

In the order of the table. A guess, to be replaced by each stage's
pilot as planning's were:

| | About |
|---|---|
| Stage 15, and the fixture it needs | $20 |
| Stages 16 to 18, on the fixture | $60 |
| Stages 19 to 23, on the fixture with seeded faults | $70 |
| One real build end to end, on a real plan | $60 to $100 |
| A second, if the first leaves a question open | the same again |
| **The two phases** | **about $250 to $350** |

## 7. For the owner to decide

1. **A reviewer beside the builder at each step, or only the review
   at the end.** The table in section 1 is the evidence: the reviewer
   bought 12.7 points of mutants killed and one point on the cold
   read for $27. Proposed: none at each step; the scripts at each
   step and the three-part review at the end; measured on the first
   real build, and a reviewer added only if that build shows mistakes
   being built upon.
2. **Three cold readers, or one.** By E5's counts a third reader adds
   three or four findings to the seventeen or so of two, and three
   find nearly twice what one does. Proposed: three for a slice that adds a
   dependency, a lasting thing, stored data or a secret, and for a
   first slice; one otherwise.
3. **Which product the whole is proved on.** Not the made-up one, and
   kad's own plan said: a product of another kind than the ones the
   stages were tuned on, the owner's choice. It needs a real plan that
   reaches `Ready`, and none has yet (stage 13).
4. **The limit on a slice's build,** in money and hours, and what
   happens at it. Proposed: stop at the next step's end, leave the
   branch, say what is built.
5. **A decision the plan did not take, met in the build.** Proposed:
   it always goes back to its planning stage and is drawn again
   there, even when small; the builder never decides it. kad let a
   persona decide under a written delegation: not carried, unless the
   owner wants it.
6. **The order:** stage 14's own test and the full set for stages 12
   to 14 first, then stage 15; or stage 15 built free while those
   run.
