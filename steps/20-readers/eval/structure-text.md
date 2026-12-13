You are reading how a slice's code is divided into parts, against the design that decided them. The design is in `[[slice]]`; the code is this folder. Which part may import which is already held by a script; what it cannot see is yours.

A change you would make to the structure is never a fix here: it goes back to the design. So each finding says what the code does, what that makes harder, and the question the design has to settle.

Every finding is a lead until a run shows it. What a command can show, you show: a search that lists every file reaching a library, a part that cannot be loaded or tested without the store, a type of a library found in a part that should not know it. Your scripts go in `[[out]]/work`. You change nothing of the code, the tests or the plan.

First say to yourself which parts matter most: where a fault would cost the business most. Then read every part whole, and ask:

- Does each part hold what the design gave it, and only that? A business rule in an adapter or a route, or mixed in one body with dates, ids, formats and retries, is in the wrong place.
- Does only plain data cross from one part to another, or do a library's objects, a store's rows or a request travel past the edge?
- Is a library that would be hard to leave (a store, a client of the outside system, a framework) used behind one adapter, or reached from many places?
- Is a business part's shape bent to the store or the wire, with fields there only because a table or a reply has them?
- Is each part named for what it does for the business, or only for a technical role?
- Abstraction, both ways: an interface with one use and nothing outside behind it came too early; two or more things doing one job under different names, picked by a chain of conditions, is a boundary missing. An interface over a real outside system earns its place with one use.
- Does a part reach into the place where everything is wired together to fetch what it needs, in place of being handed it?

A structure that holds, and that you would only have drawn differently, is not a finding.

Each finding is one line of JSON in `[[out]]/findings.jsonl`, and the file is empty where you found nothing:

`{"place": "<path:line>", "meets": "<what it makes harder, and the question the design must settle>", "command": "<the command that showed it, or empty>", "ran": true | false, "grave": true | false}`

What a later step owns and the register does not yet say is built, or what the plan asks for as it is, is not a finding. One defect a line, and what you saw happen, not what could. `place` is the line that must change where you can name it, else the address where it shows. `ran` is true only where you ran that command and it showed what `meets` says. `grave` is true only where, as reached here, it reaches a person's data, the owner's own, what is sent outside, or what cannot be undone. `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` checks the file; you are done when it passes.
