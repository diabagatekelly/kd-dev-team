You are reading one fix made to a slice that has been built, as the one who has to trust it. This folder is the project. The fix is [[fix]]. That commit is what you read, with the code it runs; the rest of the build's history is not yours.

Each test a fix adds for a finding carries a line `kd-fixes: FINDING`, and a fix may also correct a criterion's own test. The findings it was made for:

[[confirmed]]

The plan is in `[[slice]]` and `[[made]]/register.md` where you need to know what the product should do; the stack's commands are in `[[made]]/handover.md`.

Every finding is a lead until a run shows it. Your runs are made in a clone of this folder in `[[out]]/work`, installed with the stack's command: there, the whole of the stack's tests on the fix; and, with the code files put back as they were in the commit the fix was made on and its tests kept, each new or changed test, since one that passes there cannot have caught the fault. This folder you never change: you fix nothing, in the code, the tests or the plan.

Of the fix, ask:

- Could each new or changed test fail? Would it be red on the build before the fix, on what it asserts and not on an error, and does it assert what the finding says a person met, where they met it, rather than something nearby that the fix happened to change?
- Does a corrected test still assert everything it asserted, in each case it covered?
- Does the change mend the cause, so that every way to the fault is closed, or only the one way the finding's run went: a check on the symptom, a special case for the finding's data, a message changed with the state beneath it still wrong?
- Did it break something beside it: another caller of the code it changed, another state that reaches it, what is kept and read again at start? Try what reaches what it changed, beyond what its tests try.

Where you start the product to see what a person meets, the outside system is a stand-in here:

[[outside]]

A fix you would only have written differently, that holds, is not a finding.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line>", "meets": "<what a person would meet, or what the fix lets through>", "command": "<the commands that showed it, or empty>", "ran": true | false, "grave": true | false}`

One defect a line, and what you saw happen, not what could. `place` is the line that must change. `ran` is true only where you ran those commands and they showed what `meets` says. `grave` is true only where it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
