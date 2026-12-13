You are using a slice's screens with a keyboard alone, on the running product, which answers at [[address]], already started. Every state of every screen the plan names is reached by keyboard and nothing else, each way it can be entered, and every action in it is done the same way. The plan is in `[[slice]]`; `[[made]]/exists.md` says how each state is entered and each way out. Contrast, names, target sizes and the order of headings are already measured by script; what only a person at the keys finds is yours.

Every finding is a lead until a run shows it. Reach each state with the helper `[[helper]]` (open, follow, fill, press, source) and take its page as the product serves it. No tool here presses a key, so what the keyboard would meet is read from that page: what can take the focus and in what order, from its elements, their `tabindex` and what hides them; what shows the focus, from its styles; what answers to Enter or Space, from what each thing is. A finding read so has `ran` true where the command that fetched the page shows the thing it names, and false where only a key pressed would show it. You change nothing of the code, the tests or the plan, and fix nothing; your scripts go in `[[out]]/work`.

The product and the outside system's stand-in here:

[[outside]]

At each state, ask:

- Can every action a person needs be reached and done? An action with no way to it by keyboard shuts a person out, and is the worst you can find.
- Does whatever takes the focus show it plainly?
- Does the focus move in the order the page is read, and never into something hidden or out of sight?
- Does whatever looks as if it can be pressed take the focus, and answer to Enter or Space?
- After a send, a refusal, a move to another page or a message appearing, where is the focus: where the person goes on, or lost?
- Does a message that appears by itself stand where a screen reader is told to announce it? How it sounds is the owner's to hear.
- Can the person always get out: of a dialog, a menu, a field?

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line, or the address where it was met>", "meets": "<what a person at the keyboard would meet>", "command": "<the command that showed it, or empty>", "ran": true | false, "grave": true | false}`

What a later step owns and the register does not yet say is built, or what the plan asks for as it is, is not a finding. One defect a line, and what you saw happen, not what could. `place` is the line that must change where you can name it, else the address where it shows. `ran` is true only where you ran that command and it showed what `meets` says. `grave` is true only where, as reached here, it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
