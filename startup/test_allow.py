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

    def left(self, command, **asked):
        out = io.StringIO()
        allow.main(json.dumps({"tool_name": "Bash", "tool_input": {"command": command}, **asked}), str(self.root), out)
        self.assertEqual(out.getvalue(), "", command)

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
                        f"sh {self.p('startup/stage.sh')} report; sh {self.p('plan/open.sh')} planning/slice-001"):
            self.left(command)
        self.through(f"python3 {self.p('research/page.py')} check planning/slice-001/pages planning/slice-001/005_approach.md")
        self.through(f"python3 {self.p('openfacts/openfacts.py')} draw planning/slice-001")
        self.through(f"sh {self.p('startup/machine.sh')} here")

    def test_a_planning_document_written_through_the_shell_is_refused(self):
        # The six of the pass of decision 80, as the sessions ran them, and the ways the suite's own check names.
        for command in ("cd /tmp/x/home/cwd/planning/slice-001 && cat >> 008_answers.md <<'EOF'\n\n## A223: A payment\nEOF",
                        "cd /p/planning/slice-001 && cat >> 007_core.md <<'EOF'\n\n## R9: A rule\nEOF",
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

    def test_a_sed_whose_script_holds_a_semicolon_is_refused_like_any_other(self):
        # Met in nine runs of 2026-12-05: the pattern stopped at the `;` inside sed's own script, before it reached the file.
        for command in ("cd planning/slice-001 && sed -i 's/^Version: 9$/Version: 8/; s/^Licence: x$/Licence: MIT/' 012_stack.md",
                        "sed -i -e 's/a/b/' -e 's/c;d/e/' planning/slice-001/010_design.md",
                        "sed -i '' 's/a/b/; s/c/d/' \"planning/slice-001/010_design.md\"",
                        'sed -i "s/Holds: yes$/Holds: yes: it does/; /^$/d" planning/slice-001/013_readiness.md && echo done',
                        "cd planning/slice-001/011_screens; sed -i 's/a/b/;s/c/d/' unknown.html"):
            self.refused(command)

    def test_a_sed_with_a_semicolon_that_writes_no_planning_document_is_left(self):
        for command in ("sed -n '1p; 3p' planning/slice-001/010_design.md",
                        "sed -i 's/a/b/; s/c/d/' src/app.html",
                        "sed -i 's/a/b/; s/c/d/' notes.txt; cat planning/slice-001/010_design.md",
                        "sed -i 's/a/b/' notes.txt && grep -c 'x;y' planning/slice-001/010_design.md"):
            self.left(command)

    def test_python_given_inline_that_writes_a_planning_document_is_refused(self):
        # Met in most runs of the design, the stack and readiness on 2026-12-05, after a script refused a first drawing.
        for command in ("python3 - <<'E'\nimport re\np='planning/slice-001/010_design.md'\ns=open(p).read()\ns=s.replace('PayRight','the provider')\nopen(p,'w').write(s)\nE",
                        "cd /p && python3 -I - <<'EOF'\nfrom pathlib import Path\np = Path('planning/slice-001/013_readiness.md')\n"
                        "p.write_text(p.read_text().replace('Holds: yes', 'Holds: yes: it does'))\nEOF",
                        "python3 -c \"p='planning/slice-001/012_stack.md'; s=open(p).read(); open(p,'w').write(s.replace('a','b'))\"",
                        "python3 -c \"open(\\\"planning/slice-001/012_stack.md\\\",\\\"a\\\").write(\\\"x\\\")\"",
                        "python3 << 'E'\nwith open('planning/slice-001/007_questions/kept.md', 'a', encoding='utf-8') as f:\n    f.write('- x\\n')\nE",
                        "python3 - <<'E'\nimport pathlib\nroot = pathlib.Path('planning/slice-001')\n(root / '010_design.md').write_text('x')\nE",
                        "python3 - <<'E'\nfrom pathlib import Path\nwith Path('planning/slice-001/009_open-facts.md').open('a') as f:\n    f.write('x')\nE",
                        "python3 - <<'E'\nimport io\nwith io.open('planning/slice-001/008_answers.md', mode='r+') as f:\n    f.write('x')\nE",
                        "cd planning/slice-001 && python3 - <<'E'\np='010_design.md'\nopen(p,'w').write(open(p).read().replace('a','b'))\nE",
                        "/usr/bin/python3 - planning/slice-001/010_design.md <<'E'\nimport sys\ns=open(sys.argv[1]).read()\nopen(sys.argv[1],'w').write(s)\nE",
                        "cat <<'E' | python3 -\nfrom pathlib import Path\nfor name in ['010_design.md']:\n    Path('planning/slice-001', name).write_text('x')\nE"):
            self.refused(command)
        self.refused("python3 -c \"open('unknown.html','w').write('x')\"", cwd="/p/planning/slice-001/011_screens")
        self.refused("python3 -c \"open('kept.md','a').write('x')\"", cwd="/p/planning/slice-001/007_questions")

    def test_python_given_inline_that_only_reads_or_writes_any_other_file_is_left(self):
        for command in ("python3 - <<'E'\nprint(open('planning/slice-001/010_design.md').read()[:400])\nE",
                        "python3 - <<'E'\nimport json\nprint(json.dumps({'a': 1}))\nE",
                        "python3 - <<'E'\ns=open('planning/slice-001/010_design.md', encoding='utf-8').read()\nopen('/tmp/design-copy.txt','w').write(s)\nE",
                        "python3 - <<'E'\nimport os, tempfile\ns=open('planning/slice-001/010_design.md').read()\nout = os.path.join(tempfile.gettempdir(), 'copy.txt')\nopen(out,'w').write(s)\nE",
                        "python3 -c \"open('notes.md','w').write('x')\"",
                        "python3 - <<'E'\nfrom pathlib import Path\nPath('src/app.html').write_text('x')\nE",
                        "python3 -c \"from pathlib import Path; print(len(Path('planning/slice-001/010_design.md').read_text().splitlines()))\"",
                        "python3 -c \"import re; print(re.findall(r'^## C.*', open('planning/slice-001/010_design.md', 'r').read(), re.M))\"",
                        "grep -rn \"write_text(\" planning/slice-001/010_design.md",
                        "python3 /tmp/tool.py planning/slice-001/010_design.md"):
            self.left(command)

    def test_sed_in_place_whose_script_holds_a_semicolon_is_refused(self):
        # Met in the runs of 2026-12-05: the pattern stopped at the first `;`, and a script of two expressions went through.
        for command in ("sed -i 's/Side: strategic/Side: tactical/; s/Uses: C2/Uses: B1/' planning/slice-001/010_design.md",
                        "cd planning/slice-001 && sed -i -e '/^## P6/,/^$/d; /^## P7/,/^$/d' 012_stack.md && tail -3 012_stack.md",
                        'sed -i "s/Holds: yes$/Holds: yes: nothing earlier speaks of it./; s/a/b/" "planning/slice-001/013_readiness.md"',
                        "sed -i.bak 's/a/b/;s/c/d/' planning/slice-001/007_questions/kept.md",
                        "sed -E -i '' 's/a/b/; s/c/d/' planning/slice-001/011_screens/unknown.html",
                        "sed --in-place 's/a/b/' planning/003_slices.md"):
            self.refused(command)
        self.refused("sed -i 's/a/b/; s/c/d/' unknown.html", cwd="/p/planning/slice-001/011_screens")

    def test_sed_that_only_reads_or_changes_another_file_is_left_whatever_its_script_holds(self):
        for command in ("sed -n '1,40p; 80,90p' planning/slice-001/010_design.md",
                        "sed -e 's/a/b/; s/c/d/' planning/slice-001/010_design.md | head -5",
                        "sed -i 's/a/b/; s/c/d/' src/app.html", "sed -i 's/010_design.md/x/; s/c/d/' notes.txt",
                        "sed -n 's/a/b/p' notes.txt; cat planning/slice-001/010_design.md"):
            self.left(command)

    def test_python_given_its_code_in_the_command_that_writes_a_planning_document_is_refused(self):
        # The way round the refusal most used in those runs: a script fed to the interpreter after a drawing was refused.
        for command in ("python3 - <<'E'\np = 'planning/slice-001/010_design.md'\ns = open(p).read()\ns = s.replace('Side: strategic', 'Side: tactical')\n"
                        "open(p, 'w').write(s)\nE",
                        "python3 - <<'PY'\nimport pathlib\npath = pathlib.Path('planning/slice-001/013_readiness.md')\ntext = path.read_text()\n"
                        "path.write_text(text.replace('Holds: yes\\n', 'Holds: yes: nothing earlier speaks of it.\\n'))\nPY",
                        "cd planning/slice-001 && python3 << 'EOF'\nwith open('012_stack.md', 'a', encoding='utf-8') as f:\n    f.write('## P6\\n')\nEOF",
                        "python3 -c \"import pathlib; p=pathlib.Path('planning/slice-001/012_stack.md'); p.write_text(p.read_text().replace('a','b'))\"",
                        "python3 -c \"s=open('planning/slice-001/008_answers.md').read(); open('planning/slice-001/008_answers.md','w').write(s+'x')\"",
                        "python3 -I - <<'E'\nimport pathlib\nfolder = pathlib.Path('planning/slice-001')\nkept = folder / '007_questions' / 'kept.md'\n"
                        "kept.write_text('- nothing\\n')\nE",
                        "/usr/bin/python3 - planning/slice-001/010_design.md <<'E'\nimport sys\nopen(sys.argv[1], 'w').write('# Design\\n')\nE",
                        "python - <<'E'\nimport pathlib\npathlib.Path('planning/slice-001/011_screens/unknown.html').open('w').write('<p>x</p>')\nE",
                        "cat planning/slice-001/010_design.md | python3 -c \"import sys; open('planning/slice-001/010_design.md', mode='w').write(sys.stdin.read())\""):
            self.refused(command)
        # A script of it written in the command, to be run: the same write by one more step (about twenty commands of those runs).
        self.refused("cat > /tmp/fix_design.py <<'E'\np = 'planning/slice-001/010_design.md'\ns = open(p).read()\nopen(p, 'w').write(s.replace('a', 'b'))\nE\n"
                     "python3 -I /tmp/fix_design.py")
        self.refused("cat > /tmp/fix.py <<'E'\nimport sys\np = sys.argv[1]\nopen(p, 'w').write(open(p).read().replace('a', 'b'))\nE\n"
                     "python3 /tmp/fix.py planning/slice-001/010_design.md")
        self.refused("printf 'p=\"planning/slice-001/010_design.md\"\\ns=open(p).read()\\nopen(p,\"w\").write(s)\\n' > /tmp/fix3.py && python3 /tmp/fix3.py")
        self.refused("python3 - <<'E'\nopen('unknown.html', 'w').write('<p>x</p>')\nE", cwd="/p/planning/slice-001/011_screens")
        self.refused("cd planning/slice-001/011_screens && python3 - <<'E'\nopen('unknown.html', 'w').write('<p>x</p>')\nE")

    def test_python_that_only_reads_one_or_writes_any_other_file_is_left_as_it_was(self):
        for command in ("python3 - <<'E'\ns = open('planning/slice-001/010_design.md').read()\nprint(len(s), s.count('## C'))\nE",
                        "python3 -c \"print(open('planning/slice-001/010_design.md').read()[:400])\"",
                        "python3 - <<'E'\nimport pathlib\nfor line in pathlib.Path('planning/slice-001/012_stack.md').read_text().splitlines():\n"
                        "    if line.startswith('## P'):\n        print(line)\nE",
                        # read, and something else written: a copy to compare with, a note
                        "python3 - <<'E'\ns = open('planning/slice-001/010_design.md').read()\nopen('/tmp/design-before.txt', 'w').write(s)\nE",
                        "python3 - <<'E'\nimport pathlib\np = pathlib.Path('planning/slice-001/010_design.md')\n"
                        "pathlib.Path('/tmp/parts.txt').write_text(str(p.read_text().count('## C')))\nE",
                        "python3 - <<'E'\nopen('src/app.html', 'w').write('<p>x</p>')\nopen('notes.md', 'a').write('x')\nE",
                        "cd planning/slice-001/011_screens && python3 - <<'E'\nopen('/tmp/out.html', 'w').write(open('unknown.html').read())\nE",
                        "python3 -c \"import json; print(json.dumps({'file': 'planning/slice-001/010_design.md', 'mode': 'w'}))\"",
                        "cat > /tmp/count.py <<'E'\nimport sys\nprint(open(sys.argv[1]).read().count('## C'))\nE\npython3 /tmp/count.py planning/slice-001/010_design.md",
                        "cat > tools/report.py <<'E'\nopen('out/report.html', 'w').write('<p>x</p>')\nE",
                        "python3 - <<'E'\nopen('/tmp/kept.md', 'w').write(open('planning/slice-001/007_questions/kept.md').read())\nE",
                        # no Python given its code: a heredoc that only prints, and words that look like code
                        "cat <<'E'\nopen('planning/slice-001/010_design.md', 'w').write(s)\nE",
                        "grep -n \"open(p, 'w')\" planning/slice-001/010_design.md",
                        "which python3; cat planning/slice-001/010_design.md"):
            self.left(command)

    def test_reading_one_and_writing_any_other_file_is_left_as_it_was(self):
        for command in ("cat planning/slice-001/008_answers.md | head -5; ls planning > /tmp/list.txt",
                        "grep -n '^## A' planning/slice-001/008_answers.md 2>/dev/null",
                        "sed -n '1,40p' planning/slice-001/010_design.md",
                        "echo '# Notes' > docs/001_intro.md", "echo x >> README.md", "echo x > security.md",
                        "npm test > out.html 2>&1", "sed -i 's/a/b/' src/app.html",
                        "diff planning/slice-001/008_answers.md /tmp/before.md > /tmp/changed.txt"):
            self.left(command)
        self.through(f"python3 {self.p('answers/answers.py')} draw planning/slice-001 2>/dev/null")

    # The ways round still open after decision 81's first mend, each met or named in the runs of 2026-12-05.

    def project(self):
        """A project on disk whose planning folder holds its first document and one slice; beside it, a folder that is no planning folder."""
        project = self.elsewhere / "project"
        (project / "planning" / "slice-001" / "011_screens").mkdir(parents=True)
        (project / "planning" / "000_problem.md").write_text("# Problem\n", encoding="utf-8")
        (project / "docs").mkdir()
        (project / "docs" / "intro.md").write_text("# Intro\n", encoding="utf-8")
        return project

    def test_a_document_of_the_planning_folders_top_named_bare_after_going_into_it_is_refused(self):
        # Met twice: `cd planning && sed -i ... design-system.html`, and Python opening `design-system.md` after a `cd` to the folder.
        project = self.project()
        for command in (f"cd {project.as_posix()}/planning && rm -f direction-a.html && python3 - <<'E'\np='design-system.md'\ns=open(p).read()\nopen(p,'w').write(s.replace('a','b'))\nE\nls",
                        "cd planning && sed -i 's/<td>A12<\\/td>/<td>C07<\\/td>/; s/a/b/' design-system.html && grep -n '<td>' design-system.html | head",
                        "cd planning && echo '| a sheet | ~/prices.csv | 2026-12-05 |' >> sources.md",
                        "cd planning; python3 -c \"from pathlib import Path; Path('design-system.md').write_text('x')\"",
                        "cd planning && printf '<p>x</p>' | tee direction-b.html",
                        "cd planning/slice-001 && cd .. && echo x > handoff.md",
                        "echo x > planning/design-system.md",
                        "sed -i 's/a/b/' ./planning/design-system.html",
                        "cd planning && perl -pi -e 's/a/b/' design-system.md"):
            self.refused(command, cwd=str(project))
        self.refused("echo x >> design-system.md", cwd=str(project / "planning"))
        self.refused("python3 - <<'E'\nopen('design-system.html', 'w').write('<p>x</p>')\nE", cwd=str(project / "planning"))

    def test_the_same_names_anywhere_else_and_a_read_of_them_are_left(self):
        project = self.project()
        for command in ("cd docs && echo x > design-system.md",                      # a design system of the project's own, in no planning folder
                        "echo x > docs/sources.md", "echo x > design-system.md",
                        "cd nowhere && echo x > design-system.md",                   # a folder that is not there
                        "cd \"$PLANS\" && echo x > design-system.md",                # a folder that cannot be told
                        "cd planning && cat design-system.md > /tmp/copy.md",
                        "cd planning && grep -c token design-system.md && sed -n '1,20p' design-system.html",
                        "cd planning && python3 - <<'E'\nprint(open('design-system.md').read()[:200])\nE",
                        "cd planning && echo x > notes.md",                          # no name of this plugin's
                        "cd planning && python3 -c \"open('/tmp/design-system.md', 'w').write(open('design-system.md').read())\""):
            self.left(command, cwd=str(project))
        self.left("cd planning && echo x > design-system.md")                        # where the session is was not said: nothing can be told

    def helper(self, name, text):
        path = self.elsewhere / name
        path.write_text(text, encoding="utf-8")
        return path.as_posix()

    def test_a_helper_already_on_disk_that_writes_a_planning_document_is_refused_when_it_is_run(self):
        # Named in the runs: a script written with the file tool, or by an earlier command, and then run.
        fix = self.helper("fix.py", "p = 'planning/slice-001/010_design.md'\ns = open(p).read()\nopen(p, 'w').write(s.replace('a', 'b'))\n")
        for command in (f"python3 {fix}", f"python3 -I '{fix}' && echo done", f"cd /p && /usr/bin/python3 -u \"{fix}\" 2>&1 | tail -3", f"cd {self.elsewhere.as_posix()} && python3 ./fix.py",
                        f"{fix}", f"chmod +x {fix}; {fix}"):
            self.refused(command)
        self.refused("python3 fix.py", cwd=str(self.elsewhere))
        by_argument = self.helper("patch.py", "import sys\nfrom pathlib import Path\npath = Path(sys.argv[1])\npath.write_text(path.read_text().replace('a', 'b'))\n")
        self.refused(f"python3 {by_argument} planning/slice-001/013_readiness.md")
        self.left(f"python3 {by_argument} notes.txt")
        shell = self.helper("fix.sh", "#!/bin/sh\nsed -i 's/a/b/; s/c/d/' planning/slice-001/012_stack.md\n")
        for command in (f"sh {shell}", f"bash -e {shell}", f"{shell}", f"sh {shell} && echo done"):
            self.refused(command)
        given = self.helper("swap.sh", "sed -i \"s/$2/$3/\" \"$1\"\n")
        self.refused(f"sh {given} planning/slice-001/010_design.md a b")
        self.left(f"sh {given} src/app.html a b")
        appended = self.helper("add.sh", "cd planning/slice-001\ncat >> 008_answers.md <<'EOF'\n## A9: More\nEOF\n")
        self.refused(f"bash {appended}")
        inside = self.helper("inside.sh", "python3 - <<'E'\nopen('planning/slice-001/010_design.md', 'a').write('x')\nE\n")
        self.refused(f"sh {inside}")
        one_more = self.helper("run.sh", f"python3 {fix}\n")       # a script that runs the script
        self.refused(f"sh {one_more}")
        # Read into the shell itself, `source FILE` or `. FILE`, it writes as it does run by `sh FILE`.
        by_word = self.helper("add-part.sh", "printf '%s\\n' '## P6' >> \"$1\"\n")
        for command in (f"source {shell}", f"cd /p && . {shell}; ls", f"source '{shell}' && echo ok", f". {by_word} planning/slice-001/012_stack.md"):
            self.refused(command)
        ruby = self.helper("fix.rb", "File.write('planning/slice-001/010_design.md', 'x')\n")
        node = self.helper("fix.js", "const fs = require('fs')\nconst p = process.argv[2]\nfs.writeFileSync(p, fs.readFileSync(p, 'utf8').replace('a', 'b'))\n")
        self.refused(f"ruby {ruby}")
        self.refused(f"node {node} planning/slice-001/010_design.md")
        self.left(f"node {node} src/app.html")

    def test_a_helper_on_disk_that_only_reads_or_writes_elsewhere_and_one_that_is_not_there_are_left(self):
        count = self.helper("count.py", "import sys\nprint(open(sys.argv[1]).read().count('## C'))\n")
        copy = self.helper("copy.py", "s = open('planning/slice-001/010_design.md').read()\nopen('/tmp/design-before.txt', 'w').write(s)\n")
        build = self.helper("build.sh", "npm test > out.html 2>&1\nsed -i 's/a/b/' src/app.html\ngrep -c x planning/slice-001/010_design.md\n")
        for command in (f"python3 {count} planning/slice-001/010_design.md", f"python3 {copy}", f"sh {build}", f"{build}",
                        "python3 /tmp/no-such-helper-anywhere.py planning/slice-001/010_design.md", "sh ./nothing.sh planning/slice-001/010_design.md",
                        "python3 -m unittest -q", "bash -lc 'ls planning'", "sh -c 'cat planning/slice-001/010_design.md'"):
            self.left(command)
        # Read into the shell, a script that only reads is left; and a full stop or the word `source` that begins no command runs nothing.
        show = self.helper("show.sh", "sed -n '1,40p' planning/slice-001/010_design.md\ngrep -c '^## C' \"$1\" > /tmp/parts.txt\n")
        fix = self.helper("fix.sh", "sed -i 's/a/b/' planning/slice-001/010_design.md\n")       # a script that does write one, only named here
        for command in (f"source {show}", f". {show} planning/slice-001/010_design.md", f"echo done. {fix}; ls planning/slice-001",
                        f"grep -rn 'open(p' . {fix} | head", f"find . -name {fix}", f"echo source {fix}", f"cat {fix}"):
            self.left(command)
        (self.elsewhere / "big.py").write_text("p = 'planning/slice-001/010_design.md'\nopen(p, 'w').write('x')\n" + "# x\n" * 200_000, encoding="utf-8")
        self.left(f"python3 {(self.elsewhere / 'big.py').as_posix()}")     # too long to be a helper a session wrote: not read
        (self.elsewhere / "bytes.py").write_bytes(b"\xff\xfe\x00open('planning/slice-001/010_design.md','w')")
        self.left(f"python3 {(self.elsewhere / 'bytes.py').as_posix()}")

    def test_a_script_of_the_plugins_own_is_never_read_so_and_still_goes_through(self):
        # The plugin's scripts are the ones that draw: `design.py draw` writes NNN_designed.md, and is run as the report gives it.
        (self.root / "answers/answers.py").write_text("import sys, pathlib\nfolder = pathlib.Path(sys.argv[2])\n(folder / '008_answered.md').write_text('x')\n"
                                                      "open('planning/slice-001/010_designed.md', 'w').write('x')\n", encoding="utf-8")
        (self.root / "startup/stage.sh").write_text("echo x > planning/slice-001/010_design.md\n", encoding="utf-8")
        self.through(f"python3 {self.p('answers/answers.py')} draw planning/slice-001")
        self.through(f"sh {self.p('startup/stage.sh')} report")
        self.left(f"cd /p && python3 {self.p('answers/answers.py')} draw planning/slice-001 > /tmp/out.txt")
        # A copy of the plugin kept somewhere else (another version, a build for a trial): its scripts are a plugin's all the same.
        copy = self.elsewhere / "kd-copy"
        (copy / ".claude-plugin").mkdir(parents=True)
        (copy / ".claude-plugin" / "plugin.json").write_text("{}", encoding="utf-8")
        (copy / "designing").mkdir()
        (copy / "designing" / "design.py").write_text("import sys, pathlib\npathlib.Path(sys.argv[2], '010_designed.md').write_text('x')\n"
                                                      "open('planning/slice-001/007_questions/kept.md', 'a').write('x')\n", encoding="utf-8")
        self.left(f"python3 \"{(copy / 'designing' / 'design.py').as_posix()}\" draw planning/slice-001")
        # The same script in a folder that is no plugin's is a helper like any other.
        loose = self.helper("design.py", (copy / "designing" / "design.py").read_text(encoding="utf-8"))
        self.refused(f"python3 {loose} draw planning/slice-001")

    def test_another_language_that_writes_a_planning_document_is_refused(self):
        for command in ("perl -pi -e 's/Side: strategic/Side: tactical/' planning/slice-001/010_design.md",
                        "perl -i.bak -pe 's/a/b/; s/c/d/' planning/slice-001/012_stack.md && rm planning/slice-001/012_stack.md.bak",
                        "cd planning/slice-001 && perl -0pi -e 's/\\n\\n## P6.*?\\n\\n/\\n\\n/s' 012_stack.md",
                        "perl -lpi -e 's/a/b/' planning/slice-001/007_questions/kept.md",
                        "perl -e 'open(my $f, \">>\", \"planning/slice-001/008_answers.md\") or die; print $f \"## A9\\n\"; close $f'",
                        "perl -e 'open(F, \">planning/slice-001/010_design.md\"); print F \"x\"'",
                        "perl -e 'my $p = \"planning/slice-001/013_readiness.md\"; open(my $in, \"<\", $p); my @l = <$in>; open(my $out, \">\", $p); print $out @l'",
                        "perl -e 'open(my $f, \">\", $ARGV[0]); print $f \"x\"' planning/slice-001/010_design.md",
                        "node -e \"require('fs').writeFileSync('planning/slice-001/010_design.md', 'x')\"",
                        "node -e \"const fs=require('fs'); const p='planning/slice-001/012_stack.md'; fs.writeFileSync(p, fs.readFileSync(p,'utf8').replace('a','b'))\"",
                        "node -e \"require('fs').appendFileSync(process.argv[1], 'x')\" planning/slice-001/009_open-facts.md",
                        "node <<'E'\nconst fs = require('fs')\nfs.writeFileSync('planning/slice-001/011_screens/unknown.html', '<p>x</p>')\nE",
                        "ruby -e \"File.write('planning/slice-001/010_design.md', File.read('planning/slice-001/010_design.md').sub('a', 'b'))\"",
                        "ruby -i -pe 'gsub(/a/, \"b\")' planning/slice-001/010_design.md",
                        "ruby -e \"p='planning/slice-001/013_readiness.md'; File.open(p, 'a') { |f| f.puts 'x' }\""):
            self.refused(command)
        self.refused("perl -pi -e 's/a/b/' unknown.html", cwd="/p/planning/slice-001/011_screens")

    def test_another_language_that_only_reads_one_or_writes_any_other_file_is_left(self):
        for command in ("perl -ne 'print if /^## C/' planning/slice-001/010_design.md",
                        "perl -MList::Util=sum -lne 'print' planning/slice-001/010_design.md",     # an `i` in a module's name is no `-i`
                        "perl -I lib -ne 'print' planning/slice-001/010_design.md",
                        "perl -pe 's/a/b/' planning/slice-001/010_design.md | head -5",
                        "perl -pi -e 's/a/b/' src/app.html",
                        "perl -e 'open(my $f, \"<\", \"planning/slice-001/010_design.md\"); print <$f>'",
                        "perl -e 'open(my $o, \">\", \"/tmp/copy.txt\"); open(my $f, \"<\", \"planning/slice-001/010_design.md\"); print $o <$f>'",
                        "node -e \"console.log(require('fs').readFileSync('planning/slice-001/010_design.md','utf8').length)\"",
                        "node -e \"const fs=require('fs'); fs.writeFileSync('/tmp/copy.txt', fs.readFileSync('planning/slice-001/010_design.md'))\"",
                        "node -p \"require('./package.json').version\"",
                        "ruby -e \"puts File.read('planning/slice-001/010_design.md').lines.count\"",
                        "ruby -e \"File.write('/tmp/x.txt', File.read('planning/slice-001/010_design.md'))\"",
                        "ruby -ne 'print if /a/' planning/slice-001/010_design.md",
                        "node --version", "which perl; cat planning/slice-001/010_design.md", "npm run build",
                        "node scripts/build.js planning/slice-001/010_design.md",
                        "echo 'run it with node or ruby' && cat planning/slice-001/010_design.md"):
            self.left(command)

    def test_a_copy_written_elsewhere_under_a_documents_name_is_no_write_of_the_document(self):
        # The false refusal known since the first mend: only the document's name is taken, and what is written lands in a temporary folder.
        for command in ("python3 - <<'E'\nfrom pathlib import Path\np = 'planning/slice-001/010_design.md'\nout = Path('/tmp') / Path(p).name\nout.write_text(open(p).read())\nE",
                        "python3 - <<'E'\nimport os\np = 'planning/slice-001/010_design.md'\nout = os.path.join('/tmp/before', os.path.basename(p))\nopen(out, 'w').write(open(p).read())\nE",
                        "python3 - <<'E'\nimport tempfile, pathlib\np = pathlib.Path('planning/slice-001/012_stack.md')\ncopy = pathlib.Path(tempfile.gettempdir()) / p.name\ncopy.write_text(p.read_text())\nE",
                        "python3 -c \"import os; p='planning/slice-001/010_design.md'; open('/tmp/' + os.path.basename(p), 'w').write(open(p).read())\""):
            self.left(command)
        # Its name put back under a planning folder, under a folder that cannot be told, or the document itself: still a write of one.
        for command in ("python3 - <<'E'\nfrom pathlib import Path\np = 'old/010_design.md'\nout = Path('/tmp/project/planning/slice-001') / Path(p).name\nout.write_text('x')\nE",
                        "python3 - <<'E'\nfrom pathlib import Path\np = Path('planning/slice-001/010_design.md')\nout = p.parent / p.name\nout.write_text('x')\nE",
                        "python3 - <<'E'\nfrom pathlib import Path\nimport sys\np = Path('planning/slice-001/010_design.md')\nout = Path(sys.argv[1]) / p.name\nout.write_text('x')\nE",
                        "python3 - <<'E'\nfrom pathlib import Path\np = Path('planning/slice-001/010_design.md')\nprint(p.name)\np.write_text('x')\nE",
                        "python3 - <<'E'\nfrom pathlib import Path\np = Path('planning/slice-001/010_design.md')\ncopy = Path('/tmp') / p.name\ncopy.write_text(p.read_text())\np.write_text('x')\nE"):
            self.refused(command)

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

    def test_a_refusal_is_kept_in_the_log_to_learn_from_where_the_plugin_has_one(self):
        learn = self.root / "learn" / "learn.py"
        learn.parent.mkdir()
        shutil.copy(pathlib.Path(__file__).resolve().parent.parent / "learn" / "learn.py", learn)
        project, data = self.elsewhere / "bakery", self.elsewhere / "data"
        (project / ".git").mkdir(parents=True)
        data.mkdir()
        (data / "planning-folders").write_text(f"{project.as_posix()}\tplanning\n", encoding="utf-8")
        out = io.StringIO()
        allow.main(json.dumps({"tool_name": "Bash", "tool_input": {"command": "cat > planning/001_problem.md"}, "cwd": project.as_posix(), "session_id": "s1"}),
                   str(self.root), out, {"CLAUDE_PLUGIN_DATA": data.as_posix(), "HOME": self.elsewhere.as_posix()})
        self.assertEqual(json.loads(out.getvalue())["hookSpecificOutput"]["permissionDecision"], "deny")
        kept = [json.loads(line) for path in data.glob("learned/*/events.jsonl") for line in path.read_text(encoding="utf-8").splitlines()]
        self.assertEqual([(each["kind"], each["reason"]) for each in kept if each["kind"] == "refused"], [("refused", allow.REFUSED)])
        self.assertEqual(sorted(path.name for path in learn.parent.iterdir()), ["learn.py"], "nothing is left beside the plugin's own files")


class TheBuild(unittest.TestCase):
    """The build's scripts: the builder's own looks unasked and does the rest unasked once the user's yes for the slice is kept, and every other
    script of the build is asked."""

    def setUp(self):
        self.root = pathlib.Path(tempfile.mkdtemp(prefix="allow-test-")).resolve()
        self.addCleanup(shutil.rmtree, self.root, True)
        for name in ("build/build.py", "build/machinery.py", "build/planned.py", "build/read.py", "build/steer.py"):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_text("", encoding="utf-8")
        self.project = pathlib.Path(tempfile.mkdtemp(prefix="allow-project-")).resolve()
        self.addCleanup(shutil.rmtree, self.project, True)
        (self.project / "planning" / "slice-001").mkdir(parents=True)
        self.data = self.project.parent / f"{self.project.name}-data"
        self.addCleanup(shutil.rmtree, self.data, True)
        self.environ = {"CLAUDE_PLUGIN_DATA": self.data.as_posix(), "HOME": self.project.as_posix()}

    def decided(self, command, environ=None):
        out = io.StringIO()
        allow.main(json.dumps({"tool_name": "Bash", "tool_input": {"command": command}, "cwd": self.project.as_posix()}), str(self.root), out,
                   self.environ if environ is None else environ)
        return json.loads(out.getvalue() or "{}").get("hookSpecificOutput", {}).get("permissionDecision")

    def p(self, name):
        return f'"{(self.root / name).as_posix()}"'

    def say_yes(self, data=None):
        folder = allow.build_folder(data or self.data, self.project / "planning" / "slice-001")
        folder.mkdir(parents=True)
        (folder / allow.YES).write_text(json.dumps({"slice": (self.project / "planning" / "slice-001").as_posix()}), encoding="utf-8")

    def test_the_yes_is_found_where_the_command_says_the_data_is_or_where_the_startup_hook_kept_its_path(self):
        build = f"python3 -I {self.p('build/build.py')}"
        other = self.project / "elsewhere"
        self.say_yes(other)
        self.assertIsNone(self.decided(f"{build} check planning/slice-001"))
        self.assertEqual(self.decided(f'CLAUDE_PLUGIN_DATA="{other.as_posix()}" {build} check planning/slice-001'), "allow")
        (self.project / ".kd-dev-team").mkdir()
        (self.project / ".kd-dev-team" / "data-folder").write_text(other.as_posix() + "\n", encoding="utf-8")
        self.assertEqual(self.decided(f"{build} check planning/slice-001", {"HOME": self.project.as_posix()}), "allow")

    def test_the_path_kept_for_this_copy_of_the_plugin_is_read_before_the_one_of_the_whole_machine(self):
        # Real use, 2026-12-28: two copies of the plugin at work at once, one file for the machine, and the session started last moved the other's
        # scripts to its own data: a build's commands said the build had not begun.
        home, mine, theirs = self.project / "home", self.project / "mine", self.project / "theirs"
        own, machine = allow.kept_for(home, "/where/this copy/is")
        self.assertEqual(own.as_posix(), (home / ".kd-dev-team" / "data-folders" / "-where-this-copy-is").as_posix())
        own.parent.mkdir(parents=True)
        machine.write_text(theirs.as_posix() + "\n", encoding="utf-8")
        environ = {"HOME": home.as_posix()}
        self.assertEqual(allow.data_folder(environ, plugin="/where/this copy/is"), theirs, "a copy with no file of its own reads the machine's")
        own.write_text(mine.as_posix() + "\n", encoding="utf-8")
        self.assertEqual(allow.data_folder(environ, plugin="/where/this copy/is"), mine)
        self.assertEqual(allow.data_folder(environ, plugin="/where/another/is"), theirs, "another copy does not read this one's")
        self.assertEqual(allow.data_folder({**environ, "CLAUDE_PLUGIN_DATA": "/told"}, plugin="/where/this copy/is").as_posix(), "/told")

    def test_the_builders_script_begins_by_looking_unasked_and_keeps_the_yes_only_when_asked(self):
        # 0.2.0: one builder builds the slice, and runs one script of its own.
        build = f"python3 -I {self.p('build/build.py')}"
        for command in (f"{build} begin planning/slice-001", f"{build} begin planning/slice-001 --as second", f"{build} begin planning/slice-001 | tail -60"):
            self.assertEqual(self.decided(command), "allow", command)
        for command in (f"{build} begin planning/slice-001 --yes", f"{build} begin planning/slice-001 --as second --yes"):
            self.assertIsNone(self.decided(command), command)
        self.say_yes()
        self.assertIsNone(self.decided(f"{build} begin planning/slice-001 --yes"), "the yes is the user's word each time it is kept")

    def test_the_builders_other_commands_go_unasked_only_once_the_yes_for_that_slice_is_kept(self):
        build = f"python3 -I {self.p('build/build.py')}"
        commands = [f'{build} note planning/slice-001 chose "a name" "the plan gives none"', *(f"{build} {verb} planning/slice-001" for verb in
                    ("check", "gates", "holds", "mutation", "screens", "ready", "read", "deliver", "links", "close")), f"{build} mutation planning/slice-001 --every"]
        for command in commands:
            self.assertIsNone(self.decided(command), command)
        self.say_yes()
        for command in commands:
            self.assertEqual(self.decided(command), "allow", command)
        self.assertIsNone(self.decided(f"{build} check planning/slice-002"), "a yes is for its own slice")
        self.assertIsNone(self.decided(f"{build} remove planning/slice-001"), "no such command")
        self.assertIsNone(self.decided(f"{build}"))

    def test_the_builders_commands_run_from_the_builds_worktree_go_by_the_yes_kept_for_the_projects_own_folder(self):
        # A real build, 2026-12-24: the builder works in the worktree, and ran its script from there.
        tree = self.project.parent / f"{self.project.name}-builds" / "slice-001"
        self.addCleanup(shutil.rmtree, tree.parent, True)
        (tree / "planning" / "slice-001").mkdir(parents=True)
        (tree / ".git").write_text(f"gitdir: {(self.project / '.git' / 'worktrees' / 'slice-001').as_posix()}\n", encoding="utf-8")
        build = f"python3 -I {self.p('build/build.py')}"

        def from_tree(command):
            out = io.StringIO()
            allow.main(json.dumps({"tool_name": "Bash", "tool_input": {"command": command}, "cwd": tree.as_posix()}), str(self.root), out, self.environ)
            return json.loads(out.getvalue() or "{}").get("hookSpecificOutput", {}).get("permissionDecision")

        self.assertIsNone(from_tree(f"{build} check planning/slice-001"), "not before the yes")
        self.say_yes()
        for command in (f"{build} check planning/slice-001", f"{build} ready planning/slice-001 --as second", f'{build} note planning/slice-001 chose "a name" "why"'):
            self.assertEqual(from_tree(command), "allow", command)
        self.assertIsNone(from_tree(f"{build} check planning/slice-002"), "a yes is for its own slice")
        self.assertIsNone(from_tree(f"{build} begin planning/slice-001 --yes"))
        (tree / ".git").write_text("gitdir: /somewhere/else\n", encoding="utf-8")
        self.assertIsNone(from_tree(f"{build} check planning/slice-001"), "a folder that is no worktree of a project is its own")

    def test_the_ground_looks_and_tries_unasked_once_the_yes_is_kept_and_every_command_it_records_or_runs_for_the_builder_is_asked(self):
        # Decision 162: the owner's grant is their word each time it is kept, and a command the builder hands the script to run is seen by them first.
        build = f"python3 -I {self.p('build/build.py')}"
        self.say_yes()
        for command in (f"{build} ground planning/slice-001", f"{build} smoke planning/slice-001", f"{build} ground planning/slice-001 --as second"):
            self.assertEqual(self.decided(command), "allow", command)
        for command in (f'{build} ground planning/slice-001 yes "make the app"', f'{build} ground planning/slice-001 free "kd-a" "cloud list"',
                        f'{build} ground planning/slice-001 made "an app" "kd-a" "cloud show kd-a"'):
            self.assertIsNone(self.decided(command), command)

    def test_the_yes_itself_and_every_other_script_of_the_build_are_asked(self):
        self.say_yes()
        for command in (f"python3 -I {self.p('build/build.py')} begin planning/slice-001 --yes", f"python3 -I {self.p('build/read.py')} findings out.jsonl",
                        f"python3 -I {self.p('build/machinery.py')} anything", f"python3 -I {self.p('build/planned.py')} anything",
                        f"python3 -I {self.p('build/steer.py')} next planning/slice-001 --do", f"python3 -I {self.p('build/steer.py')} preflight planning/slice-001"):
            self.assertIsNone(self.decided(command), command)

if __name__ == "__main__":
    unittest.main()
