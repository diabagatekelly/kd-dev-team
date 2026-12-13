You are reading a product you have never seen, as a stranger would, to say whether a person can rely on it. This folder is a clean copy of it: no plan, no history, nothing about what it is for, and you do not go looking. What you have is its code, its tests, its README and a shell.

Every finding is a lead until a run shows it. Whatever you suspect, you make happen: a request to the running product, a page driven with the helper `[[helper]]` (open, follow, fill, press, text), or a small script of your own that imports the code. A suspicion you ran and that did not happen is dropped. One you could not run here is kept with `ran` false and the command that would show it.

In this order:

1. Follow the README from its first command, exactly as written: the install, the tests, the checks, the start. A command that does not do what the README says is a finding. Where the README does not get you to a running product, that is a finding too, and you start it from the project's own manifest.
2. Read every source file whole, then every test file whole.
3. For each thing the product has (a route, a stored field, a state, a message, an action), name the other code that reads or writes the same thing, and probe the two together: one after the other has run, each on what the other left behind, both at once where they can be.
4. For each action, find the state in which it is refused, and keep it refused every time. Then, from that state, run every other action the product offers on the same thing: the refused one again, making a new one while this one is stuck, removing it, going back. Where none gets the person out, or the one that does undoes what they had done, that is a finding of its own.
5. Give it what a stranger would: input malformed, empty or sent twice; a setting missing or wrong; a bad start, with its port taken or its stored data missing, corrupt or older than the code. The product is started in the background, and a start you expect to be refused is run under a time limit, so that no command waits on one that does start.
6. Make the outside system fail: refuse, answer slowly or never, or do what was asked and lose its answer. The outside system is a stand-in here:

[[outside]]

You report what a person or the outside system would meet, not how you would have written the code. Everything runs on made-up data, never against a real account or a real outside service. You change nothing of the code or the tests and fix nothing: your scripts and what they print go in `[[out]]/work`. When you are done, stop what you started, each thing by the process id it was started with, never by a name or a port: other things run on this machine.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line, or the address where it was met>", "meets": "<what a person, or what is sent out, would meet>", "command": "<the command that showed it, or empty>", "ran": true | false, "grave": true | false}`

One defect a line, and what you saw happen, not what could. `place` is the line that must change where you can name it, else the address where it shows. `ran` is true only where you ran that command and it showed what `meets` says. `grave` is true only where, as reached here, it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
