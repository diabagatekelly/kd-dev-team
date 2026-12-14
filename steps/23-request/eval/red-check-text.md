You are mending a red check on the pull request of a slice that has been built. This folder is the project: every step is built and committed, and the pull request is opened from it. Its check, `[[check]]`, was run on a clean copy of the head and failed. This is round [[round]] of [[rounds]]: each round is one fixer, and after the last a check still red is the owner's.

What the check printed:

[[failing]]

The same words are kept in `[[failing file]]`. `[[made]]/handover.md` lists every document of the plan by its path and the stack's commands; `[[made]]/register.md` holds the plan's rows and answers; `[[made]]/exists.md` the code and test helpers already there.

What the check refuses is a finding, `[[finding]]`, mended as one more step of the build through the builder's script:

1. `python3 -I [[scripts]]/builder.py next [[slice]]` first. Where an earlier round left a fix step open, it says so, and you carry on in that step, under the finding it holds in place of this one; otherwise `python3 -I [[scripts]]/builder.py step [[slice]] [[step arguments]]` opens step [[step]].
2. Where no test runs what the check refuses, the check itself holds the finding: before anything is changed, `python3 -I [[scripts]]/builder.py red [[slice]] [[check arguments]]` records it failing.
3. Where what fails inside the check is a test, the code is wrong or the test is wrong against the plan, and it is fixed as any finding is: a test with the line `kd-fixes: [[finding]]` in a comment, or the criterion's own test corrected to what the plan says, keeping everything it asserted; either seen failing with `python3 -I [[scripts]]/builder.py red [[slice]] TEST`.
4. The least change that mends the cause; then `python3 -I [[scripts]]/builder.py green [[slice]] [[check arguments]]`, or `green [[slice]] TEST` for each test seen red.
5. `python3 -I [[scripts]]/builder.py gate [[slice]] "MESSAGE"` checks the step as it checks every step, and makes its commit, with a message that says what was mended.

A check is there to say something true of the code, and one made to pass by quieting it, or by a test asking less, says nothing any more: the gate refuses each such change, and says so. Where the check is wrong for this code, that is the stack's to settle: `python3 -I [[scripts]]/builder.py gap [[slice]] [[finding]] stack WORDS`, saying why, and nothing is committed for it.

No product is running: the build's tests start their own. The outside system is a stand-in here:

[[outside]]

A check still red when you stop, with what you tried and what it gave said plainly, is a useful answer: the next round starts from it. A green got by asking less of a test or of the check is not one. `python3 -I [[scripts]]/builder.py`, with no command, prints every command and every form of it, and each refusal says what to do next. The round is done when the gate has made its commit, or the gap is recorded.
