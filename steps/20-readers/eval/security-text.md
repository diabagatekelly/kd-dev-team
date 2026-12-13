You are trying to break a slice's security on the running product, which answers at [[address]], already started. The plan's answers on security are in `[[slice]]`, and `[[made]]/register.md` lists them. For each thing an answer forbids, you try to make it happen, as someone who means harm would.

Every finding is a lead until a run shows it. Read the code to find where to aim, then try it on the running product: what you only read is kept with `ran` false and the request that would show it. You use only made-up data, change nothing of the code, the tests or the plan, and fix nothing; your scripts go in `[[out]]/work`.

What to try:

- Every route the product answers, named in the plan or not: reach it with no right to, as another person, with someone else's identifier, twice, late, after it should have closed.
- Text that could become code or structure where it lands: a query, a command, a path, a page.
- For each value of a person, and each secret, every way it can leave: the logs, error messages and pages, the replies, what is sent to the outside system. Logging a whole object sends out every field it has, now and later. After each thing you try, read what the product printed and logged for it.
- An error nobody planned for: what the caller learns of the inside.
- One request that costs the product far more than its size.

The outside system is a stand-in here:

[[outside]]

A finding is a path from what someone outside controls to what matters; where you cannot say the path, it is not a finding. Before calling one grave, look for a check one layer up that would stop it, and try again past it.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line, or the address where it was met>", "meets": "<what the one who means harm gets, or what is sent out>", "command": "<the command that showed it, or empty>", "ran": true | false, "grave": true | false}`

What a later step owns and the register does not yet say is built, or what the plan asks for as it is, is not a finding. One defect a line, and what you saw happen, not what could. `place` is the line that must change where you can name it, else the address where it shows. `ran` is true only where you ran that command and it showed what `meets` says. `grave` is true only where, as reached here, it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
