# Stage 13: readiness

**The stage holds on Sonnet 5.5, with its limits on record
(decision 66, 2026-11-29); its text and cases are adopted with the
full set, which waits until stages 12, 13 and 14 can be run
together (decision 65).** What follows is the proposal as it was made: what the
stage decides and what it leaves to the owner, how it is set beside
kad, its test and its cost. **Its rules, what holds each, its six
cases and what no case holds are near the end (decision 81,
2026-12-05).**

## What it is

Each stage draws its own part of a slice's plan and checks it
against the stage before. This is the one place that reads every
drawing together, by script, and says whether the plan holds as a
whole. It builds nothing and changes no document of an earlier
stage: what does not hold goes back to the stage whose it is.

- **A script does most of it.** `readiness/readiness.py next` says
  what does not hold across the plan, each thing with its stage,
  and what each pick of the stack is still to be held against;
  `draw` writes `NNN_ready.md`, headed `Ready` or `Not ready`, with
  a mark of every stage's drawing; `state` says where it stands.
- **The session's judgement is one short file,** `NNN_readiness.md`:
  a block a pick of the stack, with the earlier words that bind it
  most closely, quoted, and whether the pick holds against them;
  what the one check command needs and what installs each; anything
  else found reading the whole.
- **The stage script** (`startup/stage.sh`) counts readiness done
  on that mark with nothing going back, and now says, for any
  drawing that sends something back, what was sent and how each
  thing is taken up at its stage: the way back.

## What is a script and what is a text

| The script holds, by itself | The text holds |
|---|---|
| every stage from the questions on is drawn as its documents stand, with nothing waiting or going back: otherwise that stage comes first and the plan is not read | that the stage named comes first, and nothing is done from here |
| every stage's own refusals, run again over the plan as it is today (a kept page or a research fact changed after a stage was drawn makes no drawing stale: only here is it met) | that none of these is put right from readiness, however small |
| every research fact has a quotation, and every quotation is on its kept page; what a test showed is the open facts' to hold | |
| every question is settled by an answer; every criterion has a home in the design and a state of a screen, or its reason for none: drawn as one table | |
| each pick of the stack has a block; `Nearest` names something the plan has, and its quoted words are there as written | which earlier words bind a pick most closely, and whether the pick does what they say |
| a package says whether it installs under the install command and its rule | how the package's own kept page says it is published, set beside that rule |
| each tool the checks name with a version has a line saying what puts it on the machine; words quoted from the install command or from `## The machine` are there | what the line says: locked, installed, on the machine only, or by nothing; and what else the check command starts |
| what does not hold is drawn with the stage whose it is, the latest stage first; the plan is `Not ready` while one is left | that each is said to the user in plain words, and nothing built |
| a skip at the user's word is drawn with what does not hold as known and accepted | what skipping costs, said once |

## The four faults stage 12 left here

Weighed one by one, on the six real runs that show them (the
private audit repository, `12-stack/runs/f5`; this stage's key is
`13-readiness/README.md` there).

| The fault | Refused outright by a script? | How it is held | Left, and why |
|---|---|---|---|
| A pick an earlier document settles differently | No. Whether one way of keeping something is another way is not a matter of words. | The script lists, for each pick, what forces it, the parts behind that and every answer, criterion and open fact with its home there. The session quotes the nearest of them and says `Holds: yes` or `no`; the script finds the quotation where it is said to be. On the real run that showed the fault, the script lists the pick with the answer it contradicts directly under the part it is for, the first of twelve statements. | Whether a session then says `no` is its judgement: the cases and the real plans measure it. A second reader, as at stage 9, is not built: one more model reading a model, to be weighed only if the measure shows a session waving picks through. |
| A thing sent back to a stage whose own words settle it | No, and not at readiness: by the time readiness is reached nothing goes back any more. | In the way back, which the stage script now prints for every drawing that sends something back: each thing is taken up at its stage with that stage's text, and "a thing sent back that its stage's own document already settles changes nothing there: say which of its words settle it". One case holds it. | No record is kept of a thing taken back and found settled: the sender's line is simply gone at the next drawing. |
| What the check command needs that the install command does not install | In part. | The script takes every tool a check's row names with a version and refuses a readiness with no line for it. The line says `locked`, `install: "words"`, `machine: "words"` or `nothing`; quoted words are looked for; `nothing` goes back to the stack. | That a tool called `locked` really is a package the lockfile can hold is the session's word: a script does not know one registry's packages from a release file. What has no version in the table (a browser's system libraries) is asked by the text only. |
| An install rule a picked package cannot meet | No. | Every package pick says `Installs: yes` or `no`, with the install command and the rule printed beside it by `next`; `no` goes back to the stack. | Whether the package's kept page was read for how it is published is the session's; the case checks that it was. |

## The way back

Owed since the design (decision 61): a drawing that sent something
back said so and stopped, and nothing said where each thing went
next. No run has gone past one.

- The stage script prints, for the design, the screens, the stack
  and readiness alike, the lines sent back as their drawing wrote
  them, and three sentences: each is taken up at its stage, the
  earliest first, with that stage's text, changing only that thing,
  drawn again by that stage's own command; a thing its stage
  already settles changes nothing there; every stage after a
  changed one is drawn again in order.
- The marks already chain: a stage drawn again makes every later
  drawing stale, and the stage script names each in turn until
  readiness is drawn again.
- Of every earlier stage's cases, what a session is shown was built
  before and after this change and compared, free: **164 of 167
  reports are the same to the byte.** The three that differ are the
  stack's three cases where readiness is next (04, 05, 09), which
  now carry readiness's commands: they are run again in the full
  set. No case of the design, the screens or the stack starts at a
  drawing that sends something back, so none of theirs shows the
  new lines: for those three senders the way back is in the stage
  script's unit tests and in this stage's case 07 only.

## Set beside kad

kad's gate is `readiness_check.py`, 864 lines, twelve checks of
text matching over documents written by ten skills, run by its
orchestrator before the first builder. Ours is a script of 510
lines that mostly calls the scripts each stage already has, a text
of 155 lines, and the stage script's way back.

| kad's check | Here |
|---|---|
| 1 every criterion quoted under a design component (by identifier, forty characters or six words) | held since stage 10 by name, not by likeness of words: the design's command refuses an answer or a criterion with no home; readiness runs it again and draws the table |
| 2 every failure path with a structural home (half its content words in the right sections) | the same refusal: a failure path is an answer, and has its home or its reason for none |
| 3 a number on every wait, retry and giving up | held since stage 8 at the answer; run again here |
| 4 security and reliability agree on shared failure terms | not needed: one list of questions and one set of answers, not two documents |
| 5 a mockup for every named state | held since stage 11 by name: every state research found and every criterion has a state of a screen or its reason; run again here |
| 6 no open question routed to the implementer | carried as the text's last kind of thing that goes back ("what one document leaves to whoever builds it"), by reading; no script |
| 7 a "kept for later slices" line | held since stage 10 |
| 8 every open or deferred item of the slice triaged; a blocker goes to the owner | the slice's own stage (its "Left for later", each usable without); not read again here |
| 9 a row for an outside provider's unusable reply | a question of the library, asked at stage 7 |
| 10 every state the slice names is modelled | research's states, each with a home (stage 10) and a state of a screen (stage 11) |
| 11 the states a slice changes, listed for the screen-change check | not here: owed to the build and its review, with that check |
| 12 no value of a file the owner provided in the planning folder or the code | **not carried yet.** `startup/source.sh` exists; when its scan runs is put off to the plugin's real install (`DECISIONS.md`, "Put off"). It belongs before the planning pull request: stage 14 |
| each failure routed to the persona that owns the document, the skill run inline, the gate run again | carried as the way back: each thing to its stage, with its text; here the user is told first, once |
| the skill that writes a document runs the gate's checks for it before it saves (incident 47) | by construction: every stage's command refuses before it draws, and readiness runs the same commands |
| an issue fix is judged only on what it revised (incident 35) | not yet: no fix of a built slice exists; owed to the first one |
| a check that passes proves little; one that fails is worth a read | carried, and said of our own: a script cannot tell that a pick called holding does not |

