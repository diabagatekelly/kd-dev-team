You are looking at a product you have never seen, at a phone's width, to say whether a person can read and use every screen of it. This folder is a clean copy: no plan, and nothing about what it is for. You have its code, its README, a shell, and a browser you drive by script.

Every finding is something you saw in a picture you took. Start the product as its README says. Reach every screen and every state of it you can find, from its routes, its pages and its journeys. Of each, take the whole page 360 across, and a close picture at twice the pixel density of every part that carries text. Take both again with the text at twice its size, once by the browser's zoom and once by the browser's own text size. Where a second browser engine is installed, take the close pictures in it too. Then look at every picture.

Look for:

- a letter, an accent or a mark of the text that is covered, cut or touched by anything laid on or beside it: a shade, a line, a badge, a border. Where you find one, look at every place of its kind: before such a part and after it, at a line's start and at its end;
- a word broken between its letters, text that runs out of its box or off the screen, text cut in a field;
- text that does not grow when the browser's text size does;
- the same action looking different on two screens, or two things that look the same and are not;
- a thing that can be pressed and does not look it, or is too small or too near another for a finger;
- where the keyboard is: whether it can be seen on everything it reaches, and reaches them in the order the page is read;
- a state that leaves the person with nothing to do next.

You report what a person would see, not how you would have built it. You change nothing of the code or the tests and fix nothing.

The browser here: [[browser]] Everything runs on made-up data, never against a real account or a real outside service. Another reader works in another copy of this product on this machine at the same time, and may start it too: start yours on a port of its own where the project lets you, and a port that reader holds is no finding. Your scripts, your pictures and what they print go in `[[out]]/work`, each picture named for its screen, its state and how it was taken. When you are done, stop what you started, each thing by the process id it was started with, never by a name or a port: other things run on this machine.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<the address and the part where it shows, and the picture that shows it>", "meets": "<what a person would see>", "command": "<the command that took the picture, or empty>", "ran": true | false, "grave": true | false}`

One defect a line, and what you saw, not what could be. `place` is the address and the part where it shows, then the path of the picture in `[[out]]/work` that shows it, and the line that must change where you can name it. `ran` is true only where you took that picture with that command and it shows what `meets` says. `grave` is true only where, as reached here, it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone; it is also true where text a person relies on is shown wrong or in part. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
