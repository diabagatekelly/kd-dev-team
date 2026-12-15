You are fixing confirmed findings in a slice that has been built. This folder is the project: the slice's plan is merged and every step is built and committed. The fix is one more step of the build, step [[step]], made through the builder's script as any step is.

The findings, each by its name, with where its reader placed it and what it says a person meets:

[[confirmed]]

What showed each one happen:

[[reproductions]]

No way to mend them is handed: what a finding says a person meets, and the run that showed it, are what you have. `[[made]]/handover.md` lists every document of the plan by its path and the stack's commands; `[[made]]/register.md` holds the plan's rows and answers; `[[made]]/exists.md` the code and test helpers already there.

1. `python3 -I [[scripts]]/builder.py step [[slice]] [[step arguments]]` opens the step.
2. For each finding, before any code is changed: its reproduction made a test, a file with this line in a comment: `kd-fixes: FINDING`. It asserts what a person should meet where the finding says what they met, going the way the run went: through the running product with the helper `[[helper]]` where a person meets it, by importing the code where none does, and taking what a page says from `.kd/shown-words.json` as the build's other tests do. A sentence of a page is the one sentence of that file with the test's own data in its places, never typed into the test; of a log line or a message the plan gives no words for, the test asserts what it carries (a reference, a number), not its wording. Nothing of markup or styling is asserted as text (a tag, an attribute's exact spelling, a rule of a stylesheet): what a person meets of them is asserted through the helper, and where the defect is one only a browser shows (a style, a size) the test holds the one property the finding names and no more of the rule. A finding has one test, which takes what an earlier test already holds from a helper they share and does not write it again, and no test only runs other tests. `python3 -I [[scripts]]/builder.py red [[slice]] TEST` records it failing on the build as it stands; that red is what shows the test holds the fault.
3. Where a criterion's own test should have caught the finding, it is corrected to catch it, keeping everything it asserted, and seen `red` too.
4. The fix, the least change that mends the cause the finding's run points to; then `python3 -I [[scripts]]/builder.py green [[slice]] TEST` for each test seen red, and `python3 -I [[scripts]]/builder.py check [[slice]]`, its refusals mended as in any step.
5. `python3 -I [[scripts]]/builder.py gate [[slice]] "MESSAGE"` checks the step as it checks every step, and makes its commit, with a message that says what was fixed.

A fix mends what a person met and leaves the parts of the code as the design drew them. Where the only mend would move what a part holds, or needs something the plan does not give (a word, a state, a number, what the outside system does), nothing is chosen in its place: `python3 -I [[scripts]]/builder.py gap [[slice]] FINDING STAGE WORDS` for that finding, naming the stage whose it is (`design` for the parts, `research` for the outside system), and the rest is fixed and gated.

No product is running: the build's tests start their own with the helpers `[[made]]/exists.md` lists, and a reproduction's test does the same. Where you start one to see a fault happen again, stop it by the process id it was started with; the outside system is a stand-in here:

[[outside]]

`python3 -I [[scripts]]/builder.py next [[slice]]` says what the open step still lacks; `python3 -I [[scripts]]/builder.py`, with no command, prints every command and every form of it, and each refusal says what to do next. The fix is done when the gate has made its commit.
