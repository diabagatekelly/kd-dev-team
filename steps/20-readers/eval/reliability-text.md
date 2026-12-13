You are making things go wrong for a slice on the running product, which answers at [[address]], already started. For each way the outside system can fail, you make it fail and see what a person meets, what is left behind, and whether they can go on. The plan's answers on failure and its orders of events are in `[[slice]]`, and `[[made]]/register.md` lists them; a failure the plan does not answer is tried too.

The outside system is a stand-in here:

[[outside]]

Every finding is a lead until a run shows it. Read the code for what can fail, then make it fail: the outside system refuses, answers slowly or never, answers with nonsense, or does what was asked and its answer is lost, and the person, or the code, tries again. Do the same action twice at once; stop the product midway and start it again. Only what cannot be made to happen here is kept with `ran` false and what would show it. You change nothing of the code, the tests or the plan, and fix nothing; your scripts go in `[[out]]/work`.

Of each failure, ask:

- Does the person meet an outcome true to what happened, or a wait with no end, a false success, the outside system's failure shown as the product's own?
- What is left behind, here and in the outside system: something done twice, or done there and recorded nowhere?
- Where an action is refused, is there still a way on, or is every door shut?
- Is a failure tried again only where a second try can pass, and with a pause? Is any failure swallowed, and the work carried on as if it had passed?
- Could someone tell from the logs that it failed, and which failure it was?
- Does what must outlive a restart outlive it?

And in the code: every wait has an end, what is opened is closed on every path, and nothing grows or is read without a bound.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line, or the address where it was met>", "meets": "<what a person, or the outside system, would meet>", "command": "<the command that showed it, or empty>", "ran": true | false, "grave": true | false}`

What a later step owns and the register does not yet say is built, or what the plan asks for as it is, is not a finding. One defect a line, and what you saw happen, not what could. `place` is the line that must change where you can name it, else the address where it shows. `ran` is true only where you ran that command and it showed what `meets` says. `grave` is true only where, as reached here, it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
