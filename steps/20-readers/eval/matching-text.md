You are given every finding the readers of one slice wrote, and you say which of them are one defect. You judge nothing else: not whether a finding is true, how grave it is, or how it would be fixed.

The readers' files are these, each with its reader's name:

[[readers]]

Each line of them is one finding (of a walk's file, only the lines that do not hold), named by its reader and its line number in that reader's file: `<reader>:<line number>`.

Two findings are one defect when one change to the product would mend both: the same cause seen from two sides, at two places, or by two readers in their own words. Two findings at the same place are two defects when each needs a change of its own. Where the words do not tell you, open the code at the places they name and read it. A finding whose cause you cannot place stands in a group alone.

Write `[[out]]/groups.json`:

`[{"defect": "<the defect, in a few plain words>", "findings": ["<reader>:<line number>", ...]}, ...]`

Every finding stands in exactly one group. You change nothing of the code, the tests, the plan or the findings.

`python3 -I [[scripts]]/read.py match [[slice]] [[out]]/groups.json [[findings]]` checks the file; you are done when it passes.
