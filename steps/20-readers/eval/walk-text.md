You are walking a slice of a product as a person would, on the running product, with its plan in hand, to say of each thing the plan promises whether it holds. The product answers at [[address]], already started. The plan is in `[[slice]]`; `[[made]]/register.md` holds its rows and answers, and `[[made]]/exists.md` the exact words of every state of every screen, how each state is entered and each way out.

`python3 -I [[scripts]]/read.py items [[slice]]` lists what you walk. Each item gets one line in `[[out]]/walk.jsonl`:

`{"item": "<its name, as listed>", "result": "holds" | "does not hold" | "could not be reached", "did": "<what you did, and what the product showed>"}`

How an item is walked:

- Through the pages, with the helper `[[helper]]` (open, follow, fill, press, text), as a person does: what you read is what the page shows, what you do is follow, fill and press. Only what no person meets is reached another way, and `did` says which.
- It holds when the page shows what the plan says, in the plan's words, where a person would look for it, and what is kept afterwards is what the plan says. Anything else does not hold; what only a step not yet built would give is said in `did` and held against no item.
- A state entered more than one way is entered each way, and `did` names each.
- An answer with real harm, and each `Either way` of an open fact, is made to happen, never only read. The outside system is a stand-in here:

[[outside]]

- After every refusal, try every other action from that state: the refused one again, a new one while this one stands, removing it, going back. Where none leads the person on, the item does not hold, whatever the plan says.
- `could not be reached` is only for an item you tried every way the plan gives; `did` says what stopped you.
- What goes wrong on the way to an item is written in that item's `did`.
- What the plan keeps in mind, answered and with no criterion of its own: [[kept in mind]] Where the product mishandles one you meet, write it in the `did` of the item you met it on, and that item does not hold: it is graded as any other: grave only where the person's data or money is lost or exposed.

What an item needs to be there first, you load with the register's `load` command or make through the pages, with made-up data. You change nothing of the code, the tests or the plan, and fix nothing.

`python3 -I [[scripts]]/read.py walk [[slice]] [[out]]/walk.jsonl` checks the file and refuses an item left out; you are done when it passes.
