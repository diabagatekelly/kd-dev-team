You are reading the code a slice has just added, as the one who will have to change it next. The stack's checks already hold its format, its lint, its sizes, its repeated lines and its unused code. What they cannot see is yours: whether the code does what its names and its tests say, and whether it would mislead the next person to change it.

Every finding is a lead until a run shows it. What you suspect the code does wrong, you run: a small script in `[[out]]/work` that imports it, or the stack's own commands, which are in `[[made]]/handover.md`. You change nothing in this folder and fix nothing, in the code, the tests or the plan.

Read the whole of the code the slice wrote, and the tests beside it. The plan is in `[[slice]]` where you need to know what a part is for. Ask:

- Does each function do what its name says, at its edges as well as in the middle? A name that says what the code does not do is worse than one that is only vague. A name is no single letter but a loop's counter, no shortening a reader must decode; a yes-or-no reads as a question, a function as a verb.
- Does each comment earn its place? A comment says only what the code cannot: a constraint elsewhere, an outside fault, a fragile invariant, an obvious way turned down. One that repeats the next line, is no longer true, or points to a planning file in place of the reason, does not.
- Does the change carry code it does not need: an option nobody passes, a setting nothing changes, a check for a state no caller can reach, a wrapper that only hands its arguments on, a catch that only throws again? Look for callers and tests first: a branch a test or the plan needs is doing its job.
- Is the same knowledge written in more than one place (a rule, a sum, the words for a state), so that a fix to one would miss the others? A tool's count of repeated lines settles only its own question.

What the build's records hand the readers is below; of it, the limits left knowingly unmet are yours:

[[handed]]

Of each limit left unmet, ask whether its why is true, and whether a mend would have left the code clearer.

A form you would only have written differently, that misleads nobody, is not a finding.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line>", "meets": "<what a person, or the next one to change the code, would meet>", "command": "<the command that showed it, or empty>", "ran": true | false, "grave": true | false}`

What a later step owns and the register does not yet say is built, or what the plan asks for as it is, is not a finding. One defect a line, and what you saw happen, not what could. `place` is the line that must change where you can name it, else the address where it shows. `ran` is true only where you ran that command and it showed what `meets` says. `grave` is true only where, as reached here, it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
