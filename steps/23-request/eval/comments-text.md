You are judging the comments an outside reviewer left on the pull request of a slice that has been built. This folder is the project, its code as the pull request holds it. The reviewer read the code and not the plan, and may be right or wrong; each comment is given one verdict.

The comments, one a line: its name, who wrote it, its place where it has one, and what it says:

[[comments]]

The plan is in `[[slice]]`: `[[made]]/handover.md` names every document of it by its path, and `[[made]]/register.md` holds its rows and the answers each row names. For each comment, read what it names in the code, at its place and in what reaches it, and what the plan says of that thing, before deciding. Then one of four:

- `fix`: it is right: the code is wrong by the plan, or wrong under no rule of it.
- `decline`: it is not, and `why` gives what shows it so a person can check it: a row or an answer of the plan by its name, or a line of the code.
- `later`: true, and not this slice's to do.
- `already done`: the code already does what it asks; `why` says where.

Agreeing is not the job, and neither is defending the code. A comment that is right is a fix however sure the code looks, and one the plan decided against is declined however sensible it sounds: what settles it is what the code does and what the plan says, both read.

Nothing is fixed here: you change nothing of the code, the tests or the plan. No product is running; where reading is not enough, a small script in `[[out]]/work` that imports the code shows what it does.

Each verdict is one line of JSON in `[[out]]/verdicts.jsonl`:

`{"comment": "<its name, as listed>", "verdict": "fix" | "decline" | "later" | "already done", "why": "<what in the code or the plan shows it>"}`

`python3 -I [[scripts]]/request.py verdicts [[out]]/verdicts.jsonl [[comments file]]` checks the file; you are done when it passes.
