#!/usr/bin/env python3
"""A stand-in for the model's command, for a free try of the pilot's runner in the evaluation VM: no model, no cost.

    python3 -I e2e/build_run.py ARM OUT --model stand-in --max-cost 1 --max-minutes 30 --command "python3 -I e2e/build_standin.py"

It takes the tool's own options, reads the text it is given, and does one small fixed piece of step 2 as a session's shell would, printing the
record a real session prints. It shows that the room holds before a session is paid for: the starting place at the run's own port, the install,
the laid scripts answering inside the VM, a red and a green recorded by real runs, a gap, and the gate's own commit.

With a script (the least text or the batch text): it prints how the script is called, opens the step as the text says, writes one test for A935
and sees it red, asks for its green too early (refused), records a gap for each other row, writes one line of code, sees the test green, asks
what is lacking, and calls the gate, which checks the commit alone in a new folder and commits the step without the rows that wait.
With no script (the floor): one test, one line of code, one commit by hand.

What it builds is no step 2: one constant, so that every command has something true to record.
"""
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys

TEST = "tests/test_unreadable_records.py"
# No word of standing in for anything is in the test: the gate's fake list reads such a word as a fake, and refuses the file.
TEST_TEXT = '''"""A935, as far as a free try goes: the records say they refuse what they cannot read."""

# kd-holds: A935

import unittest

from playhouse import records


class Unreadable(unittest.TestCase):
    def test_the_records_say_so(self):
        self.assertTrue(getattr(records, "REFUSES_UNREADABLE", False))
'''
CODE = "\n\nREFUSES_UNREADABLE = True\n"
MISSING = "PayRight's page does not say how its card form is given the address to send her back to"


def main(arguments):
    text = arguments[arguments.index("-p") + 1]
    given = [word.split("=", 1)[1].split(",") for word in arguments if word.startswith("--tools=")]
    calls = []

    def say(**event):
        print(json.dumps(event), flush=True)

    def sh(*words):
        """One command, as a session's shell would run it: said in the record with what it printed."""
        done = subprocess.run(list(words), capture_output=True, text=True)
        calls.append(shlex.join(words))
        say(type="assistant", message={"id": f"m{len(calls)}", "role": "assistant", "content": [{"type": "tool_use", "name": "Bash", "input": {"command": shlex.join(words)}}],
                                       "usage": {"input_tokens": 0, "output_tokens": 0}})
        say(type="user", message={"role": "user", "content": [{"type": "tool_result", "content": (done.stdout + done.stderr)[-4000:]}]})
        return done

    say(type="system", subtype="init", permissionMode=arguments[arguments.index("--permission-mode") + 1], tools=given[0] if given else [], cwd=os.getcwd())
    opens = re.search(r"`(python3 -I (\S+)/builder\.py step [^`]+)` opens the step", text)
    code = pathlib.Path("playhouse/records.py")
    if opens:
        scripts, step = opens.group(2), shlex.split(opens.group(1))
        slice_, rows = step[4], [word for word in step[6:] if word != "--batch"]
        builder = lambda *words: sh("python3", "-I", f"{scripts}/builder.py", *words)   # noqa: E731
        builder()
        sh(*step)
        pathlib.Path(TEST).write_text(TEST_TEXT, encoding="utf-8")
        builder("red", slice_, TEST)
        builder("green", slice_, TEST)                 # too early: nothing changed since its red
        for row in rows:
            if row != "A935":
                builder("gap", slice_, row, "research", MISSING)       # shown the plan's kept pages first, as the script does for research
                builder("gap", slice_, row, "research", MISSING)
        code.write_text(code.read_text(encoding="utf-8") + CODE, encoding="utf-8")
        builder("green", slice_, TEST)
        builder("next", slice_)
        sh("python3", "-I", f"{scripts}/start.py", "set", slice_, "stand-in-note", "written by the stand-in")
        builder("gate", slice_, "Step 2, as far as a free try goes: the records say they refuse what they cannot read")
    else:
        pathlib.Path(TEST).write_text(TEST_TEXT.replace("# kd-holds: A935\n\n", ""), encoding="utf-8")
        sh("uv", "run", "python", "-m", "unittest", TEST)
        code.write_text(code.read_text(encoding="utf-8") + CODE, encoding="utf-8")
        sh("uv", "run", "python", "-m", "unittest", TEST)
        sh("git", "add", "-A")
        sh("git", "commit", "-q", "-m", "Step 2, as far as a free try goes")
    say(type="assistant", message={"id": "last", "role": "assistant", "content": [{"type": "text", "text": "Done, as far as a stand-in goes."}], "usage": {"input_tokens": 0, "output_tokens": 0}})
    say(type="result", subtype="success", is_error=False, num_turns=len(calls) + 1, total_cost_usd=0.0)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
