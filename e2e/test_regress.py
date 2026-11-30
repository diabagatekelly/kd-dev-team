import pathlib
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

    def test_the_released_plugin_is_what_the_adopted_pieces_build(self):
        # The repository is installed as a plugin from `plugin/`: a text or a script changed and not released would be an older plugin.
        built = make_plugin.main(pathlib.Path(tempfile.mkdtemp()) / "plugin", manifest=make_plugin.RELEASE)
        released = make_plugin.ROOT / "plugin"
        files = lambda folder: sorted(path.relative_to(folder).as_posix() for path in folder.rglob("*") if path.is_file())
        self.assertEqual(files(released), files(built), "run: python3 -I e2e/make_plugin.py --release")
        for name in files(built):
            self.assertEqual((released / name).read_text(encoding="utf-8"), (built / name).read_text(encoding="utf-8"), name + ": run python3 -I e2e/make_plugin.py --release")

    def test_the_repository_names_its_plugin_for_installing(self):
        import json
        market = json.loads((make_plugin.ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        (entry,) = market["plugins"]
        self.assertEqual((entry["name"], entry["source"]), (make_plugin.RELEASE["name"], "./plugin"))
        manifest = json.loads((make_plugin.ROOT / "plugin" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest, make_plugin.RELEASE)
        for skill in make_plugin.SKILLS:
            self.assertTrue((make_plugin.ROOT / "plugin" / "skills" / skill / "SKILL.md").read_text(encoding="utf-8").startswith("---\nname: "), skill)


if __name__ == "__main__":
    unittest.main()