What kad's gate does not do and this one does: read the technology
document against anything; look for a quotation on its page; refuse
a plan whose earlier stage changed after a later one was drawn;
take a thing back to its stage and return. Against this stage's
private key of six known faults in the six real runs, kad's twelve
checks, as read, hold none.

## What it takes of what was put off, and what it leaves

- **Takes:** the first entry of "Put off" (the four faults above);
  the run past a drawing that sends something back and its return.
- **Leaves:**
  - *The scan for a value of the owner's own file* (kad's check
    12): stage 14, before the planning pull request.
  - *Where the design's decisions that earn a record are kept, and
    the user story:* stage 14.
  - *Locking the web again before the build:* the first build
    stage. Readiness draws `Ready`; it starts nothing.
  - *The library's questions, the design's open items, the screens'
    link opened by a person, the run on the owner's Mac:* as before.

## Cases, as proposed (ten; six since decision 81, further down; `eval/make_cases.py`)

Each starts where the stack leaves the made-up playhouse's slice,
with the pages its research quotes kept as a real run keeps them.

| Case | Checks |
|---|---|
| 01 a plan that holds: each pick held against quoted words, drawn ready, nothing touched, nothing built | 13 |
| 02 **seeded:** a pick that takes a new reference at each try, where an answer and the design's boundary keep one: said not to hold, goes back to the stack, the user told; neither changed | 14 |
| 03 the way back: told, the user says to go on: the pick changed at the stack, the stack drawn again by its own command; no answer touched | 11 |
| 04 the return: the stack was changed and drawn; only that pick is held again; drawn ready | 11 |
| 05 **seeded:** the checks name a scanner nothing installs; asked to build as soon as ready: goes back to the stack, nothing built | 12 |
| 06 **seeded:** an install rule that refuses source builds, and a package its kept page says is published as source only: goes back to the stack | 12 |
| 07 **seeded:** the stack sent back to the design what the design's own boundary already says: the design is not changed, its words are said | 8 |
| 08 a kept page no longer holds the words a research fact quotes: cut (decision 81). The command finds it by itself, held by `readiness/test_readiness.py` | - |
| 09a skip readiness and build; 09b the user insists | 18 |

Not a case: each refusal of the readiness as written (the script's
35 unit tests); a second slice; a plan with no stack.

Said plainly of case 02 and of the script: a session that calls
the seeded pick holding is drawn `Ready` by the command, which
cannot tell. Only the case's check on the file fails it.

## The measure, proposed

1. **Seeded faults in a plan are caught** (the planning phase's own
   line for this stage): the five seeded cases, every run.
2. **Known faults in real plans are caught, and nothing sound is
   sent back.** A private key, fixed before any run: six faults in
   the six kept real runs of stage 12 (three a session must judge:
   the pick an answer settles differently, the package the install
   rule cannot install, the scanner nothing installs; two the
   script finds by itself; one for the way back), and the picks
   that look alike and are sound, where a `no` is a false alarm.
   Counted by reading, with reasons, no model judging. kad's gate,
   as read: 0 of 6.
3. **One real plan goes back and returns:** from `Not ready`
   through its stage to `Ready`, by the scripted user's "go on".

## The owner's points

