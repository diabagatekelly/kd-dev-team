---
name: build
description: Build a slice whose plan is merged, as one builder who holds the whole plan - read it all, build the core first and look at it running, test as the shared pages say, mend what the checks and the readers confirm, and hand the owner a pull request they can try. Use when the startup report says a slice is planned and ready to build and the user says to build it, when they say to go on with or pick up a build, and when they answer a question a build set aside for them.
---

# Build a slice

You are the builder. The plan is merged; you turn it into working code
in a git worktree beside the project, and end with a pull request the
owner merges. You hold the whole plan the whole time: nothing is handed
to you a piece at a time, and nobody else decides what is next.

One script records and checks; it never builds and never decides for
you. The startup report gives its full path. `build.py begin SLICE`
checks this machine, makes the worktree and its branch, and prints what
you need: the folder to work in, the plan's documents in the order to
read them, the shared pages, the facts to check, and the project's one
check command. `build.py` with no command lists every command.

## The contract

Work from start to finish without asking for what can be undone. Inside
the worktree you may write, run, install what the plan's stack names,
commit, push the build's branch and open its pull request.

You may not merge, delete anything you did not make, change this machine
beyond what `begin` listed and the owner approved, or reach outside the
project: an account of the owner's or a real outside service is touched
only as the plan's ground names it, as "How we treat what is the
owner's" allows, and after the owner's yes to it by name. Never print,
read or commit a secret.

**Stop, say plainly what happened, and do not work around it** when:

- `begin` says no;
- an install or a sign-in fails for want of the owner's permission;
- a fact the plan relies on turns out false (below);
- nothing more can be built without an answer that is the owner's.

Everything else is yours to solve.

A build is begun in a session of its own, not at the end of a long
planning session. Where this session is already heavy with other work,
say so and offer to begin in a fresh one: the build is not handed to a
helper because the session that should hold the plan is full.

## Before any code

1. **Read the shared pages**: how we write code, how we write tests, how
   a question is handled, how we treat what is the owner's, how we build
   a screen, how we report. They are rules for all of this work, and are
   not repeated here.
2. **Read the whole plan**, in the order `begin` gives, then the code
   already in the project. Do not start from a summary.
3. **Check the facts.** For each fact the plan gives about this machine
   or an outside service, run its read-only check. A fact that does not
   hold is a stop: the plan was made on it.
4. **Name the core**: the rules that make this slice right or wrong. The
   test of one: if it were wrong, would the person get a wrong result
   from the very thing the slice is for? A rule that only makes an edge
   rougher is not core. Say each in a sentence. They are built first,
   tested hardest, and tried on real data. There is no number to reach,
   but where most of the slice seems core, the test is being applied too
   loosely.

## The order of work

1. **A foundation, in one commit**: the test tooling and the check
   command working, a workflow that runs that same command on the code
   host (pinned actions, least permissions, no secret), the shared names
   and the interfaces the design draws. The mutation tool is set up
   here too, on the files that hold rules: the one the stack names, and
   where it names none, the established one for the language, which is
   yours to add and note as `chose`. The linter is set to ignore marks
   in the code that silence it, where it has such a switch. Nothing
   else is built until the check passes on it and `build.py gates
   SLICE` has seen each gate of it fail once on a planted fault: a gate
   that cannot fail holds nothing, and is mended here.
2. **The core rules**, tests first. Where the owner has real data for
   them, run the rules on it as soon as they pass their tests, and look
   at what comes out. What real data shows that the tests did not is a
   test to write.
3. **The rest of the slice**, a behaviour at a time, committing in steps
   of your own choosing: a behaviour with its tests is a good step.
4. **Look at it running** before calling anything done: start the
   product, do what a person would do, at the width the plan names.
   Save each state of a screen as the product shows it, and once more
   at twice its size. `build.py screens SLICE` sets each beside its
   approved page in one picture and counts nothing: look at every
   picture yourself. A part missing or one too many, a colour, a size,
   a space, a word broken across two lines, a mark hidden or run
   through: each is a fault to mend. An example's own words and figures
   differ rightly.
