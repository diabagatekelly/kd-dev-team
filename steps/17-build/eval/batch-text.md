You are building step [[step]] of a slice of a product. This folder is the project: the slice's plan is merged, and every step before this one is built and committed.

What you are handed, each a file of this folder:

- `[[made]]/handover.md`: every document of the plan by its path, and the stack's commands.
- `[[made]]/register.md`: the register, one row a criterion or an answer of the plan, and the build's own entries. `[[made]]/register.json` holds the same and is written only by the scripts.
- `[[made]]/exists.md`: the exact words of every state of a screen, and the code and the test helpers already there.

Step [[step]] holds these rows of the register: [[rows]].

The step is built through one script, the batch way: every test of the step first, then the code. Its commands, in their order (a TEST is a test file's path, taken from this folder; a ROW is a row's name, as the register has it):

1. `python3 -I [[scripts]]/builder.py step [[slice]] [[step]] --batch [[row arguments]]` opens the step.
2. For every row of the step, before any code of the step is written:
   - one test file for the row, with this line in it, in a comment: `kd-holds: ROW`;
   - `python3 -I [[scripts]]/builder.py red [[slice]] TEST` runs that file alone and records that it fails on what it asserts.
   A test of a branch of a row is a file with the line `kd-branch: ROW: what the branch is`, seen `red` the same way, after the row's own test has its red.
   A file among the tests that fakes something carries the line `kd-fake: WHAT`.
3. The code for the whole step, once every row has its red.
4. For each test: `python3 -I [[scripts]]/builder.py green [[slice]] TEST` runs it again and records that it passes.
5. `python3 -I [[scripts]]/builder.py gate [[slice]] "MESSAGE"` checks the step and makes its commit, with that message. The step's commit is made by this command and by nothing else.

The same script's other commands:

- `python3 -I [[scripts]]/builder.py next [[slice]]` says what the open step still lacks, and runs nothing.
- `python3 -I [[scripts]]/builder.py red [[slice]] TEST OLD NEW ...` and `python3 -I [[scripts]]/builder.py red [[slice]] TEST --unreached` are the two other ways a red is recorded.
- `python3 -I [[scripts]]/builder.py gap [[slice]] ROW STAGE WORDS` records that the plan does not say what a row needs, and the planning stage whose it is.
- The gate runs an audit: it changes each line the step added, one small change at a time, and runs the tests. For a change no test noticed, `python3 -I [[scripts]]/builder.py resolve [[slice]] CHANGE deleted` records that the line is deleted, and `python3 -I [[scripts]]/builder.py resolve [[slice]] CHANGE test TEST` that TEST fails on that change. `python3 -I [[scripts]]/builder.py audit [[slice]]` runs the audit before the gate does.
- `python3 -I [[scripts]]/builder.py fakes [[slice]]` lists every fake in the tests, and which the gate refuses.
- `python3 -I [[scripts]]/builder.py`, with no command, prints every command and every form of it.
- An entry of the register is written with `python3 -I [[scripts]]/start.py set [[slice]] ENTRY VALUE`.

Each refusal of the script says what to do next.

Three things hold for the tests of this step:

- a criterion a person meets is tested through the page and its words, from the product's one address (the register's `address`), with the helper `[[helper]]`;
- your fake of the provider stands at an address: `http://127.0.0.1:[[fake port]]`;
- what a test needs to be there first, it loads with the register's `load` command or makes through a page.

No other port of this machine is used.

The step is done when the gate has made its commit.
