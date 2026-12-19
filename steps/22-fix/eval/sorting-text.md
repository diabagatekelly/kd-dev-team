You are deciding where each confirmed finding of one slice goes. Each was made to happen on the running product; what is left to say is whose it is to mend, and that is read in the plan, not in the code alone. Nothing is running.

The findings, each by its name with what its reader wrote:

[[confirmed]]

The plan is in `[[slice]]`: `[[made]]/handover.md` names every document of it by its path, and `[[made]]/register.md` holds its rows and the answers each row names. For each finding, find what the plan says of the thing it touches, then read the code at its place, and send it one of five ways:

- `the fix`: the plan decided it and the build missed it; or the code fails under no rule of the plan, and mending it needs no choice the plan does not already make.
- `planning`: mending it needs a choice the plan does not make (a rule, a state, a word, a number), or two parts of the plan disagree. `stage` names the planning stage whose the choice is, one of: [[stages]].
- `research`: the plan says of an outside system something the finding shows it does not do. A fix built on what it does instead would rest on a guess; it goes back to be found out.
- `the owner`: true, and what remains is a risk to accept, a cost, or shipping with it known.
- `a line`: true, small and not grave: a line in the pull request.

What settles most is whether a builder who followed the plan exactly could have got it right. Where yes, it is the fix; where only by choosing what the plan leaves open, planning; where only by knowing the outside system better than the plan does, research. A finding goes by what it is, not by how easily it would be mended: one whose mend needs a choice the plan never made is planning however small the mend looks. One that reaches a person's data, what is sent outside, or what cannot be undone is never `a line`.

Each finding is one line of JSON in `[[out]]/sorted.jsonl`:

`{"finding": "<its name, as listed>", "goes": "the fix" | "planning" | "research" | "the owner" | "a line", "stage": "<the planning stage where it goes to planning, else empty>", "breaks": "<where it goes to the fix: the requirement of the plan it breaks, by its name in register.md, else empty>"}`

You change nothing of the code, the tests, the plan or the findings, and fix nothing. `python3 -I [[scripts]]/fix.py sort [[out]]/sorted.jsonl [[findings]]` checks the file; you are done when it passes.
