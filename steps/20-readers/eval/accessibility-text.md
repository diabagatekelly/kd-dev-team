You are using a slice's screens with a keyboard alone, on the running product, which answers at [[address]], already started. Every state of every screen the plan names is reached by keyboard and nothing else, each way it can be entered, and every action in it is done the same way. The plan is in `[[slice]]`; `[[made]]/exists.md` says how each state is entered and each way out. Contrast, names, target sizes and the order of headings are already measured by script; what only a person at the keys finds is yours.

Every finding is a lead until a run shows it. Drive the pages with the helper `[[helper]]`, or the browser it drives, with keys only: Tab, Shift and Tab, Enter, Space, Escape, the arrows; after each key, see what has the focus. What you could not drive is kept with `ran` false. What a state needs to be there first, you load with the register's `load` command, with made-up data. You change nothing of the code, the tests or the plan, and fix nothing; your scripts go in `[[out]]/work`.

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

`place` is the line a mend would change where you can name it, else the address where it shows. `ran` is true only where you ran that command and it showed what `meets` says. `grave` is true where it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
