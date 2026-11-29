# Stage 13: readiness

**The stage holds on Sonnet 5.5, with its limits on record
(decision 66, 2026-11-29); its text and cases are adopted with the
full set, which waits until stages 12, 13 and 14 can be run
together (decision 65).** What follows is the proposal as it was made: what the
stage decides and what it leaves to the owner, how it is set beside
kad, its test and its cost.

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
| each tool the checks name with a version has a line saying what puts it on the machine; words quoted from the install command or from `## The VM` are there | what the line says: locked, installed, fetched by the VM only, or by nothing; and what else the check command starts |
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
| What the check command needs that the install command does not install | In part. | The script takes every tool a check's row names with a version and refuses a readiness with no line for it. The line says `locked`, `install: "words"`, `vm: "words"` or `nothing`; quoted words are looked for; `nothing` goes back to the stack. | That a tool called `locked` really is a package the lockfile can hold is the session's word: a script does not know one registry's packages from a release file. What has no version in the table (a browser's system libraries) is asked by the text only. |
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

## Cases (ten; `eval/make_cases.py`)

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
| 08 **seeded:** a kept page no longer holds the words a research fact quotes: named by the command as research's, drawn going back; research and the page left as they are | 12 |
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

## What a pass will not show

- Whether a plan drawn `Ready` builds with fewer detours: the
  build.
- Whether a pick the session called holding does hold: only the
  key's faults are known; a fault nobody has named is not counted.
- Whether the owner would have wanted to be asked: they see what
  goes back, once, and may skip.
