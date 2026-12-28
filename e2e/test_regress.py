import importlib.util
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

import make_plugin
import regress


class Regress(unittest.TestCase):
    def test_every_adopted_text_and_the_current_table_are_laid_over_a_plugin(self):
        plugin = pathlib.Path(tempfile.mkdtemp()) / "plugin"
        (plugin / "hooks").mkdir(parents=True)
        (plugin / "skills" / "problem").mkdir(parents=True)
        (plugin / "skills" / "problem" / "SKILL.md").write_text("an older text")
        regress.overlay(plugin)
        self.assertEqual(sorted(path.name for path in (plugin / "skills").iterdir()), sorted(make_plugin.SKILLS))
        self.assertTrue((plugin / "build" / "build.py").is_file(), "the build's scripts go with its text, so a stage's report names its commands")
        self.assertNotEqual((plugin / "skills" / "problem" / "SKILL.md").read_text(), "an older text")
        self.assertIn("REFUSED", (plugin / "hooks" / "routing-table.md").read_text())

    def test_a_text_on_trial_is_laid_over_too(self):
        plugin = pathlib.Path(tempfile.mkdtemp()) / "plugin"
        (plugin / "hooks").mkdir(parents=True)
        regress.overlay(plugin, trial={"trial-stage": "steps/01-problem/eval/problem-skill.md"})
        self.assertIn("trial-stage", [path.name for path in (plugin / "skills").iterdir()])

    def test_every_stage_with_an_adopted_text_is_rebuilt(self):
        self.assertEqual([stage for stage, _, _ in regress.STAGES],
                         ["00-startup", "01-problem", "02-scope-map", "03-requirements", "04-slice", "05-approach", "06-research", "07-questions", "07b-security", "08-answers", "09-open-facts", "10-design", "11-screens", "12-stack", "13-readiness", "14-plan"])


