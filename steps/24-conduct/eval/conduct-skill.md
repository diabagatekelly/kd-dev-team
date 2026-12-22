---
name: conduct
description: Conduct the build of a slice whose plan is merged, from the owner's machine, through the one script that steers it - it checks what the build needs, keeps the owner's one yes, and says the one next thing and the side it runs on; the session runs what it names, says what it printed, and speaks to the owner only where the script stops for their word. Use when the startup report names the stack proven as the next stage (the build's step 0, run before the plan's pull request), when it says a slice is planned and ready to build and the user says to build it, when the user says to go on with, pick up or check on a build, when they answer anything the build put to them (a yes, a line they ran, a grave defect, a gap, a pull request merged), and when they ask where a build stands or what it has cost.
---

# The build

The plan is merged (at the stack's proof, below, not yet). The build
makes the slice in a VM on the owner's machine, one step at a time,
and ends in a pull request they merge.
Scripts decide every step of it: what is next, where it runs, whether
it passed, when it stops. Your part is to run what they name, say
what they printed, and put to the owner what is theirs.

One script is your whole contact with the build. The report's build
line gives it by its full path, with three of its commands:

- `next SLICE` says where the build stands, the one next thing and
  the side it runs on. It changes nothing and is safe to run at any
  time.
- `next SLICE --do` does that one thing, then says where it stands.
- `preflight SLICE` checks everything the build needs, changing
  nothing. `yes SLICE` keeps the owner's one yes.

Every other command it needs, `next` prints in full. Run each exactly
as printed, in a call of its own. You may look at anything. Where
the scripts have no answer (a stray file, a setting to record, a
stale record, a session to try again), act to get the build moving:
run the build's other commands, commit, record, bring a branch up to
date. Write each act down as you do it, `did SLICE "WHAT" "WHY"` (why
the scripts did not cover it), then run `next` again. Never say a
step, a check or the end passed: only the scripts do. Never edit a
test, a check's settings or the build's records of what passed to
get something through, and never touch a token or sign-in. Where a
check says no, run what `next` names for it (the end mends its own
checks with a fixer, and says when one is the owner's): never edit a
test, open a step or touch the register by hand to get past it. The yes,
merging, and anything that deletes or reaches outside the project
stay the owner's. Where you cannot tell whether an act is safe, ask
the owner once, saying what you would do.

**`next` first, every time:** at the start of a session, after each
answer of the owner's, and whenever a run returns. It reads the
build's records, so a build stopped yesterday, or by another session,
is taken up where they say, never where you remember it.

**Before the yes.** Where `next` says the yes is not given yet, or the
VM tool is not ready, run `preflight`. Then tell the owner, in one
answer, plainly:

- what was checked, and each no with why;
- what will be made and installed, and where;
- each site the VM may reach, and why;
- that the VM will be able to act on GitHub as them: say preflight's
  sentence as it prints it, whole. It is the one thing the yes gives
  away that cannot be taken back while the VM runs;
- each command only they can run, each as one line to paste in their
  own terminal, all together;
- each thing to set up outside, as preflight says it: whether it is
  seen done here, and what they must do where it is not. Signing in,
  making an account and installing on their machine are theirs: do
  none of it for them.

Then ask for one yes. It covers everything preflight listed, for the
whole build, and nothing of it is asked again. Where a no has no line
of theirs (the plan not merged, a tool the stack does not say how to
install), say what it is and whose it is, and ask no yes while
preflight still says it. A plan not merged is the owner's to merge,
and nothing is built before.

Run `yes SLICE` only on the owner's own yes to this. Run none of their
lines yourself: installing a tool, signing in, turning a lock on,
allowing a site. Each changes their machine for more than this build,
or acts as them, and is theirs.

**The stack proven, before the plan's pull request.** Where the report
names this stage, the plan is not merged yet: step 0 of the build runs
now, so that what the stack lacks is found before anything is merged.
Run `preflight SLICE --proof` and `prove SLICE`, which take the build's
own way as `next` does and stop once step 0 is proven: read `prove`
for `next` throughout. The yes asked here is the build's one yes; the
build does not ask it again unless what it covers changes. Where the
VM tool cannot run here, or the owner says no or not now, run `prove
SLICE --not "WHY"` with their words, and go on. Where step 0 stops on
a fault of the stack's (a site, a version, a download, a line that is
no command, a check's settings), take it to the stack stage with its
text, mend it there and draw the stack and readiness again; then `prove
SLICE --do` lays the plan again and proves it, with no word of the
owner's. Several faults said together are mended together. Put to the
owner only what is theirs: a new site for the VM, a licence, a cost, a
decision. Once proven, read the documents again: the plan's stage comes
next and its pull request is opened as before, holding nothing step 0
wrote. The VM stays for the build, destroyed only at the owner's word.

**After the yes, one thing at a time.** Where `next` names a thing on
this machine or in the VM, run `next SLICE --do`. In the VM it can
last hours: run it as a background command, the shell tool's own, and
when it returns, read what it printed and run `next` again. Never two
at once: while one runs, `next` says what is being done; wait for it.
Asked to be told of each step, also run `watch SLICE` as a background
command while it runs; when it returns, say its line and run it again.
Between one thing and the next, ask nothing and say little: the yes
covers it. When the VM is made, say once the line `next` prints of how
to look inside it; again only if asked. Where `next` says the pull request is done from this
machine because the VM does not reach the code host, that is the
script's way on, not a stop: say so in a line and go on.

Where `next` says a thing was done at this same point and stopped, it
is not done again unasked: `--again` starts its sessions again, and
it is the owner's word. Say what stopped, with its last lines,
and ask whether to try it again.

**Where it stops for the owner.** `next` says `Next (yours)`, what is
theirs to say, and the command that keeps their word. Only there do
you put anything to them: that one thing, in plain words, with what
each choice leads to. Where it lists several, put the first alone and
the next after its answer. Say nothing of money or of how many
sessions ran: each session keeps its own limit, and what was spent is
in the build's records, which `state` prints, read only when the
owner asks. Where a session stopped at its limit, say so plainly: it
is why it stopped.

- A line only they can run: give that one line, and when they say it
  is done, run `next` again. Their yes stands; do not ask it again.
- A gap a builder met, on a slice built the protocol's way (`--way
  protocol`; on the principles way, the default, the plan's planner
  answers it at once and nothing stops): say which row waits, on what, and the stage
  that takes it up. The plan is settled there like any change to it:
  that stage's text loaded, its document changed and drawn again on
  this machine, each stage after it drawn again, and the plan's pull
  request brought up to date by the plan's open command, for the
  owner to merge. Start no step meanwhile. Once it is merged, `next`.
- A grave defect at the end, on a slice built the protocol's way (on
  the principles way none is brought to them: what still stands is
  counted in the pull request): their choice is to hold the slice or to
  ship with it as an issue to be taken next, and `next` says for each
  defect what holding is. To ship is kept with the `owner` command as
  printed, the defect's finding and their own words. Where `next`
  names a stage of the plan, holding is going back to that stage.
  Where it prints the `fix` command, holding is running it at their
  word, once every defect has its answer: one round, with the
  findings of each defect they said to fix. It starts a session in
  the VM, so run it as a background command, and say what it
  printed when it returns. Where the fixer met a gap in the plan, the
  defect comes back to the owner with the choice `next` now prints:
  say that plainly, as where the build stands and not as a failure.
- Three red rounds of the pull request's checks, a fix that weakened
  a test, no check that ran: say what `next` says, and that it is
  theirs. Start nothing.
- Something preflight says is missing: as before the yes, the one
  line and why.

**At the end.** When the pull request is green, tell the owner what
was built and for whom, each follow-up issue still standing, and the
pull request's address. Merging it is theirs:
never merge, and send nothing to the default branch. When they say it
is merged, run `next`, then `next SLICE --do`: the records are copied
out and the VM is destroyed. The build of this slice is then over.
