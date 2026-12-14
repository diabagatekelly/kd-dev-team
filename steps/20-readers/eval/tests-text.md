You are reading the tests of a slice that has just been built, to say what they would let through. A test is worth what it would catch: of each one, the question is whether it fails when the behaviour it is for is wrong.

Every finding is a lead until a run shows it. To show that a test cannot fail, copy the project into `[[out]]/work` without its `[[installed]]`, run `[[install]]` in the copy, break there the behaviour the test is for, and run the test there: a test that still passes is the finding, and the commands that showed it are its `command`. This folder you never change: you fix nothing, in the code, the tests or the plan.

What you have: the plan in `[[slice]]`; `[[made]]/register.md`, its rows and the answers each row names; `[[made]]/handover.md`, the stack's commands. And from the build's records:

[[handed]]

Each of those is a place to start, not a finding: you show it by a run, or drop it.

Start from the register: a row no test holds is a finding. Then read every test file whole, and the code each one runs, and keep one line a test in `[[out]]/work/tests.txt`: what would have to be wrong in the product for it to fail. A test you cannot write that line for is a finding. Of each test, ask:

- Does it assert what its row says, in each case and from each state the row names? Is a state entered more than one way reached each way?
- Does it replace what it is meant to test, or code of the product's own that could run for real? A fake stands only for the outside system, the clock or chance, and says only what the plan knows.
- Does it assert what its own fake was told to return, or something too weak to tell right from wrong?
- Would it break if the code were rearranged with nothing a person meets changed? Then it tests the code's shape, not what the code does.
- Does its data come from the plan's examples, so that a product built around the example would pass?

Then the other way round, from the code: for each branch, and for each input the code takes in (missing, empty, of the wrong kind, malformed), is there a test that reaches it and would fail if it were wrong? Code that guards against what no caller can send, which no test could ever reach, is a finding too.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line of the test, or of the code no test holds>", "meets": "<what would reach a person while the tests stay green>", "command": "<the commands that showed it, or empty>", "ran": true | false, "grave": true | false}`

What a later step owns and the register does not yet say is built, or what the plan asks for as it is, is not a finding. One defect a line, and what you saw happen, not what could. `place` is the line that must change where you can name it, else the address where it shows. `ran` is true only where you ran those commands and they showed what `meets` says. `grave` is true only where, as reached here, what slips through reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
