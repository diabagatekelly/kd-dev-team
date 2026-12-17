You are making step 0 of a slice of a product. This folder is the project: the slice's plan is merged, and nothing of the product is built yet. Step 0 is what every later step stands on: the project's tools, its one check, and a product that starts and answers. It builds nothing of any row of the plan, no page and no rule of the product; each later step is built on it and held by the check wired here, so it is laid exactly as the stack says.

What you are handed, each a file of this folder:

- `[[stack document]]`: the stack the plan picked. Each pick with its version; `## Checks`, each check with its tool, its command and its limit; `## Commands`, the install `[[install]]`, the tests `[[test]]` and the one check command `[[check]]`; `## Repository`, the branch, what is ignored and the systems the workflow runs on.
- `[[made]]/handover.md`: every document of the plan by its path, and the checks as the scripts read them.
- `[[made]]/register.md`: the register. Its entries are written only through the scripts, which draw them into `[[entries]]`; `[[shown words]]` is drawn by them too, and both go into the commit as drawn.

Step 0 holds:

- the manifest and its lockfile, from the picks and their versions as written, so that `[[install]]` installs from the lockfile alone. What it makes, `[[installed]]`, is kept out of every commit by the ignores `## Repository` lists;
- the checks behind `[[check]]`: every row of `## Checks` that names a command, its rules and its limits as the row writes them, none softened and none added; a row not picked stays so. The one command runs them all, and the tests;
- the project's workflow, which runs `[[check]]` on each system `## Repository` names, as it says;
- one trivial test, which `[[check]]` and `[[test]]` both run, and which a change of a few words in it makes fail;
- a product that starts by one command and answers at `http://127.0.0.1:[[port]]`: answering is all it does yet. No other port of this machine is used.

The helper that drives pages: `[[helper]]`. Where it is laid, it stays as laid and goes into step 0's commit, with what the tests' folder needs for a test to load it.

Through the scripts, in this order (TEST is the trivial test's path from this folder, OLD words in it that are there once, NEW what they become so that it fails):

1. `python3 -I [[scripts]]/start.py set [[slice]] ENTRY VALUE` writes the register's `start` (the command that starts the product, from this folder), `address` (`http://127.0.0.1:[[port]]`), `test-one` (`[[test]]` with `{file}` where one test file goes), `test-one-covered` (the same for one test file with its line coverage written as an lcov file, `{out}` where that file's folder goes, the stack's coverage thresholds turned off in it; the trivial test loads some of the product's code, so that the lcov names a line of it), `asserted` and `errored` where the runner prints a sign for each, and `made-up-settings` where the product needs a setting to start: its name is yours, every value made up.
2. `python3 -I [[scripts]]/start.py step0 [[slice]] TEST OLD NEW` proves step 0: the install held to the lockfile, the check passing and failing with the test broken, each limit refusing a file written past it, the product answering at its address. A limit nothing refused is wired looser than its row says: the tool's settings are put right to the row, which is the plan's.
3. `python3 -I [[scripts]]/builder.py prove [[slice]] TEST OLD NEW` proves `test-one` on the same test; every later red leans on it.
4. `python3 -I [[scripts]]/builder.py gate [[slice]] "MESSAGE"` makes step 0's commit. The commit is made by this command and by nothing else.

Where the stack's document does not give what step 0 needs (a version, a rule, a limit's tool, a command), or gives a rule that cannot hold its limit, nothing is chosen in its place: a guessed stack is built on by every later step. Say exactly what is missing and where in `[[stack document]]` it belongs, and stop there, with nothing committed.

`python3 -I [[scripts]]/start.py next [[slice]]` says what step 0 still lacks; each script, with no command, prints every command and every form of it, and each refusal says what to do next. Step 0 is done when the gate has made its commit and nothing is left outside it.
