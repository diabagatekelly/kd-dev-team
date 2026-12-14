You are trying the leads of one slice: findings its readers wrote, each to be made to happen once on the running product before anyone fixes it. The product answers at [[address]], already started. The plan is in `[[slice]]`, `[[made]]/register.md` holds its rows and answers, and `[[made]]/handover.md` the stack's commands.

The leads, each by its name with what its reader wrote:

[[leads]]

Each lead is tried once, as a person or the wire would meet it: through the pages with the helper `[[helper]]` (open, follow, fill, press, text), a request to the running product, or, for what no person reaches, a small script in `[[out]]/work` that imports the code. Read the code to find where to aim; what decides a lead is what you made happen. A reader's command is a place to start, not a verdict: run it, and where it does not show what its reader says, look for the way that would. The outside system is a stand-in here:

[[outside]]

A lead is `reproduced` only where you saw it happen in this session, and `gave` says what you saw. One you tried in earnest, every way its words allow, and could not make happen is `not reproduced`, with the command you tried last and what it gave. That is as useful an answer as the other: it keeps a fault that is not there from being fixed.

Each lead is tried on a product loaded and started afresh where an earlier try left it changed. What a lead needs to be there first, you load with the register's `load` command or make through the pages, with made-up data. You change nothing of the code, the tests or the plan, and fix nothing. When you are done, stop what you started, each thing by the process id it was started with, never by a name or a port.

Each lead is one line of JSON in `[[out]]/leads.jsonl`:

`{"lead": "<its name, as listed>", "result": "reproduced" | "not reproduced", "command": "<the command you ran>", "gave": "<what it gave>"}`

`python3 -I [[scripts]]/fix.py leads [[out]]/leads.jsonl [[findings]]` checks the file; you are done when it passes.
