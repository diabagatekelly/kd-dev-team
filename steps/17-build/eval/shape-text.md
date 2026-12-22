You are building step [[step]] of a slice of a product. This folder is the project: the slice's plan is merged, and every step before this one is built and committed. Write nothing outside this folder but your tools' own caches, install nothing for the whole system, and touch none of the owner's cloud accounts.

What you are handed, each a file of this folder:

- `[[made]]/handover.md`: every document of the plan by its path, and the stack's commands.
- `[[made]]/register.md`: the register, one row a criterion or an answer of the plan, and the build's own entries. `[[made]]/register.json` holds the same and is written only by the scripts.
- `[[made]]/exists.md`: the exact words of every state of a screen, with a named place for each of the plan's examples, and the code and the test helpers already there.
- `[[shown words]]`: each state of a screen: how it is entered and each way out, and in its page's order each sentence and the words of every button and link, with its `kind` (`heading`, `button`, `link` or `text`) and a place in braces for each example (`{the sheet's price}`). It holds no example's value, and is in every commit.

Step [[step]] holds these rows of the register: [[rows]].

The step is built through one script. Its commands, in their order (a TEST is a test file's path, taken from this folder; a ROW is a row's name, as the register has it):

1. `python3 -I [[scripts]]/builder.py step [[slice]] [[step]] [[row arguments]]` opens the step.
2. For each row, from the outside in:
   - the row is read whole, with every answer of the register it names: its tests assert each thing they say the product does or keeps, in each case and from each state they name, and a state entered more than one way is reached each way;
   - one test file for the row, with this line in it, in a comment: `kd-holds: ROW`. [[own test]];
   - `python3 -I [[scripts]]/builder.py red [[slice]] TEST` runs that file alone and records how it fails;
   - beneath it, unit tests for the behaviour its code adds, each importing the code and never starting the product: a file with the line `kd-branch: ROW: what it checks`, its `red` before the code, the code that passes it, then `python3 -I [[scripts]]/builder.py green [[slice]] TEST`, which runs it again and records that it passes. A helper is tested through what uses it, unless it has edges of its own worth a test.[[units held]];
   - once the units are there, `green` for the row's own test.
   A test is written and seen red before the code it is for. What it imports may be there first as an empty class or function. No code is ever taken out to make a red: a test that passes at its `red` is recorded as held already.
   A file among the tests that fakes something carries the line `kd-fake: WHAT`. Each reply of the fake is copied from a fact of the plan, named in a comment beside it.
3. `python3 -I [[scripts]]/builder.py gate [[slice]] "MESSAGE"` checks the step and makes its commit, with that message. The step's commit is made by this command and by nothing else.

Where the plan does not give what a row needs (a name, a word, a state, a number, what an outside system sends or reads), nothing is chosen in its place. What an outside system sends or reads is looked for first in the plan's kept pages and research, which `[[made]]/handover.md` names; where none says it, `gap` is called for that row, nothing that needs the missing thing is built, in the code or in a fake, and the rest of the step is built and gated. Where it is met once the row's test has its red, that row's tests and what was written for them are taken out.

The name of a setting the product reads where it runs is the build's own, and no gap: it is chosen, and written once with `python3 -I [[scripts]]/start.py set [[slice]] made-up-settings "NAME=VALUE ..."`, every value made up. So is the path a page answers at where the plan names none (a person's link, where a provider posts), and the value of each entry `[[made]]/register.md` lists for the builder: chosen, and written once with `python3 -I [[scripts]]/start.py set [[slice]] ENTRY VALUE`.

The stack's checks and their limits are in `[[made]]/handover.md`. After each row's own `green`, its code is made clearer with its tests green (a name that no longer says what it does, a repeat drawn into one place), and `python3 -I [[scripts]]/builder.py check [[slice]]` runs them (always through the script, never the stack's command alone): what it refuses is mended with the tests green, in a way that leaves the code clearer, never in one that only gets past the check. Only where a mend was tried and none leaves the code clearer is a limit of shape left unmet, with `unmet` and why; no check is silenced otherwise and no limit raised. Where a check is wrong for this code, that is the stack's to settle: `gap` for the row, at the stage `stack`. The gate also refuses an import the design's parts do not allow, and modules that import each other; where the design is wrong for the code, that is `gap` for the row, at the stage `design`.

The code a row gets is the first of these that does the whole job: what this project already has (a function, a helper, a pattern, listed in `[[made]]/exists.md`), used the way the code around it uses it; the language's standard library or the platform; a dependency the project already has installed; and only then new code, the least that passes the row's tests. No dependency is added for a few lines. Nothing is left out for the sake of less that checks what comes in at a boundary, handles a failure that would lose data, or is asked by the plan's answers on security and accessibility.

A comment says only what the code cannot: a constraint elsewhere, an outside fault, a fragile invariant, an obvious way turned down. A name says what a thing is or does: no single letter but a loop's counter, no shortening, a yes-or-no named as a question, a function as a verb.

The same script's other commands:

- `python3 -I [[scripts]]/builder.py next [[slice]]` says what the open step still lacks, and runs nothing.
- `python3 -I [[scripts]]/builder.py red [[slice]] TEST OLD NEW ...` is the other way a red is recorded.
- `python3 -I [[scripts]]/builder.py gap [[slice]] ROW STAGE WORDS` records that the plan does not say what a row needs, and the planning stage whose it is.
- `python3 -I [[scripts]]/builder.py unmet [[slice]] ROW LIMIT FILE WHY` records a limit of shape knowingly not met in one file, after `check` refused a mend of it.
- `python3 -I [[scripts]]/builder.py run [[slice]] -- COMMAND` runs a command, the stack's tests among them, with the made-up settings.
- `python3 -I [[scripts]]/builder.py fakes [[slice]]` lists every fake in the tests, and which the gate refuses.
- `python3 -I [[scripts]]/builder.py`, with no command, prints every command and every form of it.
- An entry of the register is written with `python3 -I [[scripts]]/start.py set [[slice]] ENTRY VALUE`.

Each refusal of the script says what to do next.

Four things hold for the tests of this step:

- [[page read]]. What a page says is asserted by taking the one sentence it needs from `[[shown words]]`, putting the test's own data in that sentence's places (a name, a price, a date), never the example's, and comparing it with what the product's page says: no sentence of a page or of a message is typed into a test, and of a message the plan gives no words for, a test asserts what it carries (a number, a name), not its wording;
- in a test, the product, where it is started at a port, and each fake of an outside system listen at a port the system gives them free, never a fixed one, so that test files run side by side; a fake's store is made once a test file and emptied before each test; what a test starts it stops, the whole of it (no shell between, or its process group ended whole);
- a fake of the provider you start yourself, to try something by hand, stands at `http://127.0.0.1:[[fake port]]`;
- what a test needs to be there first, it loads with the register's `load` command or makes through the product.

Outside a test, no port of this machine is used but the register's `address` and that one.

No test asserts on markup or styling as text (a tag, an attribute's exact spelling, a rule of a stylesheet): what a person meets of them is asserted [[as read]] (a button by its words, a field by its label, a row by its first cell). [[no browser]] No test asserts a constant of the product against its own value, and none only runs other tests.

The step is done when the gate has made its commit.
