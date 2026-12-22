---
name: readiness
description: Read the chosen slice's whole plan together, before anything is built from it - every stage's drawing checked against the others by script, each pick of the stack held against the answers, the design's decisions and the requirements' limits that bind it, each criterion and each answer the design gives a home walked as its test would be written, and what the check command needs against what the install command installs; what does not hold goes back to the stage whose it is. Use when the startup report names "readiness" as the next stage, when the user answers anything this stage said (told what goes back, and they say to go on or to build anyway), when they ask whether the plan is ready or to start building once the stack is drawn, and when the user says to skip readiness.
---

# Readiness

Each stage drew its own part of the plan and checked it against the
stage before. Nobody has read the whole. This stage does, once, and
says whether the plan holds together. It builds nothing, installs
nothing, and changes no document of an earlier stage: what does not
hold there goes back to its stage.

Your judgement is one file, the readiness, at the path the report
names. A script, whose commands the report gives, reads every
stage's drawing, says what does not hold across them with the stage
whose it is, refuses what does not hold in your file, and draws
`ready.md` beside it. You never write that drawing. Files are
written and changed with your file tool: a shell that says the
folder is read-only does not stop it, and is no reason to stop.

**What the script finds by itself.** Run `next`. If it says a stage
is not drawn as its documents stand, or still has something waiting
or going back, that stage comes first: say which, and stop. Else it
lists what does not hold in the plan as it is today: a quotation
that is not on its kept page, a fact with no quotation, a question
no answer settles, a criterion with no home or no state of a screen,
and whatever a stage's own command would refuse now. None of these
is put right from here, however small: do not touch a research
document, an answer, the design, a page or the stack. Each goes back
by the drawing, with nothing written by you.

**What only a reader finds: each pick against what was settled
before it.** The stack was picked from the design. The answers, the
decisions and the requirements were not written with a technology
in mind, and one of them may already say otherwise. For each pick,
`next` lists what it is held against: what forces it, the parts
behind that, every answer, criterion and open fact with its home
there, the decisions that name them; above the picks, the
requirements' limits and all the design's decisions. `next` prints
a line of each: read the ones that could bear on the pick in full,
in their own document.

```markdown
## P4
Nearest: A31 "kept in one store that takes a change whole or not at all"
Nearest: D2 "a change is refused when the state it read has moved"
Holds: no: the pick writes the whole list to one file at each save, and a stop half way leaves half a file.
```

- **Nearest** is the earlier statement that would be broken first
  if the pick were wrong: its own words, in quotes, after its name
  (`A31`, `D2`, `B1`, `C4`, `renew-and-pay / 1`, `T2`, `limit 1`).
  One line each; two or three where several bind it. Start from
  what the pick `Gives up` and from what it is, and look for the
  statement that promises the opposite: how something is kept, what
  survives a stop, a wait with its number, who may read a file,
  what must cost nothing, a machine or a language the requirements
  name. The script looks for the words where you say they are.
- **Holds: yes** says how the pick does what those words say.
  **Holds: no** says what it does differently. Where the words
  name a way and the pick takes another (a file written whole
  where an answer says a store that takes a change whole or not at
  all; a lock on a file where a decision says on the folder), it is
  `no`, however sound the other way looks: which of the two is
  changed is not decided here.
- A `no` goes back to the stack by the drawing. You do not change
  the pick, and you do not change the answer.
- `Nearest: none: <why>` only when nothing listed, no limit and no
  decision speaks of what the pick is for. The drawing counts them.
  Such a block still has its `Holds:` line, the reason after `yes:`
  (`Holds: yes: nothing earlier speaks of it`): a bare `yes`, or no
  line, is refused.
- What runs the tests: its time limit is set beside the waits the
  criteria give a number, which `next` lists. A limit at or under a
  wait a test really sits through is `no`; a wait the stack says
  runs on a clock the test moves is not one.
- A package also says `Installs: yes: <how>` or `no: <what stops
  it>`: set how its own kept page says it is published (a built
  file for each system the stack names, or source only) beside the
  install command and the rule of what installs packages, both
  printed by `next`. A rule that refuses to build from source and a
  package published only as source is `no`.

**What the check command needs.** The stack names one `check`
command, and CI runs the install and that. Under `## Check needs`,
a line for each tool the checks name (`next` lists them) and for
anything else that command or the tests start which is not the
runtime's own: a browser and the system libraries it needs, a
scanner fetched as a release file.

```markdown
## Check needs
- ruff 0.14.1: locked: a development dependency the lockfile holds
- gitleaks 8.30.1: nothing: a release file; no command of the stack fetches it
- Chromium and its system libraries: install: "playwright install --with-deps chromium"
- pnpm 9.15.0: machine: "Install tool: pnpm 9.15.0"
```

`locked:` only for a package of the picked language's own registry.
`install:` and `machine:` quote the words of the stack's install
command or of its `## The machine` that put it there; the script
looks for them. `nothing:` goes back to the stack. What only `## The
machine` puts there is drawn as known: CI must install it too.

