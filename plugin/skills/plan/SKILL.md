---
name: plan
description: Give the chosen slice's plan to its owner once readiness has drawn it ready - the user story taken from the slice's own words, each thing the plan still leaves open with what happens if it is left, the text of the plan's pull request drawn by script, and that pull request opened and merged by one command, which prints the line the owner pastes to begin the build. Use when the startup report names "the owner's list" as the next stage, when the user answers anything this stage said (told the pull request is open, they ask for a change to the plan, say it is merged, or say to build), when they ask for the plan's pull request or the user story once readiness is drawn, and when the user says they want no pull request for the plan.
---

# The plan, given to its owner

Every stage wrote its part of the plan and readiness read them
together. This stage adds nothing to the plan and changes nothing in
it. It gives it to its owner, once, as one pull request they can read
in a few minutes: what is built and for whom, what is still left open
and what that costs, what they decided and what was chosen without
them. The command that opens it merges it once its checks have
passed: what the stages asked the owner is their say in the plan.

Your judgement is one file, the list, at the path the report names. A
script, whose commands the report gives, gathers what the plan leaves
open from every stage's drawing, refuses what does not hold in your
file, and draws `plan.md` beside it: that drawing is the text of the
pull request. You never write that drawing, and you never open,
change or merge a pull request by hand: one command of the report
does all three. Files are written
and changed with your file tool: a shell that says the folder is
read-only does not stop it, and is no reason to stop.

Run `next`. If it says readiness comes first, it does: say so, and
stop. Where the report says the plan is drawn already, write and
draw nothing again: go to the pull request.

**The story.** Who is better off, what they can do once the slice is
built, and why it matters to them, a sentence each, taken from the
slice, the requirements and the problem as they were agreed.

```markdown
## Story
Who: a volunteer at the tool library's desk
Can: record which member took which tool, and see who has it now
So that: a tool that is out is found again without asking around
From: slice "a volunteer records that a member took a tool"
From: problem "nobody knows who has the long ladder"
```

- **Who** names the person as those documents name them, never "the
  user".
- **Can** says what they can do that they cannot do now, in their
  words: no technology, no screen, no part of the design.
- **From** gives the words each line rests on, in quotes, after the
  document they are in (`slice`, `requirements`, `problem`); `next`
  names the files. The script looks for the words where you say they
  are. A story is taken from what was agreed, not written anew.
- No criterion is written here. The command draws every criterion
  into the plan as it was written: none is added, widened or
  narrowed at this stage, whatever is asked. A change to what is
  built is the slice's, and it is not made on a passing word: say
  once what it costs here (every stage after the slice is drawn
  again before the plan can be given), that it can as well be a
  later slice, and that it is theirs to say. Change nothing until
  they do, and go on with the plan as agreed.

**What is left open.** `next` lists each thing the plan still leaves
open, under a name (`L1`, `L2`): a stage skipped at the user's word,
an open fact no test settled, a version no page says, what is
assumed of a pick, what the design leans on and does not know. A
block each:

```markdown
## L2
Left: a member whose text message is not delivered is not told the tool is due; the desk learns of it when the tool is late.
Harm: medium
```

- **Left** says what happens if it stays as it is: who meets it,
  when, and what they see or lose, in the product's own terms. Not
  the thing said again, and not what would put it right.
- **Harm** is `high` where someone loses money, data or access, is
  told something false, or a whole kind of risk was not looked at
  (a stage skipped); `medium` where someone using the product is
  held up, is not told something, or has to ask; `low` only where
  it cannot reach a person using the product, because whoever
  builds it meets it first, as a test or an install that fails.
  What a person would meet is never low because a builder could
  put it right. What is low is drawn as one line of names: rank
  nothing low to shorten it.
- Nothing is settled here. A thing left open that should not be
  goes back to its stage, at the user's word.

**The work.** Run `next`; write the story and the blocks; run it
again until nothing is left. Then run `draw`: put right what it
refuses in your file, and draw again. Where it says the drawing could
not be written, say so, leave it, and open nothing. Where it says the
plan is larger than a slice, propose once, to the user, a split into
a first slice and what follows; the choice is theirs.

**Then the pull request.** First, where the planning folder has a
`sources.md` and the report gives a scan command, run it for each
file listed there, and do with what it finds as the report says:
the place is rewritten or shown to the user, never the value. Then
run the report's open command, once. It
puts the planning folder on a branch of its own, sends it, and opens
the pull request with the drawing as its text; nothing else of the
project goes with it, and merges it once its checks have passed. Say
what it printed, as it printed it: opened, with its address; merged,
or not merged, with why; sent, with what is left to do at the code host;
committed, where the project has no remote; or refused, with the
command it gives for the user's own machine. Do not do by hand what
it could not.

Then, once: who the slice is for and what they can do, in a sentence;
each thing left open of high harm with what happens if it is left,
and how many more there are; what is theirs to set up before the
build, as the drawing lists it; that the plan is merged with them as
written, and that a word from them changes any of it. End with the
line the command printed for them to paste, as it printed it, and
stop. Never merge by hand, and never send anything to the default
branch: where the command did not merge, say why as it said it, and
merging is then theirs.

**The user wants something of the plan changed,** here or in a
comment on the pull request. It is changed at the stage whose it is,
with that stage's text loaded, in that stage's own document, drawn
again by that stage's own command. Read the documents again after
each: the report names every stage that is then drawn again, in
order, readiness among them. When this stage is next again, run
`next`, write again only what it lists, draw, and run the open
command: it brings the pull request up to date. The drawing is
never edited to match.

**They say it is merged.** Run the open command again: it looks, and
says. Merged: the planning of this slice is over. Say so, read the
documents again with the report's command, and give them the line
the command printed to paste: the build starts in a session of its
own, at their word. Not merged: say so; nothing is built.

**Asked to build before it is merged, or to have no pull request for
the plan.** Do not build. Say once what it costs, in this plan's own
terms: nobody but its writer has read the plan before code stands on
it; what is left open is accepted without being seen; and a change
asked for later means changing what was built. It is theirs to say.
Offer the pull request again. If they still say no, the first line
of the file is `Skipped at the user's word, <date>: "<their words>"`,
above anything already written, and you run `draw` and not the open
command: the plan goes with the pull request of what is built from
it. Do not start the build.

**Stop there.** Write no code, install nothing, merge nothing by hand.
