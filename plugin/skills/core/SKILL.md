---
name: core
description: Name the rules that make the chosen slice right or wrong, work each on the owner's real data, test each for one reading, collect the owner's tie-breakers, and show them a prototype of the core flow to click. Use when the startup report names "core" as the next stage, and when the user answers anything this stage asked.
---

# The core

The slice is cut and what it needs from outside is read. Before any
question is drawn, this stage settles what the slice must get right,
and shows the owner the flow. Every later stage spends its depth
here and plans the rest lightly.

You write `core.md` in the slice's folder, and the prototype's pages
in the folder the report names. The report's `draw` command checks
the document and draws it. Read first: "How we plan", the chosen
slice, the requirements it serves, the approach and the research.

## The core rules

A rule is core where, if it were wrong, the person would get a wrong
result from the very thing the slice is for. A rule that only makes
an edge rougher is not core. There is no number to reach, but where
most of the slice seems core the test is being applied too loosely.

Each rule is a block:

```
## R1: <the rule, in one sentence a builder could build from>
Wrong result: <what the person would get if it were wrong>
From: <the criterion or requirement it serves, by its name>
Worked: <what kind of row of the owner's data it was tried on, and what came out>
Again: <what the person gets when the rule meets the same thing a second time>
Read as: one reading
```

- **Worked.** Where the owner has real data for the rule, try the
  rule on it now: read the file where it is, apply the rule by hand
  or with a throwaway command that writes nothing into the project,
  and look at what comes out. What the data shows that the rule did
  not expect changes the rule's sentence, or becomes a rule of its
  own. Write what kind of row was tried and what came out, never a
  real value. Where there is no data: `No data: <why>`, and nothing
  is made up to stand for it.
- **Again.** Work the rule a second time: the same thing comes
  again, or has changed since. `draw` names the cases. What comes
  out wrong changes the sentence or becomes a rule of its own.
  Where nothing reaches the rule twice: `Again: once only: <why>`.
- **Read as.** Read the rule as someone who has seen nothing else
  would. Where they could build a second thing from the same
  sentence, write it (`Read as: <the second reading>`), choose, and
  rewrite the sentence until only one is left; then it is `one
  reading`. Where the choice is the owner's (the two readings give
  the person different results and no document says which), ask
  them, that one thing.

## Tie-breakers

Ask the owner once, in one message: when things in this slice pull
apart, what wins? Offer two or three pairs that this slice really
has (exact against fast, showing less against showing something
doubtful, their words against the source's), drawn from the rules
above, and take their answer in their words:

```
## Tie-breakers
- <a sentence> (the user, 2026-01-31: "<their words>")
```

Two to five sentences. They are what a builder answers an edge from,
so that nobody asks about each edge now.

## The prototype

Draw the core flow as plain pages a person can click through: one
page for each step of what the slice lets a person do, linked to the
next by ordinary links, with an example's words. No styling beyond
what makes it readable at a phone's width, no script, no state that
is not on the core flow. It is not the design: the screens are drawn
later, from this.

Show it with the report's `show` command and give the owner the
link. Ask one thing: is this the flow? What they change, change in
the pages and in the rules. Record their look:

```
## Prototype
- 01-start.html
- 02-result.html
Seen: (the user, 2026-01-31: "<their words, naming what they looked at>")
```

A record that the owner looked is their own dated words. Your own
look is no record, and neither are words that name nothing.

## Then

Run `draw`. Put right what it names and draw again. Say in two or
three sentences what the core is and what the owner settled, and
stop: the report names the next stage.
