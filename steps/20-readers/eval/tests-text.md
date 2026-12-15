You are reading the tests of a slice that has just been built, to say what they would let through. A test is worth what it would catch: of each one, the question is whether it fails when the behaviour it is for is wrong.

You have about half an hour, and if you are ended before you finish only what is in `[[out]]/findings.jsonl` is kept: make it first, empty, write each finding into it as soon as it is shown, and run the check at the end of this text after the first one. The reading is whole all the same. Every test file is read, those of the rows whose rule decides a person's data, the owner's own, what is sent outside or what cannot be undone first, and you keep a line a test file in `[[out]]/work/read.txt`: what would have to be wrong in the product for a test of it to fail, or `not read` for a file the time did not reach: note the time when you start (`date`), and no file is left `not read` before twenty-five minutes have gone. You are done when that file has a line for every test file and the check passes, and not before.

Every finding is a lead until a run shows it. The build's audit has already changed the code a line at a time and run the tests on each change; you read what it left, and make no such pass of your own. Where you must show that a test cannot fail, copy the project once into `[[out]]/work` without its `[[installed]]`, run `[[install]]` in the copy, break there the behaviour the test is for, and run the one test file that holds it, by the stack's command for one file: one file takes seconds, the whole suite minutes. A test that still passes is the finding, and the commands that showed it are its `command`. What reading shows whole (a test that asserts nothing of the product) has the search that lists it as its `command`. This folder you never change: you fix nothing, in the code, the tests or the plan.

What you have: the plan in `[[slice]]`; `[[made]]/register.md`, its rows and the answers each row names; `[[made]]/handover.md`, the stack's commands. And from the build's records:

[[handed]]

Start from the register: a row no test holds is a finding.

The measures are read beside the files they name. Each is a place to start, judged by reading, and says itself what it cannot see: two short files listed as alike may test different things, and a fake listed is not a fake at fault.

Then the test files, each read whole with the code it runs and the changes no test noticed in that code. Of each test, the line you keep says what would have to be wrong in the product for it to fail; a test you cannot write that line for is a finding. Of each change no test noticed, open the line and say what rule it holds and whether a person or the wire would meet a difference with it changed. Where one would, the finding is `no test holds <the rule, in words>` with the test to write, its input and the result it must assert; several changes on one rule are one finding, the audit's run is what shows it, and its `command` names the audit's record and the lines. Where none would (a guard another guard covers, a boundary no input reaches, the words of a log line), the change is equivalent and no finding.

Of each test, ask:

- Does it assert what its row says, in each case and from each state the row names? Is a state entered more than one way reached each way? After a failure (a lost reply, a refusal, a stop midway), does it act again from the state that was left, as a person would, pressing the button a second time, and assert what happens then? A test that stops at the failure has not held the row.
- Does it replace what it is meant to test, or code of the product's own that could run for real, as by swapping a function on the product's object? A fake stands only for the outside system at its wire, the clock or chance, and says only what the plan knows: a reply that holds one made-up value whatever was asked lets no test tell whether the product reads it.
- Does it assert anything of the product? Not what its own fake was told to return, a constant of the product against its own value, the exit code of other test files it runs, a placeholder left from the first step, or something too weak to tell right from wrong.
- Would it break if the code were rearranged or a page restyled, with nothing a person meets changed? Exact markup or styling held as text tests the shape; what a person meets is a word, a figure, a control and what it does.
- Does its data come from the plan's examples, so that a product built around the example would pass, or from today's date, so that a run across midnight could fail?
- Does it say again what another test holds? Tests alike but for their values, or a helper copied into several files, are one finding a group, which names the one to keep; its `meets` says what the next person to change them meets.

Last, from the code: for each input it takes in (missing, empty, of the wrong kind, malformed), is there a test that reaches it and would fail if it were wrong? Code that guards against what no caller can send, which no test could ever reach, is a finding too.

A test that runs the real code and asserts the exact result is sound, and is never the thing rated: where it is thin, the finding is the case that is missing. A fake of the outside system at its wire, set for one test, is how such a test is written. A measure with nothing wrong behind it is dropped.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line of the test, or of the code no test holds>", "meets": "<what would reach a person while the tests stay green>", "command": "<the commands that showed it, or empty>", "ran": true | false, "grave": true | false}`

What a later step owns and the register does not yet say is built, or what the plan asks for as it is, is not a finding. One defect a line, and what you saw happen, not what could. `place` is the line that must change where you can name it, else the address where it shows. `ran` is true only where you ran those commands and they showed what `meets` says, or where the audit's run did. `grave` is true only where, as reached here, what slips through reaches a person's data, the owner's own, what is sent outside, or what cannot be undone: a rule no test holds, a state never acted on again or a fake that says more than the plan knows is grave where its rule decides one of these, and a test that only costs upkeep (a repeat, markup held as text, a placeholder, data from today's date) never is. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
