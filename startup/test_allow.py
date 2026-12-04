"""The hook that lets this plugin's own scripts run without a question, and nothing else. No model."""
import io
import json
import pathlib
import shutil
import tempfile
import unittest

import allow


class Allow(unittest.TestCase):
    def setUp(self):
        self.root = pathlib.Path(tempfile.mkdtemp(prefix="allow-test-")).resolve()
        self.addCleanup(shutil.rmtree, self.root, True)
        for name in ("startup/stage.sh", "startup/audit.sh", "startup/machine.sh", "startup/source.sh", "answers/answers.py", "research/page.py",
                     "openfacts/openfacts.py", "plan/open.sh", "screens/show.py"):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_text("", encoding="utf-8")
        self.elsewhere = pathlib.Path(tempfile.mkdtemp(prefix="allow-other-")).resolve()
        self.addCleanup(shutil.rmtree, self.elsewhere, True)
        (self.elsewhere / "stage.sh").write_text("", encoding="utf-8")

    def said(self, command, tool="Bash"):
        out = io.StringIO()
        code = allow.main(json.dumps({"tool_name": tool, "tool_input": {"command": command}}), str(self.root), out)
        self.assertEqual(code, 0)
        return out.getvalue()

    def through(self, command):
        said = json.loads(self.said(command) or "{}")
        self.assertEqual(said.get("hookSpecificOutput", {}).get("permissionDecision"), "allow", command)
        self.assertEqual(said["hookSpecificOutput"]["hookEventName"], "PreToolUse")

    def left(self, command):
        self.assertEqual(self.said(command), "", command)

    def refused(self, command, **asked):
        out = io.StringIO()
        allow.main(json.dumps({"tool_name": "Bash", "tool_input": {"command": command}, **asked}), str(self.root), out)
        said = json.loads(out.getvalue() or "{}").get("hookSpecificOutput", {})
        self.assertEqual(said.get("permissionDecision"), "deny", command)
        self.assertIn("file tool", said["permissionDecisionReason"])

    def p(self, name):
        return f'"{(self.root / name).as_posix()}"'

    def test_a_script_of_the_plugin_named_by_its_full_path_goes_through(self):
        self.through(f"sh {self.p('startup/stage.sh')} report")
        self.through(f"python3 {self.p('answers/answers.py')} draw planning/slice-001")
        self.through(f"python3 -I {self.p('answers/answers.py')} next planning/slice-001")
        self.through(f"sh {self.p('startup/audit.sh')} on")
        self.through(f"python3 {self.p('screens/show.py')} start planning/slice-001")
        self.through(f"sh {self.p('startup/source.sh')} scan '/Users/someone/My Budget.xlsx' planning Work")

    def test_told_where_the_data_is_and_several_in_a_row_it_still_goes_through(self):
        self.through(f'CLAUDE_PLUGIN_DATA="/Users/someone/.claude/plugins/data/kd" sh {self.p("startup/stage.sh")} remember planning')
        self.through(f"sh {self.p('startup/audit.sh')} on; sh {self.p('startup/stage.sh')} remember planning && sh {self.p('startup/stage.sh')} report")
        self.through(f"KD_BROWSER=none python3 {self.p('answers/answers.py')} draw planning/slice-001")

    def test_its_output_may_be_cut_down_and_its_errors_joined_or_dropped(self):
        self.through(f"python3 {self.p('answers/answers.py')} draw planning/slice-001 2>&1 | tail -20")
        self.through(f"sh {self.p('startup/stage.sh')} report 2>/dev/null | grep -i -E 'next stage|open command' | head -3")
        self.through(f"sh {self.p('startup/stage.sh')} report | wc -l")

    def test_anything_else_is_left_to_the_session_and_the_user(self):
        for command in ("ls", "git status", "rm -rf planning", "curl https://example.org",
                        f"sh {self.elsewhere / 'stage.sh'} report",                       # a script that is not the plugin's
                        "sh startup/stage.sh report",                                    # not named by its full path
                        f"sh {self.p('startup/../../' + self.elsewhere.name + '/stage.sh')} report",
                        f"bash {self.p('startup/stage.sh')} report",
                        f"sh {self.p('answers/answers.py')} draw x",                       # the wrong runner for it
                        f"python3 -c 'import os' {self.p('answers/answers.py')}",
                        f"sh {self.p('startup/nothing.sh')} report"):
            self.left(command)
        self.assertEqual(self.said(f"sh {self.p('startup/stage.sh')} report", tool="Edit"), "")

    def test_a_script_of_the_plugin_beside_anything_else_is_left(self):
        own = f"sh {self.p('startup/stage.sh')} report"
        for command in (f"{own}; rm -rf planning", f"cd /tmp && {own}", f"{own} | sh", f"{own} | tee /tmp/out", f"{own} > planning/x.md",
                        f"{own} | grep x /etc/passwd", f"{own} | head -3 ~/.ssh/id_rsa", f"{own} &", f"({own})", f"{own} $(cat x)", f"{own} `cat x`",
                        f"{own} $HOME", f"X=1 {own}", f"{own}\nrm -rf planning", f"{own} <<EOF\nx\nEOF", f"for u in a b; do {own}; done", f"{own};"):
            self.left(command)

    def test_what_reaches_outside_the_project_or_runs_what_a_session_wrote_is_always_asked(self):
        for command in (f"python3 {self.p('research/page.py')} fetch https://example.org/page --to planning/slice-001/pages",
                        f"python3 -I {self.p('openfacts/openfacts.py')} run planning/slice-001 T1",
                        f"python3 {self.p('openfacts/openfacts.py')} key PAYRIGHT_KEY",
                        f"sh {self.p('plan/open.sh')} planning/slice-001",
                        f"sh {self.p('startup/audit.sh')} fetch", f"sh {self.p('startup/audit.sh')} to https://github.com/someone/records",
                        f"sh {self.p('startup/machine.sh')} create", f"sh {self.p('startup/machine.sh')} install --yes",
                        f"sh {self.p('startup/stage.sh')} report; sh {self.p('plan/open.sh')} planning/slice-001"):
            self.left(command)
        self.through(f"python3 {self.p('research/page.py')} check planning/slice-001/pages planning/slice-001/005_approach.md")
        self.through(f"python3 {self.p('openfacts/openfacts.py')} draw planning/slice-001")
        self.through(f"sh {self.p('startup/machine.sh')} where")

    def test_a_planning_document_written_through_the_shell_is_refused(self):
        # The six of the pass of decision 80, as the sessions ran them, and the ways the suite's own check names.
        for command in ("cd /tmp/x/home/cwd/planning/slice-001 && cat >> 008_answers.md <<'EOF'\n\n## A223: A payment\nEOF",
                        "cd /p; printf '\\n## The owner'\"'\"'s list, read\\n' >> planning/slice-001/009_open-facts.md 2>&1; tail -4 planning/slice-001/009_open-facts.md",
                        "cat >> planning/slice-001/006_research/payright.md <<'EOF'\n\n## Shown by a test\nEOF",
                        "cd planning/slice-001 && sed -i '/^Home of: none$/d' 010_design.md && grep -n '^## C' 010_design.md",
                        "cd planning/slice-001; sed -i 's/is being taken./was taken./' 011_screens/unknown.html; sed -i '41s/.*/Says/' 011_screens.md",
                        "cd docs/plans/slice-002/011_screens && sed -i 's/a/b/' unknown.html",
                        'printf "%s\\n" "Skipped" > "planning/slice-001/013_readiness.md"',
                        "echo '- nothing' | tee -a planning/slice-001/007_questions/kept.md",
                        "cd planning/slice-001 && echo x >> security.md",
                        "sed -i 's/| chosen |/| built |/' planning/003_slices.md",
                        "echo '# Problem' > 000_problem.md"):
            self.refused(command)
        self.refused("echo x >> kept.md", cwd="/p/planning/slice-001/007_questions")

    def test_reading_one_and_writing_any_other_file_is_left_as_it_was(self):
        for command in ("cat planning/slice-001/008_answers.md | head -5; ls planning > /tmp/list.txt",
                        "grep -n '^## A' planning/slice-001/008_answers.md 2>/dev/null",
                        "sed -n '1,40p' planning/slice-001/010_design.md",
                        "echo '# Notes' > docs/001_intro.md", "echo x >> README.md", "echo x > security.md",
                        "npm test > out.html 2>&1", "sed -i 's/a/b/' src/app.html",
                        "diff planning/slice-001/008_answers.md /tmp/before.md > /tmp/changed.txt"):
            self.left(command)
        self.through(f"python3 {self.p('answers/answers.py')} draw planning/slice-001 2>/dev/null")

    def whole(self, path):
        out = io.StringIO()
        allow.main(json.dumps({"tool_name": "Write", "tool_input": {"file_path": str(path), "content": "# New\n"}}), str(self.root), out)
        return json.loads(out.getvalue() or "{}").get("hookSpecificOutput", {})

    def test_a_document_changed_in_place_is_not_written_again_whole(self):
        slice_ = self.elsewhere / "plans" / "slice-001"
        (slice_ / "007_questions").mkdir(parents=True)
        for name in ("008_answers.md", "009_open-facts.md", "010_design.md", "007_questions/kept.md"):
            (slice_ / name).write_text("# Open facts\n\n## T1: Sorted earlier\nAnswer: A904\nHow: later\nResult: open\n", encoding="utf-8")
            said = self.whole(slice_ / name)
            self.assertEqual(said.get("permissionDecision"), "deny", name)
            self.assertIn("Edit tool", said["permissionDecisionReason"])

    def test_one_not_there_yet_or_skipped_and_any_other_file_is_written_as_before(self):
        slice_ = self.elsewhere / "plans" / "slice-001"
        slice_.mkdir(parents=True)
        self.assertEqual(self.whole(slice_ / "009_open-facts.md"), {})                 # not there yet
        (slice_ / "008_answers.md").write_text("Skipped at the user's word, 2026-12-04.\n", encoding="utf-8")
        self.assertEqual(self.whole(slice_ / "008_answers.md"), {})                    # a stage skipped, taken up again
        for name in ("011_screens.md", "004_slice.md", "notes.md"):
            (slice_ / name).write_text("a\n" * 40, encoding="utf-8")
            self.assertEqual(self.whole(slice_ / name), {}, name)

    def test_what_is_not_a_question_it_can_read_lets_nothing_through(self):
        out = io.StringIO()
        self.assertEqual(allow.main("not json", str(self.root), out), 0)
        self.assertEqual(allow.main(json.dumps({"tool_name": "Bash"}), str(self.root), out), 0)
        self.assertEqual(allow.main(json.dumps({"tool_name": "Bash", "tool_input": {"command": "sh x"}}), "", out), 0)
        self.assertEqual(out.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
