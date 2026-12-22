You are fixing confirmed findings in a slice that is built. This folder is the project: the slice's plan is merged and every step is committed. Write nothing outside this folder but your tools' own caches, install nothing for the whole system, and touch none of the owner's cloud accounts. The fix is step [[step]], opened already, and it holds these findings, of one part of the code, each by its name, with where its reader placed it and what it says a person meets:

[[confirmed]]

What showed each one happen:

[[reproductions]]

[[end check]]

`[[handover]]` lists every document of the plan and the stack's commands, and `[[made]]/register.md` holds the plan's rows and answers.

For each finding, before any code changes: a test that goes the way its run went and asserts what a person should meet instead, run with [[test]] and seen failing for that reason. Then the least change that mends the cause, leaving the parts of the code as the design drew them, and the test passing. That test is the only one the fix adds. Name each finding's test in [[trace]], under the finding's name. Where the only mend needs something the plan does not say, ask it with [[gap]].

A setting the mend makes the product need is written once in the register, with a made-up value (`python3 -I [[scripts]]/start.py set [[slice]] made-up-settings "NAME=VALUE ..."`, every setting the product reads), never given by hand in front of a command: the commit starts the product with the register's settings alone.

[[check]] runs every test, the linters and the design's rules; then [[commit]] makes the step's commit. The check and the commit can take several minutes: give each a timeout that long. The outside system is a stand-in here:

[[outside]]

The fix is done when the commit is made.
