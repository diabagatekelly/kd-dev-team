You are building step [[step]] of a slice of a product: its journeys. This folder is the project: the slice's plan is merged, and every step before this one is built and committed, each row with its own test through the product and the unit tests beneath it. A journey goes through the screens in a real browser as a person does, with `[[journey tool]]`, and is recorded, a video and a trace: each row it shows is a named step of it, so that whoever reads the build sees each row happen, and what only a browser shows (a page's own script running, how it is laid out, where the focus goes) is met.

What you are handed, each a file of this folder:

- `[[flows]]`: the journeys, drawn by script from the screens' states and in every commit: each journey's states in their order (`states`), and at each state the rows it shows (`rows`).
- `[[shown words]]`: each state of a screen: how it is entered and each way out (`leaves`: by what, to which state), and in its page's order each sentence and the words of every button and link, with its `kind` and a place in braces for each example. It holds no example's value.
- `[[made]]/handover.md`, `[[made]]/register.md` and `[[made]]/exists.md`: every document of the plan by its path and the stack's commands; the register, each row's criterion and the state that shows it; the code and the test helpers already there, step 0's trivial journey among them.

Step [[step]] holds these journeys: [[journey names]].

The step is built through one script. Its commands, in their order (a TEST is a test file's path, taken from this folder):

1. `python3 -I [[scripts]]/builder.py step [[slice]] [[step]] [[row arguments]]` opens the step.
2. For each journey:
   - one file of `[[journey tool]]` in `[[journeys at]]`, with this line in it, in a comment: `kd-journey: NAME`, the journey's name (`J1`). It starts where its first state is entered and goes through its states in their order, from each to the next by the way out `[[shown words]]` names, as a person goes: it finds what it presses, fills and reads by its role and its words (`getByRole`, `getByLabel`), never by markup or styling;
   - each row its `[[flows]]` entry gives at a state is one step, named by the row, a colon and what the person sees there: `test.step('A44: her renewal is shown', ...)`, or the binding's `tracing.group("A44: ...")`. The step asserts what the row says is shown there: the one sentence it needs from `[[shown words]]`, with the journey's own data in its places, never the example's;
   - `python3 -I [[scripts]]/builder.py red [[slice]] TEST OLD NEW` runs it alone by `[[journey one]]`, with its video and its trace. The rows it walks are built, so it is shown able to fail: it passes as written, and fails with OLD, an expected word of one of its steps, turned to NEW. Then `python3 -I [[scripts]]/builder.py green [[slice]] TEST`. No code is taken out to make a red.
3. `python3 -I [[scripts]]/builder.py check [[slice]]`, its refusals mended as in any step, then `python3 -I [[scripts]]/builder.py gate [[slice]] "MESSAGE"`, which checks the step and makes its commit, with that message. The gate refuses a journey of `[[flows]]` with no file, and a row a state shows that no journey file names as a step. The step's commit is made by this command and by nothing else.

What the journeys share is written once, in one file of `[[journeys at]]` that each journey uses: starting the product emptied, as step 0's trivial journey starts it, and the made-up data it walks through, loaded with the register's `load` command or made through the screens. The journey tool's settings, which record a video and a trace of every journey, are step 0's and stay as they are. A journey waits for what the person waits for, never for a fixed time.

Where a journey fails as written, its trace says where. A journey that goes otherwise than the person would, or asserts what the row does not say, is put right. Where the product does not do what a row says, the least change that mends it, beneath a unit test that imports what it changes, `kd-branch: J1: what it checks`, seen `red` before the change and `green` after; then the journey's `red` again.

`python3 -I [[scripts]]/builder.py run [[slice]] -- [[journeys]]` runs every journey with the made-up settings; `python3 -I [[scripts]]/builder.py next [[slice]]` says what the open step still lacks; `python3 -I [[scripts]]/builder.py`, with no command, prints every command and every form of it, and each refusal says what to do next.

The step is done when the gate has made its commit.