class Plugin(unittest.TestCase):
    def test_a_text_not_yet_adopted_is_loaded_beside_the_adopted_ones_for_a_trial(self):
        plugin = make_plugin.main(pathlib.Path(tempfile.mkdtemp()) / "plugin", {"trial-stage": "steps/01-problem/eval/problem-skill.md"})
        self.assertEqual(sorted(path.name for path in (plugin / "skills").iterdir()), sorted([*make_plugin.SKILLS, "trial-stage"]))
        self.assertTrue((plugin / "hooks" / "routing-table.md").exists())

    def test_a_text_on_trial_is_in_the_plugin_built_for_the_runs_and_in_no_release(self):
        # A text is tried before the owner says it holds: the runs' plugin carries it, the released plugin does not. The build's text (stage 25),
        # adopted, is in both, and with it the build's scripts and the texts its readers read.
        self.assertFalse(set(make_plugin.ON_TRIAL) & set(make_plugin.SKILLS))
        self.assertIn("build", make_plugin.SKILLS)
        self.assertNotIn("conduct", make_plugin.SKILLS, "the build in steps is gone (2026-12-26)")
        trial = {"trial-stage": "steps/01-problem/eval/problem-skill.md"}
        with tempfile.TemporaryDirectory() as tmp:
            done = subprocess.run([sys.executable, "-I", str(make_plugin.HERE / "make_plugin.py"), str(pathlib.Path(tmp) / "plugin"), "trial-stage=" + trial["trial-stage"]],
                                  capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(sorted(path.name for path in (pathlib.Path(tmp) / "plugin" / "skills").iterdir()), sorted([*make_plugin.SKILLS, *make_plugin.ON_TRIAL, *trial]))
            released = make_plugin.main(pathlib.Path(tmp) / "released", manifest=make_plugin.RELEASE)
            self.assertFalse((released / "skills" / "trial-stage").exists())
            for each in (pathlib.Path(tmp) / "plugin", released):
                self.assertTrue((each / "build" / "build.py").exists() and (each / "skills" / "build" / "SKILL.md").exists(), "the build goes with its text")
                self.assertFalse((each / "build" / "steer.py").exists() or (each / "skills" / "conduct").exists())

    def test_a_session_cut_down_to_a_summary_is_given_the_report_again_and_its_record_left_alone(self):
        # Met on 2026-12-14: after the cut a planning session no longer knew where the scripts were, searched the disk and ran an old copy.
        import json
        with tempfile.TemporaryDirectory() as tmp:
            plugin = make_plugin.main(pathlib.Path(tmp) / "plugin")
            starts = json.loads((plugin / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]["SessionStart"]
        after = [hook["command"] for entry in starts if entry["matcher"] == "compact" for hook in entry["hooks"]]
        self.assertEqual([command.split()[-1] for command in after], ["report", "table"])
        self.assertFalse(any("audit.sh" in command for command in after), "the user's answer about the record stands through the cut")

    def test_the_log_to_learn_from_is_kept_by_one_hook_on_every_event_it_reads_and_prints_nothing_a_session_reads(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp).resolve()
            plugin = make_plugin.main(tmp / "plugin")
            hooks = json.loads((plugin / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
            learning = {(event, entry.get("matcher", "")): hook["command"] for event, entries in hooks.items() for entry in entries for hook in entry["hooks"]
                        if "learn/learn.py" in hook["command"]}
            self.assertEqual(sorted(learning), [("PostToolUse", "Bash|Skill"), ("PostToolUseFailure", "Bash"), ("PreCompact", ""),
                                                ("SessionStart", "startup|resume|clear|compact|fork"), ("Stop", ""), ("UserPromptSubmit", "")])
            self.assertEqual(len(set(learning.values())), 1)
            self.assertTrue((plugin / "learn" / "learn.py").is_file())
            (tmp / "project" / ".git").mkdir(parents=True)
            (tmp / "data").mkdir()
            (tmp / "data" / "planning-folders").write_text(f"{(tmp / 'project').as_posix()}\tplanning\n", encoding="utf-8")
            env = {**{k: v for k, v in os.environ.items() if not k.startswith("CLAUDE_")}, "HOME": tmp.as_posix(),
                   "CLAUDE_PLUGIN_ROOT": plugin.as_posix(), "CLAUDE_PLUGIN_DATA": (tmp / "data").as_posix()}
            for given in ('{"hook_event_name": "Stop", "session_id": "s1", "cwd": "' + (tmp / "project").as_posix() + '"}', "not json"):
                done = subprocess.run([shutil.which("sh") or shutil.which("bash"), "-c", next(iter(learning.values()))], input=given, env=env,
                                      capture_output=True, text=True, encoding="utf-8")
                self.assertEqual((done.returncode, done.stdout, done.stderr), (0, "", ""))
            self.assertEqual(len(list((tmp / "data" / "learned").glob("*/events.jsonl"))), 1)

    def test_the_report_is_read_again_from_a_shell_told_nothing_of_the_plugin(self):
        """The start skill's command: the hook's own, run where neither the plugin's place nor its data folder is given."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp).resolve()
            plugin = make_plugin.main(tmp / "plugin")
            (tmp / "home").mkdir(); (tmp / "project").mkdir()
            bare = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE_")}
            bare["HOME"] = (tmp / "home").as_posix()

            def report(**given):
                return subprocess.run([shutil.which("sh") or shutil.which("bash"), (plugin / "hooks" / "report.sh").as_posix()],
                                      cwd=tmp / "project", env={**bare, **given}, capture_output=True, text=True, encoding="utf-8")
            data = (tmp / "data").as_posix()
            first = report(CLAUDE_PLUGIN_ROOT=plugin.as_posix(), CLAUDE_PLUGIN_DATA=data)
            again = report()
            self.assertEqual(again.returncode, 0, again.stderr)
            self.assertIn("kd-dev-team: startup report", again.stdout)
            self.assertIn((plugin / "hooks" / "routing-table.md").read_text(encoding="utf-8").strip().splitlines()[0], again.stdout)
            self.assertNotIn('"/startup/', again.stdout)
            self.assertEqual((tmp / "home" / ".kd-dev-team" / "data-folder").read_text(encoding="utf-8").strip(), data)
            self.assertEqual(first.stdout.count(data), again.stdout.count(data))
            # The path is kept for this copy of the plugin too, under the name the scripts look for; a session of another copy that moves the
            # machine's file moves nothing of this one's (real use, 2026-12-28: a build's commands said the build had not begun).
            spec = importlib.util.spec_from_file_location("allow_of_the_plugin", plugin / "startup" / "allow.py")
            allow = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(allow)
            own, machine = allow.kept_for(tmp / "home")
            self.assertEqual(own.read_text(encoding="utf-8").strip(), data, "the hook and the scripts name the file the same way")
            machine.write_text((tmp / "another copy's data").as_posix() + "\n", encoding="utf-8")
            moved = report()
            self.assertEqual(moved.stdout.count(data), first.stdout.count(data))
            self.assertNotIn("another copy's data", moved.stdout)
            remembered = subprocess.run([shutil.which("sh") or shutil.which("bash"), (plugin / "startup" / "stage.sh").as_posix(), "remember", "planning"],
                                        cwd=tmp / "project", env=bare, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(remembered.returncode, 0, remembered.stdout + remembered.stderr)
            self.assertTrue((tmp / "data" / "planning-folders").is_file(), "a session's own shell finds this copy's data")
            self.assertFalse((tmp / "another copy's data").exists())

    def test_at_startup_the_report_and_the_table_are_two_hooks_each_small_enough_to_reach_a_session_whole(self):
        """Met in the owner's own session (plugin 0.1.5): one hook printed 11.1 KB, and a hook's output over 10,000 characters
        reaches a session as a 2 KB preview: the table was never read."""
        import json
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp).resolve()
            plugin = make_plugin.main(tmp / "plugin")
            commands = [hook["command"] for entry in json.loads((plugin / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]["SessionStart"]
                        if entry["matcher"] == "startup" for hook in entry["hooks"]]
            self.assertEqual(len(commands), 2)
            self.assertTrue(commands[0].endswith('hooks/report.sh" report') and commands[1].endswith('hooks/report.sh" table'), commands)
            (tmp / "home").mkdir(); (tmp / "project").mkdir()
            env = {**{k: v for k, v in os.environ.items() if not k.startswith("CLAUDE_")}, "HOME": (tmp / "home").as_posix()}
            run = lambda *which: subprocess.run([shutil.which("sh") or shutil.which("bash"), (plugin / "hooks" / "report.sh").as_posix(), *which],   # noqa: E731
                                                cwd=tmp / "project", env=env, capture_output=True, text=True, encoding="utf-8").stdout
            table = (plugin / "hooks" / "routing-table.md").read_text(encoding="utf-8")
            first, second = run("report"), run("table")
            self.assertIn("kd-dev-team: startup report", first)
            self.assertNotIn(table.strip().splitlines()[0], first)
            self.assertEqual(second, table)
            self.assertEqual(run(), first + second)
            # Room is kept under the limit: a path on a real machine is longer than one here.
            self.assertLess(len(table), 8500, "the routing text is near the size at which a session is given a preview of it: shorten it")
            self.assertLess(len(first), 8500)

    def test_the_released_plugin_is_what_the_adopted_pieces_build(self):
        # The repository is installed as a plugin from `plugin/`: a text or a script changed and not released would be an older plugin.
        built = make_plugin.main(pathlib.Path(tempfile.mkdtemp()) / "plugin", manifest=make_plugin.RELEASE)
        released = make_plugin.ROOT / "plugin"
        files = lambda folder: sorted(path.relative_to(folder).as_posix() for path in folder.rglob("*") if path.is_file())
        self.assertEqual(files(released), files(built), "run: python3 -I e2e/make_plugin.py --release")
        for name in files(built):
            self.assertEqual((released / name).read_text(encoding="utf-8"), (built / name).read_text(encoding="utf-8"), name + ": run python3 -I e2e/make_plugin.py --release")

    def test_the_plugin_holds_the_build_where_its_script_finds_its_readers_text_as_a_clone_holds_it(self):
        import importlib.util
        built = make_plugin.main(pathlib.Path(tempfile.mkdtemp()) / "plugin", make_plugin.ON_TRIAL)      # the build is adopted: in every plugin
        self.addCleanup(shutil.rmtree, built.parent, True)
        names = sorted(path.relative_to(built).as_posix() for path in built.rglob("*") if path.is_file())
        texts = ["steps/20-readers/eval/cold-text.md", "steps/20-readers/eval/looking-text.md"]
        for name in ("build/build.py", "build/machinery.py", "build/planned.py", "build/read.py", *texts, "shared/how-we-build-a-screen.md", "shared/how-we-report.md"):
            self.assertIn(name, names)
        self.assertFalse([name for name in names if pathlib.PurePosixPath(name).name.startswith("test_")], "no test is released")
        self.assertEqual([name for name in names if name.startswith("steps/")], texts, "the two texts the build hands its readers")
        spec = importlib.util.spec_from_file_location("read_of_the_plugin", built / "build" / "read.py")
        read = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(read)
        for name, text in read.TEXTS.items():
            self.assertTrue(text.is_file(), f"the reader's script of the plugin finds the {name} reader's text")
        from_plugin, from_clone = make_plugin.carried(built), make_plugin.carried(make_plugin.ROOT)
        self.assertEqual(from_plugin, from_clone, "the plugin holds the build's files as a clone does")
        for name in from_clone:
            self.assertEqual((built / name).read_bytes().replace(b"\r\n", b"\n"), (make_plugin.ROOT / name).read_bytes().replace(b"\r\n", b"\n"), name)

    def test_the_repository_names_its_plugin_for_installing(self):
        import json
        market = json.loads((make_plugin.ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        (entry,) = market["plugins"]
        self.assertEqual((entry["name"], entry["source"]), (make_plugin.RELEASE["name"], "./plugin"))
        manifest = json.loads((make_plugin.ROOT / "plugin" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest, make_plugin.RELEASE)
        self.assertEqual((entry["version"], market["metadata"]["version"]), (manifest["version"],) * 2, "the marketplace names the version released: raise both with it")
        for skill in make_plugin.SKILLS:
            self.assertTrue((make_plugin.ROOT / "plugin" / "skills" / skill / "SKILL.md").read_text(encoding="utf-8").startswith("---\nname: "), skill)


if __name__ == "__main__":
    unittest.main()