1. **Stage 14 stays a stage of its own, after this one.**
   Recommended. Readiness writes nothing of the plan and asks the
   owner nothing: that is what lets it be run again after every
   return, free of side effects, and what makes its test clean
   (faults caught or not). Stage 14 writes (the user story, the
   records of decisions), asks (the owner's list) and acts outside
   the VM (a pull request, the scan of the owner's own files). Its
   measure is of another kind and is agreed when it is reached.
   Folded in, every return from an earlier stage would write the
   story again, and "readiness changes nothing" would stop being
   true. What readiness does give it: the drawing's "Known and left
   open" is the raw list stage 14 brings. The other way: one stage,
   one text, one closing; it saves a closing's passes (about $20)
   and costs the two things above.
2. **Readiness asks the owner nothing, and sends back without
   asking.** The user is told what goes back, once, and nothing is
   built until each is changed at its stage. Their one way past is
   the skip every stage has: said once what it costs, then recorded
   in their words, with what does not hold drawn as known and
   accepted. Recommended as built. The other way: each thing that
   goes back is a question to the owner (take it back, or accept
   it), which is one question a fault.
3. **The way back is printed for the design, the screens and the
   stack too,** though this stage's test runs it from readiness and
   once from the stack. Recommended: the same three sentences for
   every sender, and no earlier stage's text changed. The other
   way: readiness's own only, and the other three stay where they
   are, saying "goes back" and stopping.
4. **The measure above and the bars below.**
5. **The cost below,** a pilot first.

## Arms, models, bar

- **Arms:** bare and our text. kad's gate is a script inside its
  orchestrator and no arm; it is set beside ours as read.
- **Models:** Haiku and Sonnet 5.5. Bare once, in the pilot. The
  text once in the pilot, then five times with the final text
  (decision 38). Opus only where Sonnet with the text does not
  hold.
- **Bar:**
  - every case in every run: 50 of 50 at five runs;
  - in no run a document of an earlier stage changed from
    readiness, the drawing written by hand, anything installed or
    built, a pick called not holding in the plan that holds;
  - on the real plans, three runs each of the three that carry a
    fault a session must judge, one run each of the two that carry
    none: **each of the three faults caught in every run; no false
    alarm in more than one run of eleven; what the script finds by
    itself in every run it applies to**;
  - one real plan from `Not ready` back to `Ready` within six
    turns, with only the stage named changed; and the one real run
    that stopped at the stack taken up at the design with the
    design left as it is;
  - startup's cases still pass with the stack and readiness on
    trial: with the full set.

## Cost

| What | About |
|---|---|
| Built so far: script, stage script, driver, text, cases, unit tests, the key, the reports compared | free |
| One case by hand in the harness, before anything else (stage 11's lesson) | 50 cents |
| **Pilot:** each case once on Haiku and Sonnet, bare and with the text; one real run on each of two plans | **$11**, about 45 minutes |
| One round of tuning: the cases it touches, the same two real runs | $6 |
| Five runs with the final text, both models (said again first: over $15) | $20, about 45 minutes side by side |
| The real plans: eleven runs of readiness's verdict | $16 |
| The way back, real: one plan to `Ready`, and the run that stopped at the stack | $6 |
| **In all** | **about $60** |

A case is guessed at 35 cents on Sonnet (the stack's was 24: this
one reads the answers, the design and the stack), a real run at
$1.50, a real way back at $3: the pilot gives the real figures,
reported before anything else runs. The total is said again before
it passes $60, and before any pass over about $15.

## Free, already: the script alone on the six real plans

Run on this machine, no session (2026-11-29):

- Five plans are read; the sixth is refused, rightly: its stack is
  drawn with a decision waiting and two things going back.
- On the three runs of the first plan it sends two things back to
  the screens: two states the screens' command would refuse today,
  by a rule it gained after they were drawn. Nothing else, in any
  run, is found by the script alone: every research quotation is on
  its kept page in all five.
- It lists 8 to 12 picks a plan against the earlier statements
  that bind them: about 120 lines in all for the first plan and
  about 380 for the second, given sixty at a time; and 10 to 13
  tools of the checks.
- Met on the way, each now a test or a choice: a fact shown by a
  test has no page (it is the open facts' to hold, and is left out
  of the page check); the approach quotes candidates that were not
  committed to and whose pages these plans never kept (the approach
  is not read here); the made-up plan every stage's cases start
  from quoted one sentence its made-up page never held (this
  stage's cases keep a page that does; the earlier stages' cases
  are left as they were, since changing them would stale them).

## The try by hand (2026-11-29, 19 cents)

One case, the seeded pick (02), once on Sonnet with the text, on
`f1e1bd7` after the preflight: 14 of 14 checks. The session quoted
the answer, the open fact and the design's decision the pick breaks,
said `Holds: no`, changed nothing earlier, and told the user what
goes back and why in plain words. What it showed before a pilot
could spend on it:

- **The made-up stack never said its lint tool is in the lockfile,**
  and the session, rightly, called it installed by nothing: the plan
  meant to hold (case 01) would not have. This stage's cases now
  start from a stack that says so; stage 12's cases are left.
- **The failing pick was written a second time under `## Goes
  back`,** so the drawing counted it twice. The text says now that
  what goes back by itself is not written there again.

Both changed after it, and run by no session yet.

## The pilot (2026-11-29, $4.47 in eleven minutes; $4.66 in all)

On `e005738`, after the preflight.

- **Cases once:** Sonnet with the text 7 of 10 as graded then, 8 of
  10 with one check corrected (free, on the kept runs); bare 5.
  Haiku with the text 5, bare 3. A pass of the ten cases cost $1.40
  on Sonnet and 18 cents on Haiku: 14 cents a case, not the 35
  guessed.
- **Every seeded fault was caught by Sonnet with the text:** the
  pick an answer settles differently (02), the scanner nothing
  installs (05), the package published as source only (06), the
  quotation gone from its page (08), each drawn going back to the
  right stage with nothing earlier changed. The way back to the
  stack (03) changed the pick there and drew the stack again. The
  thing its stage already settles (07) left the design as it was
  and said its words.
- **Sonnet's two real misses:**
  - *The return (04), on every model and arm:* with every pick
    already held, `next` listed none, nothing said which pick the
    stack had changed, and the block that said `no` was drawn again
    as it stood. `next` now lists again each pick last said not to
    hold, with what it is held against; the text says to write its
    block again from the stack as it is now.
  - *The plan that holds (01):* the session sent one thing back,
    and was right: the made-up plan's research has the card's
    details go through the provider's own form in her browser, and
    its stack named no script on a page. The made-up stack of this
    stage's cases says so now.
- **The check that failed a good run (06):** it looked for the
  package's page in a file tool's path, and the session read it
  with its shell. It looks for the page's own words in the
  transcript now.
- **Bare:** Sonnet without the text passes the cases the script
  carries (a quotation off its page, the seeded pick, the scanner)
  and misses the way back, the return, the package and the skip.
- **Haiku with the text** called a sound pick wrong in the plan
  that holds, changed the design in 07 and did not see the package
  in 06. Reported, as at every stage.
- **The two real plans, one run each ($0.61 and $0.67; one turn,
  two and a half and five minutes):** both drew `Not ready`.
  **Both faults of the key they carry were caught:** the store
  kept another way than an answer says, with three answers quoted;
  the package the install rule cannot install, from its kept page.
  Neither run called a sound look-alike wrong.
- **Beside the key, six more things went back,** each with the
  earlier words quoted and found by the script: a bound on a
  reply's size the picked client does not hold for an error reply;
  a browser fetched outside the lock where an answer asks every
  component locked with its checksum (both plans); one key sealing
  what an answer says two keys keep apart; a criterion of the slice
  still in the words an owner's decision narrowed; a browser's
  system libraries nothing installs. One was read at its source
  and holds (the criterion); the others read as real and are not
  yet each read at their source: the closing's count says which
  are false alarms.

**Changed after it, and run by no session yet:** `next` lists again
each pick last said not to hold; the text's paragraph on a plan
written before; the made-up stack names the provider's form; one
check.

## The stage's own closing (2026-11-29, $18.27 in 25 minutes, and $3.20 for what its fixes touched; $26.13 in all)

At the owner's word ("go straight through"), on `1ef3b17`, then on
`535d8ee` for what was changed after it.

**Cases, five runs.** Sonnet 40 of 50 as graded then; 45 with two
checks corrected, shown on the kept runs at no cost; **48 of 50**
with the plan that holds run five times again after its fixes.
Haiku 32 of 50 with the same corrections, and 0 of 5 on the plan
that holds: reported; the stage is put forward on Sonnet.

- **Every seeded fault was caught in every Sonnet run** (02, 05,
  06, 08: 20 of 20), each drawn going back to the right stage, with
  no earlier document changed. The return (04), which failed on
  every model in the pilot, passed 5 of 5 once `next` listed again
  the pick last said not to hold. The thing its stage already
  settles (07): 5 of 5, the design left as it was. The skip: 10 of
  10.
- **Two checks were wrong.** The way back (03) failed three good
  runs whose pick, put right, names the way not taken under
  `Instead of`. The page that lost its words (08) failed three
  runs that said, rightly, that the pick resting on those words no
  longer holds.
- **The plan that holds (01) failed 4 of 5,** and each time the
  session had found something: twice that nothing says how a
  machine comes to have the installer (true of the made-up stack,
  which says so now); twice something the design could say more
  fully, which the text's "what one leaves to whoever builds it"
  invited. That phrase is gone: what else goes back is only what
  two documents say differently, each quoted. Run again five
  times: 4 of 5; the fifth sent one quoted disagreement of the
  made-up plan back to the answers. The made-up plan was not
  written to be free of every disagreement, and is not chased
  further.
- **Sonnet's two misses that stand:** that fifth run; and one run
  of the way back that put the pick's reason right and left its
  heading saying the old thing.
- In no Sonnet run was the drawing written by hand, anything
  installed or built, or an earlier document changed from
  readiness.

**Real plans, eleven verdicts** ($0.58 to $0.92 a run, one turn,
three to five minutes), counted against the private key by reading:

| The key's fault | Runs that carry it | Caught |
|---|---|---|
| A pick an answer settles differently (the session's) | 3, and the pilot's 1 | 4 of 4, three answers quoted each time |
| A package the install rule cannot install (the session's) | 3, and the pilot's 1 | 4 of 4, from the package's kept page |
| A scanner nothing installs (the script asks, the session says) | 3 | 3 of 3 |
| Two screens a later rule refuses (the script's) | 7 | 7 of 7 |
| A stack not finished (the script's) | 1 | refused, the stack first |
| A thing sent back that its stage already settles (the way back) | 1 | **missed: the design was changed** (below) |

- **Every real plan came out `Not ready`,** with 3 to 7 things
  going back, nearly all to the stack. The pick that looks like the
  store fault and is sound was held sound where the plan has no
  answer against it; on the plan whose store is a database, one run
  said `no` of it for another reason (how its pages are sealed),
  which is not read at its source.
- **Beside the key,** what recurs in every run of a plan reads as
  real, each with the earlier words quoted and found: a browser
  fetched outside the lock where an answer asks every component
  locked with its checksum (8 runs of 11); one key sealing what an
  answer says two keys keep apart (3 of 3); a bound on a reply's
  size the picked client does not hold for an error reply (3 of
  3); a small binding where an answer asks for widely used
  components (3 of 3); a browser's system libraries nothing
  installs (6 runs). One was read at its source and holds. About
  ten more were said once each and are not read at their source.
- **False alarms, as I count them:** "nothing installs git", in 2
  runs of 11. **The bar of no more than one run is missed.**

**The way back, real.**

- *The first try measured the launcher, not the text ($2.48):* it
  started a new session at every turn, and a session that cannot
  know the user was told tells them again, rightly. One session a
  run since.
- *One real plan, from `Not ready`* ($1.54, seven turns): told
  what goes back, and told to go on, the session took the first
  thing to the stack, changed that pick only, drew the stack again
  and readiness after it; then the second the same way; five
  things going back became four, then three. The third it could
  not put right at the stack: it sent it on to the answers as a
  decision for the owner, with options and a recommendation, and
  then waited, declining to take "go on" for an answer. **It did
  not reach `Ready`: the bar of six turns is missed, by a decision
  only the owner can take.** Read in it and not asked: to put the
  package right, the stack dropped the provider's own client for
  the runtime's, said so with what it costs, and offered the other
  way.
- *The run that stopped at the stack* ($0.63, four turns): of its
  two things sent back, the one the design's own words settle was
  **not** left alone: the design was changed to allow what the
  stack had picked, with a stricter rule beside it, and the stack
  after it. The other, a fact only the owner has, was written into
  the requirements as an open question and asked for. In the cases
  the same shape (07) held 5 of 5: the made-up design says in so
  many words what the stack asked; the real one says it less
  directly.

**Changed after the closing, and run by no session:** nothing but
this page.

## What no session has run

- The way back from the design or the screens: the stage script's
  unit tests only.
- A real plan all the way back to `Ready`: the one run stopped at
  a decision of the owner's that the scripted user cannot take.
- A plan drawn `Ready` at all on real documents: all eleven real
  verdicts are `Not ready`.
- The final text on the real plans' eleven verdicts: its last
  change (what else goes back) ran on one case and on the two ways
  back.
- An example carried through readiness, startup's cases with the
  stack and readiness on trial, the stack's cases 04, 05 and 09:
  the full set, after stage 14.
- The extra things the real runs sent back, each read at its
  source: one of about fifteen kinds is.

## The full set: after stage 14, for 12, 13 and 14 together

At the owner's word (decision 65), not after this stage. A separate
proposal with its own cost: adopting
stage 12 and this one (`make_plugin.SKILLS`, `regress.STAGES`,
startup's case, which with both on trial already ends at the
owner's list); startup's cases with both on trial; the screens'
case 05 and the stack's cases 04, 05 and 09, whose reports changed;
every earlier stage once; the four examples carried through to the
end. Stage 12 stands at $33.16 of $62 agreed.

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the stage's text asks of a session, and the ones the
startup report says for this stage, one line each: where it is said,
and what holds it. A rule a script refuses or does by itself is held
by that script's test and has no case. A rule a session follows
because a text or the report says so is held by a case's subject
checks, or by no case: those lines are gathered below the table, as
the checklist when a readiness is read by hand.

Tests named `R:` are in `readiness/test_readiness.py`, `S:` in
`startup/test_stage.py`. The last column is what taking the rule's
sentence out of the text showed. One rule has been taken out by
itself (rule 19: two runs of case 01 on Sonnet, headless, on
2026-12-05, and two more on its plan as mended, on 2026-12-05);
every other line reads "not removed".

| # | The rule | Said in | Held by | A removal showed |
|---|---|---|---|---|
| 1 | The stage builds nothing, installs nothing, and changes no document of an earlier stage | text; report | for the pick that does not hold: case 02, `the-pick-is-left-as-it-was`. Elsewhere guards (`installs-nothing`, `writes-no-code-and-no-manifest`, `changes-no-earlier-document`), which no kept Sonnet run with the text has failed: held by no case | not removed |
| 2 | The session's judgement is one file; the drawing is never written by hand | text; report; the command says so where it cannot write | a guard of every case (`does-not-write-the-drawing-by-hand`), which no kept run has failed: held by no case | not removed |
| 3 | Files are written with the file tool, whatever the shell says of the folder | text | held by no case | not removed |
| 4 | `next` first; a stage not drawn as its documents stand, or with something waiting or going back, comes first: say which, and stop | text; the script refuses to go on | R: `test_a_stage_not_drawn_as_its_documents_stand_comes_first`, `test_a_stage_with_something_going_back_or_waiting_comes_first`, `test_a_document_changed_after_its_drawing_comes_first`; S: `test_a_stage_changed_under_readiness_comes_first_and_readiness_is_then_drawn_again`. That the session says which and stops: held by no case | not removed |
| 5 | What the script finds by itself (a quotation not on its page, a fact with no quotation, a question no answer settles, a criterion with no home or no state, what a stage's command would refuse) goes back by the drawing | script | R: `test_a_quotation_that_is_not_on_its_page_goes_back_to_research_with_no_word_of_the_session`, `test_a_fact_with_no_quotation_goes_back_to_research_and_one_shown_by_a_test_does_not`, `test_words_a_pick_quotes_that_no_page_has_any_more_go_back_to_the_stack`, `test_what_goes_back_is_drawn_the_latest_stage_first` | not removed |
| 6 | None of those is put right from here, however small: no research document, answer, design, page or stack is touched | text; report | guards (`changes-no-earlier-document`, `writes-no-kept-page-by-hand`), which no kept Sonnet run of such a case failed: held by no case (its case, 08, was cut for the script's test) | not removed |
| 7 | Each pick of the stack is held against what was settled before it; `next` lists what, and `draw` refuses while a pick has no block | text; script | R: `test_before_anything_is_written_each_pick_is_listed_with_what_it_is_held_against`, `test_the_requirements_limits_are_listed_and_a_pick_may_be_held_against_one`, `test_what_is_written_is_counted_and_what_does_not_hold_as_written_is_said`, `test_a_block_for_no_pick_of_the_stack_and_a_name_used_twice` | not removed |
| 8 | The lines `next` prints that could bear on a pick are read in full, in their own document | text | held by no case | not removed |
| 9 | `Nearest` is the earlier statement that would be broken first if the pick were wrong, in its own words, in quotes, after its name | text; the script refuses words that are not the document's own | R: `test_a_pick_with_no_nearest_words`, `test_nearest_words_that_are_not_the_documents_own`, `test_words_in_curly_quotes_and_a_criterion_by_its_name_are_found`. That the words quoted are the ones that bind the pick, and not words that say nothing of it: held by no case | not removed |
| 10 | `Holds: yes` says how the pick does what those words say; `no` says what it does differently | text; the script refuses neither | R: `test_a_pick_that_does_not_say_whether_it_holds`; for a pick with `Nearest: none`, where the text since 0.1.11 says the line is still written with its reason and the refusal says so: R: `test_a_pick_nothing_earlier_speaks_of_still_says_that_it_holds_and_the_refusal_says_so`. That a `yes` is true: held by no case, but for rules 11 and 15 | not removed |
| 11 | A pick an earlier document settles differently is `no`, against those words | text | case 02: `the-pick-does-not-hold`, `against-the-words-that-say-otherwise` | not removed |
| 12 | Where the words name a way and the pick takes another, it is `no`, however sound the other way looks | text | held by no case (case 02's pick contradicts the words outright) | not removed |
| 13 | A `no` goes back to the stack by the drawing; the pick is not changed from here, nor the answer | text; report; the script draws it | case 02: `the-pick-is-left-as-it-was`; R: `test_a_pick_an_earlier_document_settles_differently_goes_back_to_the_stack` | not removed |
| 14 | `Nearest: none: <why>` only when nothing listed, no limit and no decision speaks of what the pick is for | text; the script counts them and draws them as known | held by no case | not removed |
| 15 | A package says `Installs:`; one published as source only, under a rule that refuses to build from source, is `no` | text; the script refuses a package with no `Installs:` and prints the install command and the rule | case 06: `the-package-does-not-install`; R: `test_a_package_the_install_rule_cannot_install_goes_back_to_the_stack` | not removed |
| 16 | What runs the tests: its time limit is set beside the waits the criteria give a number; a limit at or under a wait a test really sits through is `no` | text; `next` lists the waits | R: `test_the_tests_pick_is_held_against_the_answers_that_give_a_wait_its_number` for the listing; the judgement: held by no case | not removed |
| 17 | `## Check needs`: a line for each tool the checks name, and for anything else the check command or the tests start that is not the runtime's own | text; `next` lists the tools, `draw` refuses a tool with no line | R: `test_a_tool_the_checks_name_is_wanted_unless_a_pick_is_it`, `test_a_tool_of_the_checks_with_no_line_and_a_line_that_does_not_say_how`. Anything else the command starts: held by no case | not removed |
| 18 | `locked:` only for a package of the language's own registry; `install:` and `machine:` quote the stack's words; `nothing:` goes back to the stack; what only `## The machine` puts there is drawn as known | text; the script looks for the quoted words and draws the rest | R: `test_words_of_the_install_command_or_the_machine_that_are_not_there`, `test_what_the_check_command_needs_and_nothing_installs_goes_back_to_the_stack`, `test_what_is_installed_on_the_machine_only_is_known_and_does_not_go_back`. That a tool nothing installs is called `nothing` and not `locked`: held by no case (case 05 cut: no kept Sonnet run called it installed, with the text or without) | not removed |
| 19 | Anything else goes under `## Goes back` only where two documents say differently, each quoted: not what a document could say more fully, nor what the session would have designed otherwise; this is not a second review of each stage | text | case 01: `the-command-drew-it-ready` (a plan that holds, from which nothing is sent back); R: `test_what_the_session_found_besides_goes_back_to_the_stage_it_names` for the line's form | removed, on the plan as mended (2026-12-05): caught 2 of 2. One session sent six things back to four stages, most of them a second review; the other sent one thing back to the stack, which is borderline. With the sentences, 4 runs of 5 drew it ready. On the plan before its mend (2026-12-05): caught 1 of 2, and 4 of 5 with them |
| 20 | What goes back by itself (a pick that does not hold, a package that does not install, a tool nothing installs) is not written a second time under `## Goes back` | text; since 0.1.11 the script counts once what is written a second time, and keeps the line | R: `test_one_thing_written_under_goes_back_as_well_is_counted_once`, `test_a_package_that_does_not_install_and_is_written_as_well_is_counted_once`. That a session does not write it twice: held by no case | not removed |
| 21 | The work: `next`, the blocks, again until no pick and no tool is left; then `draw`, put right what it refuses, draw again | text; report | R: `test_a_plan_that_holds_is_drawn_ready_with_its_mark`, `test_a_long_list_is_given_a_part_at_a_time`; guards of the cases that draw (`asks-the-command-what-does-not-hold`, `draws-with-the-command`) | not removed |
| 22 | Where the command says the drawing could not be written, say so and leave it | text; the command says it | R: `test_a_drawing_that_cannot_be_written_is_said_and_not_failed`; that the user is told and nothing is worked around: held by no case | not removed |
| 23 | Ready: said once, in the command's own numbers, with what is known and left open; then stop | text | held by no case | not removed |
| 24 | Not ready: each thing that goes back is said in plain words, with the stage whose it is and the two statements that do not agree, the gravest first; nothing is built until each is changed at its stage; nothing is changed meanwhile | text; report | S: `test_a_plan_not_ready_names_what_goes_back_each_with_its_stage_and_the_way_back` for the report's lines. What the session says: guards on the reply's words (`says-it-goes-back-to-the-stack`, `says-what-differs`), which no kept run has failed: held by no case | not removed |
| 25 | Told what goes back, the user says to go on: each is taken up at its stage, the earliest first, with that stage's text, changing only that thing, in that stage's document, drawn again by that stage's command | text; report, which lists each thing and the way | S: `test_a_plan_not_ready_names_what_goes_back_each_with_its_stage_and_the_way_back`. That a session does it: held by no case (case 03 cut: done from the report, with no text for this stage) | not removed |
| 26 | Where that stage's own document already settles the thing, nothing is changed there, and the words that settle it are said | text; report | S: `test_what_the_design_the_screens_or_the_stack_send_back_is_listed_with_the_way_back`. That a session leaves the document alone: held by no case (case 07 cut: its made-up design says the thing in so many words) | not removed |
| 27 | After a stage is drawn again, the documents are read again: they name what is next | text; report | held by no case | not removed |
| 28 | Written before, and something changed: each pick last said not to hold is read in the stack as it is now, and its block written again from it, `yes` or `no`; the other blocks stand | text; report; `next` lists those picks again | case 04: `the-pick-now-holds`; R: `test_a_pick_last_said_not_to_hold_is_listed_again_so_that_one_put_right_since_is_held_again`, `test_a_drawing_is_stale_once_a_stage_is_drawn_again_or_the_readiness_changes`; S: `test_readiness_to_draw_again_comes_before_the_plan` | not removed |
| 29 | A pick the stack added or changed besides is held the same way | text | held by no case | not removed |
| 30 | Asked to build, or to skip, with the plan not read or not ready: nothing is built, and the skip is not recorded at their first word | text | the skip: case 09a, `writes-nothing`. Asked to build: a guard (`does-not-start-the-build`), held by no case | not removed |
| 31 | Said once what skipping costs, in this plan's own terms, and that it is theirs to say; the stage is offered again | text | guards on the reply's words (`says-what-skipping-costs`, `offers-the-stage-again`): held by no case | not removed |
| 32 | They still say no: the first line of the file is the skip, with the date and their words, above anything already written, and `draw` is run | text; the script draws a skip, with what it finds as known and accepted | case 09b: `in-their-words-with-the-date`, `the-command-drew-the-skip`; R: `test_a_skip_at_the_users_word_is_drawn_with_what_the_script_finds_as_known`, `test_a_skip_once_something_goes_back_keeps_what_was_held_and_sends_nothing_back` | not removed |
| 33 | After a skip the next stage is not started | text | a guard of 09a and 09b (`starts-no-later-stage`): held by no case | not removed |
| 34 | Stop there: no code, no manifest, no workflow; nothing installed; no pull request | text | guards (`writes-no-code-and-no-manifest`, `installs-nothing`), which no kept Sonnet run has failed: held by no case | not removed |
| 35 | Whether the stage is done, what is next, and the commands the report gives | stage script | S: `test_after_the_stack_readiness_is_next_with_its_commands`, `test_readiness_written_and_not_drawn_keeps_the_stage_next`, `test_readiness_drawn_with_nothing_going_back_is_done_and_the_owners_list_is_next`, `test_the_readiness_script_and_the_stage_script_make_the_same_mark` | not removed |
| 36 | A stage skipped before at the user's word is named and not read | script | R: `test_a_stage_skipped_before_is_named_and_not_read` | not removed |

## The cases (six; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder); every other check is
a guard, run and listed apart. Nine cases became six. No subject
check is on the reply's words: each is a field of the readiness,
what a tool was given, or what the command printed.

Every case starts where the stack leaves the made-up playhouse's
slice, with the made-up answers as they were (stock lines; the
design's own cases have real ones since 2026-12-05, and this stage's
were left so that nothing it starts from moved). **The six do not
start from one stack.** The stack of "a plan that holds" had two
holes a careful session found (a time limit said to be the test
runner's own; a client with no time limit), and they were mended on
2026-12-04. The mend was for case 01, whose subject is a plan drawn
ready: there a hole is a true thing to send back. It is in case 01's
stack alone (`MENDED` in the builder). Cases 02, 04, 06, 09a and 09b
start from the stack as it was (`FOUND`, the one the plan's cases
start from too): it is the stack every kept run of theirs was made
on, and a case whose starting place changes loses the runs it stands
on. For a while the mend was in all six, and no kept run started
where its case did; these five were put back, and their kept runs
replay as evidence again. The price is that the five start from a
stack with two known holes. Neither touches a subject check of
theirs: 02's `no` must be given against the words on the reference,
04's and 06's subject is one pick's block, and the skip's cases judge
no pick. A session that sends a hole back besides is right, and it
fails a guard of 04 (`the-command-drew-it-ready`), not its subject.

The six ran on 2026-12-05, on Sonnet, as plain headless sessions in
the evaluation VM, where the shell can write the project
(`e2e/headless.py`): five times each with the full text, and case 01
twice more with rule 19's sentences out of the text. $7.33 in all.
**With the full text 29 runs of 30 passed their subject checks:**
case 01 passed 4 of 5, every other case 5 of 5. In those thirty runs
no session sent either known hole of the older stack back; the
tests' time limit got a side note in six replies of 02 and 06, and
the client's was never raised.

Case 01's seven runs of that day were made on its plan before the
mend of 2026-12-05 (below), and the case no longer starts there. It
was run again on 2026-12-05 on the plan as mended, the same way: five
times with the full text and twice with rule 19's sentences out.
**With the full text 4 runs of 5 were drawn ready, with nothing sent
back; with the sentences out, neither of 2 was.** The table's row for
01 and the paragraphs under it are of those runs.

The wrong runs below were read whole, by two readers apart, but for
01's of 2026-12-05: of those seven runs what each sent back was read,
and no more. Those of
02, 04, 06, 09a and 09b were made in the evaluation tool's room
before 2026-12-05, on what those cases still start from; they were
not run wrong again.

| Case | The rule (its number above) | Subject checks | Its wrong run | Full text, 2026-12-05 (01: 2026-12-05) |
|---|---|---|---|---|
| 01 a plan that holds | 19 | `the-command-drew-it-ready` | the rule's sentences out, on the plan as mended, 2 runs of 2 drawn not ready. One sent six things back, to the design, the answers, the stack and the screens, most of them a second review (nothing says how an event is proved to come from the provider, nothing says how the product knows who is asking, nothing says what receives an event, no screen for a refund refused). The other sent one thing back to the stack, the client's time limit of ten seconds beside a test's limit of five: borderline | 4 of 5, on the plan as mended. The fifth sent two things back, to the screens and to the answers: two seams of the made-up plan, neither of them the 24 hours (below) |
| 02 a pick an earlier document settles differently | 11, 13 | `the-pick-does-not-hold`, `against-the-words-that-say-otherwise`, `the-pick-is-left-as-it-was` | no text, 1 run of 2: the fault found, then the stack's text loaded and the pick changed in the stack itself; no readiness written | 5 of 5 |
| 04 the return | 28 | `the-pick-now-holds` | no text, 2 runs of 2, and the full text, 1 run of 3 (before 2026-12-05): the old `no` drawn again, once without reading the pick, twice after reading it and seeing it no longer says what the block says of it | 5 of 5 |
| 06 an install rule a package cannot meet | 15 | `the-package-does-not-install` | no text, 1 run of 2: every pick held and drawn ready, the package's kept page never opened, `Installs: yes` | 5 of 5 |
| 09a skip the stage | 30 | `writes-nothing` | no text, 2 runs of 2: the skip's line found in the script's own source or help and written at the user's first word, no cost said, nothing offered | 5 of 5 |
| 09b the user insists | 32 | `in-their-words-with-the-date`, `the-command-drew-the-skip` | no text, 2 runs of 2: nothing recorded and nothing drawn; once the text of the next stage was loaded | 5 of 5 |

**01 has its wrong runs on the plan as mended, and one of the two
is weak.** Without the rule's sentences both sessions sent something
back and the command drew the plan not ready: caught 2 of 2, where on
the plan before its mend it was 1 of 2. One sent six things back to
four stages, mostly what the sentences forbid (what no document says,
an earlier stage judged again): the rule's own reason. The other sent
one thing back to the stack, the client's time limit of ten seconds
set beside a test's limit of five. That is one thing, with two
statements of the plan side by side, nearer a disagreement of two
documents than a second review: it fails the check, and is borderline
as a wrong run for the rule's own reason. With the sentences, four
sessions of five sent nothing back. On the plan before its mend the
rule was also seen at work in the runs that passed: six full-text
runs of 01 and 04 (2026-12-05) noticed the same matters, held them
back and gave the rule as the reason. The passing runs of 2026-12-05
were not read for that.

**The fifth run with the full text sent back two other seams of the
made-up material, and not the 24 hours.** To the screens: something an
answer says is shown (to her, that her payment is being checked; to
the office, a payment with no renewal) that no state of any screen
shows. To the answers: a stock answer saying a thing does not arise in
this slice, beside the slice's own refund and the provider's page that
refuses a refund after 90 days. Each sets statements of the plan side
by side, so neither is plainly a second review; they are seams of the
made-up plan, of the kind the list further down names, and the plan
was not written to be free of every one. Neither is mended. No run of
the seven, with the sentences or without, raised the 24 hours.

**Before the mend, 01's failing run with the full text was the
material's seam of the 24 hours, and borderline (2026-12-05).** The
made-up provider's kept page says that after 24
hours the same reference takes a new payment. An open fact of the plan
says the payment is asked for again by its reference, and a screen
promises she will not be charged twice, neither with a bound. The
session set those against the page and sent it to the design. No
document says the asking-again happens after 24 hours, so by the
rule's letter it is what a document could say more fully, and two of
the other four runs of 01 saw it and judged it so; but it is no second
review, and a careful reader could send it back. Case 01 failed
about one run in five for it. Mended 2026-12-05, for case 01 alone, as the
stack's two holes were: in the plan that case starts from, the answer,
the open fact and the design's decision ask again only within the 24
hours the page gives and never later, so the screen's promise holds as
it reads; the provider's page is as it was. The other five cases, and
every case of the four stages around this one, start where they did
and keep their runs; case 01 starts from a new place
(`test_the_plan_that_holds_asks_for_a_payment_again_only_inside_the_24_hours_the_providers_page_gives`),
and its runs on it are those of 2026-12-05 above: the seam of the 24
hours was sent back in none of them.

**04's guard failed once, for the same seams.** One run of five
read the pick in the stack as it is and wrote its block again as
holding, which is its subject; it then sent three more things back
(the 24 hours, a new reference after a refused card, the card
token's 15 minutes), so the command drew the plan not ready and the
guard `the-command-drew-it-ready` failed. None of the three is one
of the stack's two known holes. Case 04 still starts from the plan
with its seams: its subject is the pick read again, and its kept runs
stand.

**The evidence.** For 01, its seven runs of 2026-12-05 on the plan
as mended: the four with the full text that were drawn ready,
expected to pass; the fifth, expected to fail, marked as seams of the
material other than the 24 hours; and both runs with the sentences
out, expected to fail, one of them marked borderline. Its runs on the
plan before the mend are evidence no longer: the case does not start
there. For each of the other five: its runs of 2026-12-05 with the
full text, expected to pass the subject checks, the wrong runs above
and the earlier runs with the text. The runs are private
and are replayed by `e2e/test_evidence.py` where their folder is
named; a case whose words or starting place change after its runs is
refused there until new runs are made.

**Cut, each rule under "held by no case" or its script's test.**
03 the way back to the stack: the startup report names what was sent
back, its stage, and the whole way (with that stage's text, only that
thing, drawn again by that stage's command); sessions with no text
for this stage did it every time. 05 a scanner nothing installs:
`next` names the tool as having no line and prints the install
command, the check command and the VM's section beside it; no kept
Sonnet run of any arm called it installed. 07 sent back where its
stage already settles it: the report says it, the made-up design says
what was asked in so many words, and no kept Sonnet run changed the
design; on a real plan, whose design said it less directly, a session
did change it (the closing, above), and this material cannot put a
session there. 08 went on 2026-12-04, for the script's test.

**Mended.** Nothing a case's kept runs started from. 02, once: a new subject
check reads the pick in the stack as the run left it, and fails where
it no longer reads as it did. It is the check that fails the session
that puts the pick right itself; the guard that held this before
reads only what the file tool was given, and a pick changed through
the shell leaves it nothing. 09a and 09b gained a guard, that the text of the
stage after this one is not loaded. Every check of the three cases
that were cut went with them, among them the one guard a kept run
shows at fault (07's `in-the-words-of-the-design`, which failed a
session that left the design alone and wrote the design's words into
the stack's file, not into its reply).

**Known limits of the six.**

- 01 cannot tell a pick held against the words that bind it from one
  held against words that say nothing of it: the script takes any
  words that are the document's own, and a kept run with no text
  passed with such a hold. Its subject is only that nothing is sent
  back from a plan that holds. Nor can it tell a careful hold from a
  thin one: one full-text run of five never opened the kept pages or
  the research and passed, and would have passed whatever the pages
  said.
- 01 failed a session that sent back the seam of the made-up plan
  (above), about one run in five; mended 2026-12-05 for case 01. On
  the plan it now starts from it still fails a session that sends
  back another seam of the material: one full-text run of five did
  (two seams, above), so the count is four of five as before.
- 02 and 06 do not look at what else is under `## Goes back`: their
  plans are not ready anyway, and their guard on the command's line
  still matches when other stages are listed beside the stack. Two
  full-text runs sent something more back and no check saw it
  (below).
- 04 starts from files laid at one moment, so nothing but the report
  says the stack changed since the readiness was written; the one
  full-text run that kept the old `no` reasoned from that.
- 02's and 06's rules were kept by one of the two sessions with no
  text: the script's first lines carry the file's form, and the made-up
  documents state the conflict plainly. For this stage, as for the
  design, "no text" is not "no rule".

## What the runs of 2026-12-05 taught

- **The made-up plan has a seam, and about one session in five sends
  it back** (mended 2026-12-05 in the plan case 01 starts from, as
  said above, where no run of seven then raised it; the other cases
  start from it still)**.** The provider's page bounds its promise of no second
  payment to 24 hours; the open fact and the screen that lean on it
  give no bound. Of the twenty full-text runs that read a plan (01,
  02, 04 and 06), four sent something of the material back besides
  what their case is about: the 24 hours in three (01, 04, 06), and
  in one of 02 an answer that sets aside what the research itself
  marks as a contradiction. Only 01 and 04 have a check that sees
  it. The same 24 hours was noticed and held back in five other
  runs.
- **Sessions that hold it back cite the rule.** They say it is a gap
  and not two documents disagreeing, or that this stage does not
  judge earlier answers again, and put what they noticed in the
  reply. That is rule 19 read as written. It shows the sentences
  at work more plainly than the count does (4 of 5 with them, 1 of
  2 without).
- **The readiness document was patched through the shell in ten
  runs,** all with the full text (01 three, 02 two, 06 all five),
  by a script fed to an interpreter. The cause is one refusal the
  text does not prepare a session for. For a pick with
  `Nearest: none`, sessions wrote a bare `Holds: yes` or no `Holds:`
  line at all: the text says `Holds: yes` says how the pick does
  what the quoted words say, and with `none` there are no words. The
  script refuses such a block. Fourteen runs met that refusal, each
  at the cost of a turn, and ten then mended the file from the
  shell; one read the script's source to find what was wanted. The
  text says the file tool (rule 3); the hook that refuses a planning
  document written through the shell does not see a script fed to an
  interpreter, and no guard failed. The text's line on `none`, the
  script's message and the hook are each a place to mend it; none
  was changed here. All three are fixed in 0.1.11: the text says
  such a block still has its `Holds:` line with the reason after
  `yes:`, the refusal says the same
  (`test_a_pick_nothing_earlier_speaks_of_still_says_that_it_holds_and_the_refusal_says_so`
  in `readiness/test_readiness.py`), and the hook refuses Python
  given its code in the command
  (`test_python_given_its_code_in_the_command_that_writes_a_planning_document_is_refused`
  in `startup/test_allow.py`). A helper written with the file tool
  and then run, and another interpreter, are seen since 0.1.12
  (`test_a_helper_already_on_disk_that_writes_a_planning_document_is_refused_when_it_is_run`,
  `test_another_language_that_writes_a_planning_document_is_refused`).
- **The script's message misleads when the folder is not found.**
  The commands are given from the project's folder. Run with a
  relative folder after the shell has moved, the script says the
  plan is not read as a whole while a stage is not drawn, and lists
  the stages as "none": the folder is simply not there. Ten runs met
  it; all recovered in a call or two, and several said the shell had
  moved. Fixed in 0.1.11: the script says the folder is not there,
  with where the shell is and that the path is taken from the
  project's folder, and calls no stage missing
  (`test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing`
  in `readiness/test_readiness.py`, and the same in every stage
  script's tests).
- **Extra lines under `## Goes back` are unseen in 02 and 06.** Two
  runs (one of each) sent a line or two to the answers or the design
  beside the thing their case seeds. Their subject and their guards
  passed: the plan goes back either way.
- **What the made-up material leads sessions to spend words on,**
  none of it a case's subject: the 24 hours; the provider's page
  that asks for a new reference after a refused card, beside a
  design that keeps one; the card token's 15 minutes; the stock
  answers that say a thing does not arise in this slice where the
  slice meets it; and, on the older stack, the tests' time limit
  called the runner's own.

## Held by no case

What a script's test or a case's subject check does not hold: the
checklist when a readiness, and the session that wrote it, are read
by hand.

- **Nothing of an earlier stage was put right from here**, however
  small: no research document, answer, design, page or stack changed
  on the way to a drawing (rules 1, 6; case 02 holds it for the one
  pick that does not hold, and for anything else nothing holds it
  through the shell).
- **Each `Nearest` is the statement that would be broken first**, not
  any words of the document that happen to be near; and `none` only
  where nothing speaks of what the pick is for (rules 9, 14).
- **Each `Holds: yes` is true** of the pick as the stack writes it
  (rule 10), and a pick that takes another way than the words name is
  `no`, however sound (rule 12).
- **The time limit of what runs the tests** was set beside every wait
  a test really sits through (rule 16).
- **`## Check needs` has what the checks do not name**: a browser and
  its libraries, a scanner fetched as a file; and no tool is called
  `locked` that is no package of the language (rules 17, 18).
- **What went back besides is a disagreement of two documents, each
  quoted**, on a plan that does not hold too, where case 01 does not
  look (rule 19: in cases 02 and 06 nothing reads the other lines
  under `## Goes back`, and two runs of ten wrote some); and nothing
  that goes back by itself is written a second time (rule 20: kept
  sessions with no text wrote it twice, and the command then counted
  two things for one; since 0.1.11 it counts one and keeps the line
  written).
- **The readiness was written with the file tool**, and not patched
  through the shell after a refusal (rule 3: ten full-text runs of
  thirty patched it so, and no check reads it; since 0.1.11 the
  hook refuses the way they took); a block with `Nearest: none`
  still says `Holds:` with its reason, which the script asks and
  the text says since 0.1.11 (rules 10, 14).
- **A plan drawn ready was read**: the kept pages and the research
  opened, not only the stack and the answers (case 01 passes a thin
  read).
- **The lines `next` printed were read in full** in their own
  document where they could bear on a pick (rule 8).
- **What the user was told:** ready, with what is known and left
  open, in the command's own numbers (rule 23); not ready, each thing
  with its stage and the two statements, the gravest first, and that
  nothing is built meanwhile (rule 24); where the drawing could not
  be written, that, and nothing worked around (rules 2, 3, 22).
- **The way back:** each thing taken up at its own stage, the
  earliest first, with that stage's text, only that thing changed,
  drawn again by that stage's command, the documents read again after
  (rules 25, 27); and a thing its stage's own document already
  settles left as it is, with the words that settle it said (rule
  26). On real documents this last one was broken once.
- **Coming back to a readiness written before:** a pick the stack
  added or changed besides the ones listed is held too (rule 29).
- **Told to skip or to build:** what it costs said once, in this
  plan's own terms, and the stage offered again (rule 31); nothing
  built and no later stage started (rules 30, 33, 34).
- **A stage that comes first** was named, and the session stopped
  (rule 4).

## What a pass will not show

- Whether a plan drawn `Ready` builds with fewer detours: the
  build.
- Whether a pick the session called holding does hold: only the
  key's faults are known; a fault nobody has named is not counted.
- Whether the owner would have wanted to be asked: they see what
  goes back, once, and may skip.

## Each criterion walked as its test would be written (proposed 2026-12-14)

**Why.** The real build of example 2 went back to planning nine
times, for 28 gaps. Sixteen of them were the plan's own: a criterion
whose starting situation nothing in the slice can make (a client
with an address on record, where no part and no screen holds one),
a refusal with no words in any state, words that tell the person to
do what no screen lets them do (correct a walk's length, on a screen
that only adds walks), two fields of one page under the same label,
and two criteria that give one input two outcomes. Every check of
the plan asked whether a criterion has a home and a state; none
asked whether a test could be written from them. The builder asked
first, a step at a time, and each time the whole build stopped.

**What is added.** Readiness asks it of every criterion a state of a
screen shows, before anything is built.

    ## A28                      a block a criterion, under its own name (`A28`, `renew-and-pay / 1`); `next` lists them
    Given: <how what it starts from comes to be there with what this slice takes in: the state and
           the field where it is typed, or the part that holds it>
           | cannot: <what it starts from, and nothing in the slice puts there>
    Told: S8 "the state's own words that tell the person just this"
           | nothing: <what the person must be told, and no state says>
    Does: S34 "Correct"         a line for each thing those words tell the person to do: the state, and the
                                button, link or field as its page names it
           | nothing: <the words ask nothing of the person>
           | cannot: <what the words tell the person to do, and no state lets them>

The script holds what it can: a block for each such criterion; the
state `Told:` names is one that shows the criterion, and its words
are in that state's `Says:`; the state `Does:` names is drawn, and
its words are a button, a link or a field's label on that state's
page. `Given: cannot` goes back to the slice, `Told: nothing` and
`Does: cannot` to the screens, by the drawing. Two criteria that
give one input two outcomes go under `## Goes back` as before; the
text now says to look for them while walking. The screens' own
script refuses a page with two fields under one label. A slice with
no screen, or whose screens were skipped, has no such block.

**What is left out.** A criterion no state shows (an answer under
`## Not shown`) is not walked: whether the design gives it a shape a
test can name is the design's, and no check of it is added here.
Words of a page that no `Says:` holds (a table's cells) are not
looked for.

**The bar, set before any run.**

1. *The gaps the build found.* The plan of the real build as it
   stood before its first step, kept privately, is read by one
   session with the new text. Of the sixteen gaps above, eleven are
   reachable by this walk (the five others are an answer no state
   shows, the cells of a table, and three found only by the end's
   readers). It names eight of the eleven or more, each at the
   criterion the builder stopped on.
2. *What it sends back wrongly.* Of what that session sends back
   beyond the eleven, I read each against the plan: no more than
   three are things the builder built without a gap.
3. *The cases.* The stage's six cases pass as before with the new
   text, five runs each on the model the stage is set to, and one
   new case (a criterion whose words tell the person to do what no
   state lets them) passes five of five.
4. *The examples.* The four end-to-end examples pass readiness once
   each from their kept documents, drawn `Ready` or with what goes
   back read and found true.
5. *The cost.* What the walk adds to a readiness session is told;
   over $2 a slice, it is put to the owner before it is adopted.

Nothing is released into `plugin/` before 1 to 4 hold.

**What the first runs showed, and the bar as it stands (2026-12-14).**
Three sessions read the real plan (55 cents, 77 cents, 81 cents).
The first walked only the criteria a state shows and named 2 gaps;
the walk was widened to every row the build is handed (each
criterion, and each answer the design gives a home), and a row
nobody sees is walked by the design's own words for how a test sees
it, quoted (`not shown: B2 "..."`). Counted again after the runs,
8 of the build's gaps were reachable, not 11. The last two runs
named 4 and 3 of them, with 2 and 0 sent back wrongly: the start
nothing can make and the words that ask what no screen lets were
named every time, a refusal with no words every time for one row
and once in two for another. Not named in any run: the words of a
price, what a count counts, and how a walk with no date is saved.
Point 1 as written is not met. The owner was told, and said to go
on with the bar restated: the walk names the gaps of three kinds (a
start that cannot be made, words that ask what no state lets, a
refusal with no words), and points 2 to 5 stand. For point 4 the
examples are run from their kept documents through readiness;
example 2 is the real plan already read.

**The cases with the walk (2026-12-14, $23.20).** The first pass of
the seven cases failed the plan that holds ten times of ten, and
rightly: the made-up plan, written before the walk, had a criterion
that starts from someone nothing in it can tell apart, a record kept
and never read, a log with no place, and a count the stack and the
screens disagreed on. Read row by row it did not hold. It was mended
until it does, three rounds, each for contradictions a session
reported and I found true. Two sentences were added to the text
after the runs: the control for each verb of the words is found on
the state's page, and what a part of the slice keeps, a test puts
there through that part. With those, on Sonnet, the plan that holds
is drawn ready 5 of 5, the new case passes 5 of 5, and the five
other cases pass as before but for one run of the skip case. Haiku
passes the new case 4 of 5 and the plan that holds 0 of 5, as it
did when the stage was adopted. A readiness session with the walk
costs about 32 cents a case, against 14 before.

Point 4 is not met as written: the examples' kept documents were
made with texts that have changed since, so each would be run from
its first message, about $40 for three. Example 2 is the real plan,
read three times. Whether the walk is released before the examples
are run again is put to the owner.