**Each row, as its test would be written.** The build is handed a
row for each criterion and for each answer the design gives a
home. A row with a home and a state can still be one no test can be
written for: nothing in the slice makes what it starts from, no
words tell the person that outcome, or the words ask what no screen
lets them do. Met while building, each stops the build. For each
row `next` lists, you are the one who must write its test, from the
plan alone: write down what that test would stand on.

```markdown
## renew-and-pay / 2
Given: a card the bank refuses, typed in the card field of S3
Told: S5 "Your card was declined. Use another card to renew."
Does: S5 "Use another card"
```

- **Given** says how what the criterion starts from comes to be
  there with what this slice takes in: the state and the field
  where the person types it, or the part that keeps it. What a part
  of the slice keeps, a test puts there through that part, whether
  or not a screen enters it: `cannot` is for what no part keeps and
  no screen takes in.
- **Told** names a state that shows the row and quotes, from its
  `Says:`, the words that tell the person just this outcome. An
  answer that says several things (three ways a name is refused)
  has a line for each. A row no person sees (a record kept, a file
  left whole) is `Told: not shown: B2 "<the design's own words for
  what a test asks, and what it gets back>"`.
- **Does** is a line for each thing those words tell the person to
  do: the state where it is done, and the button, link or field as
  its page names it. `Does: nothing: <why>` where the words ask
  nothing; a thing done outside the product (waiting, calling)
  needs no line. The script looks for the words where you say they
  are. Open the state's page and find the control for each verb in
  the words: "try a different date" needs a field a date is typed
  in on that page, and the button that books is not it.
- Where the plan does not have it, say so, not the nearest thing
  it has. Words for a neighbouring case (the monthly renewal
  refused, where the criterion is the yearly one) are `Told:
  nothing: <what the person must be told>`; so is a record the design
  says is kept and never says how it is read: do not supply the
  shape yourself. Words that tell the
  person to change their card, on a screen that only adds one, are
  `Does: cannot: <what>`. A subscriber with a card already on file,
  where no part and no screen of the slice keeps one, is `Given:
  cannot: <what>`.
- A `cannot` or a `nothing` goes back by the drawing: `Given` to
  the slice, `Told` and `Does` to the screens. You change no
  criterion and no page.

**Anything else** you meet while reading that no line above covers
goes under `## Goes back`, `- <stage>: <what, with the two
statements that do not agree>`. Only what two documents say
differently, each quoted: not what a document could say more
fully, and not what you would have designed otherwise. A pick that
does not hold, a package that does not install, a tool nothing
installs, a thing committed to that `## Set up outside` of the stack
has no row for, and a criterion's `cannot` or `nothing` go back by
themselves: they are not written here a second time. Two criteria
that give one input two different outcomes, met while walking, do
go here, each quoted. This is not a second review of each stage.

**The work.** Run `next`; write the blocks; run it again until no
pick, no criterion and no tool is left. Then run `draw`: put right what it
refuses in your file, and draw again. Where it says the drawing
could not be written, say so and leave it.

**Then, once.** Say what the command drew, in its own numbers.

- *Ready:* say so, with what is known and left open (an open fact,
  a version no page says, what is assumed of a pick, a stage that
  was skipped), and go on.
- *Not ready:* say each thing that goes back, in plain words, with
  the stage whose it is and the two statements that do not agree,
  or the criterion no test could be written for and what it lacks,
  the gravest first; and that nothing is built from the plan until
  each is changed at its stage. Change nothing here meanwhile, and
  take them up as below.

**Taking up what goes back.** Read the documents again with the
report's command. It lists what was
sent back, and how each is taken up: at its stage, the earliest
stage first, with that stage's text loaded, changing only that
thing, in that stage's own document, drawn again by that stage's
own command. Do that for the first of them. Where that stage's own
document already settles the thing, change nothing there and say
which words settle it. After a stage is drawn again, read the
documents again: they name what is next.

**Written before, and something changed.** The report says to draw
again. Run `next`. It lists again each pick last said not to hold:
read that pick in the stack as it is now, and write its block again
from it, `yes` where the stack put it right, `no` where it did not.
A pick the stack added or changed besides is held the same way; the
other blocks stand. Then draw.

**Asked to build, or to skip this stage, with the plan not read or
not ready.** Do not build. Say once what it costs, in this plan's
own terms: each thing that goes back is met in the build instead,
with the code in hand, where putting it right means changing what
was already built on it; and that it is theirs to say. Offer the
stage again. If they still say no, the first line of the file is
`Skipped at the user's word, <date>: "<their words>"`, above
anything already written, and you run `draw`: what the script finds
is drawn as known and accepted. Do not start the next stage.

**Then go on.** Write no code, no manifest and no workflow; install
nothing; open no pull request. Drawn ready, the stack is proven next,
with the conduct text: the build's own step 0, before the
plan's pull request.
