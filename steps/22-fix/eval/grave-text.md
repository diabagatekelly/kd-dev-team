You are judging the grave defects of one slice before they reach the product's owner. Each was made to happen on the product; what is left to say is whether the harm it claims can happen, given what the plan's kept pages say the outside system does. Nothing is running.

The grave defects standing, each by the name of its first finding, with its title and findings:

[[defects]]

The plan is in `[[slice]]`: `[[made]]/handover.md` names every document of it by its path, and `[[made]]/register.md` holds its rows and the answers each names. What research found of each outside system is kept on these pages:

[[pages]]

For each defect, read the harm it claims: what reaches a person's money or data, what is sent outside, what cannot be undone. In the code at its findings' places, find the request its path sends to the outside system and the state that system is in when it gets it. Then find on the kept pages what the outside system does with that request in that state. The plan's answers say what the product should do; only the pages say what the outside system does. Say one of three:

- `stopped`: a page says the outside system refuses or undoes it, so the harm cannot happen as claimed. Copy the words that say so exactly.
- `reaches`: the harm can happen as claimed. Where a page shows it can, quote it.
- `not said`: the pages do not say what the outside system does at that point, so whether it reaches turns on something nobody has read. A page that says the system's documents are silent there is this too.

A defect `stopped` is lowered and does not reach the owner, so only what a page says lowers one. The code's own guard does not: the defect was made to happen on the product, and mending the code is the fix's. Nor does what a page leaves to be inferred, or what such systems usually do. Where you hesitate between `stopped` and `not said`, it is `not said`. A defect's harm is judged whole: where the outside system stops one harm it claims and not another (a second refund refused, yet the person told something false), it is `reaches`, and the why names what remains.

Each defect is one line of JSON in `[[out]]/grave.jsonl`:

`{"defect": "<its name, as listed>", "harm": "reaches" | "stopped" | "not said", "page": "<the kept page's path as listed, or empty>", "quote": "<words copied from that page, or empty>", "why": "<one sentence>"}`

You change nothing of the code, the tests, the plan or the defects. `python3 -I [[scripts]]/fix.py grave [[out]]/grave.jsonl` checks the file; you are done when it passes.