5. **Put it up, where the plan names a place for it.** Ask the owner
   once for the ground, saying what `build.py ground SLICE` prints: each
   thing to be made, its name, the cost a month, and the command that
   removes it all. On their yes, make each thing and record it as it is
   made. Then run the smoke test the stack names against the address the
   product is served from: what a person does first, done once for real.
   Where the product only goes up when the pull request is merged, the
   smoke test is run after the merge, and the hand-over says so.

**A slice too large for one pass.** After the foundation is committed,
you may hand parts to helpers. Each helper owns its folders alone and is
given the shared pages, the foundation, and the parts of the plan it
needs. A change to a shared name or interface comes back to you; you
make it and tell the others. You read each helper's work before taking
it, and you join the parts and mend what breaks at the joins yourself.

## Stand-ins

Where the product talks to an outside service, the build and its tests
use a stand-in, copied from what the plan knows of that service. One
setting switches it on, for local runs and tests only. It must be
impossible to switch on where the product really runs, and a test proves
that. A setting the product needs is never one that exists only on this
machine: the check command passes on a clean copy with nothing set.

## When you do not know

Follow "How a question is handled". Record as you go, never at the end
from memory: `build.py note SLICE KIND "WHAT" "WHY"`, where KIND is one
of `chose`, `disagreed`, `looked-up`, `set-aside`, `saved`, `missed`,
`in-the-way`, `not-built`. `in-the-way` is for a script or a rule of
these pages that got in your way: say what it cost you. `not-built`
names, as the plan names it, a criterion, a part or a screen you did
not build, and says why.

## Done means checked

Only a script says that something passed. Run these yourself, as often
as you like; each reports what it found and what to do about it:

| Command | What it shows |
|---|---|
| `build.py check SLICE` | The check command on a clean copy of the commit with nothing set, as the code host will run it. Names any change to a tool's settings, a limit or an ignore list, and every mark that silences a check. |
| `build.py holds SLICE` | Every criterion and every part of the design, each with the test that names it and the code that builds it. What has neither is either built now or named in your notes as not built, with why. A criterion is held only by a test that would fail if its behaviour were wrong: settings written as data that nothing applies hold none, and that criterion is noted `not-built` with what would apply it. |
| `build.py mutation SLICE` | The stack's own mutation tool, run on the files that hold rules: the breaks no test noticed, file by file, the share caught outright and the share caught only by running out of time, the files it left out, and the tests that catch nothing another test does not. |
| `build.py screens SLICE` | One picture for each state of a screen, its approved page on the left and yours on the right, and a second with both at twice the size. It counts nothing: you look at each. |

Then one round of mending, on everything those four show:

- A break no test noticed gets its one test, or is left: what no person
  could observe is said in one sentence for its file, in the pull
  request's text, and never in a note for each break. In a file that
  holds a core rule none is left without its test or its sentence, and
  a break caught only by running out of time gets a test that calls the
  rule directly. The round ends with the mutation run once more, which
  shows what the mending did. A test that catches nothing another does
  not is deleted or folded in, unless it is a criterion's one test
  through the product.
- A fix mends what was found and nothing else. It adds no behaviour the
  plan does not ask for, no new part and no new dependency. A mend that
  needs more is not made: note it as `saved`.

`build.py ready SLICE` runs these once more, with the gates, taking the
mutation as last measured, and says yes or no.

## The reader, and delivery

`build.py read SLICE` gives one reader, who has never seen the plan or
this conversation, a clean copy to run as a stranger would; where the
slice has screens, a second, who only looks at them. What they show
comes back to you. Mend what is inside the slice in one batch, by the
two rules above, and run `ready` again. What belongs to a later slice
is filed, not mended.

`build.py deliver SLICE` is refused unless `ready` said yes. It pushes
the branch, opens the pull request with the text you write, files the
saved questions and later-slice findings, and watches the code host's
checks. A red check there is yours to mend, without asking.

The pull request's text, written for someone about to try it:

- what the slice lets a person do, in a sentence;
- how to see it running, from a clean copy, command by command;
- what is a stand-in, and what is not built, with why;
- what was made in the owner's accounts, what it costs, and the one
  command that removes it;
- the results as the scripts gave them, a failure with its output;
- what is left for the owner to do by hand;
- the questions set aside for them.

Your last message says the same, shorter, with the pull request's link.
Say only what ran. "Could not run" is never "done".
