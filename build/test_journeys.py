"""The journeys of a slice, by their script: drawn from a made-up graph of states, their step marks read in each binding, and a made-up trace of
the journey tool's form read back for its steps, frames and moments. No browser, no model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import tempfile
import unittest
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("journeys", HERE / "journeys.py")
journeys = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(journeys)


def state(*to, entered="she opens her link"):
    return {"entered": entered, "leaves": [{"by": f"to {each}", "to": each} for each in to], "says": []}


# The playhouse's two screens, made up: the subscriber's (S1 to S6) and the office's (S7 to S11), each entered by its own link.
STATES = {"S1": state("S2", "S3"), "S2": state(), "S3": state("S1"), "S4": state(), "S5": state(), "S6": state("S1"),
          "S7": state("S8", "S11"), "S8": state("S9", "S10"), "S9": state("S7"), "S10": state(), "S11": state("S7")}
ROWS = [{"name": "renew-and-pay / 1", "shown": [{"state": "S2"}]}, {"name": "renew-and-pay / 2", "shown": [{"state": "S3"}]},
        {"name": "refund-a-renewal / 1", "shown": [{"state": "S9"}]}, {"name": "A913", "shown": [{"state": "S10"}]},
        {"name": "A943", "shown": [{"state": "S11"}]}, {"name": "A932", "shown": []}, {"name": "A944", "shown": [{"state": "S2"}]}]
NAMES = [row["name"] for row in ROWS]
JPEG = b"\xff\xd8\xff\xe0" + b"made-up picture"


def trace(path, events, pictures):
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("test.trace", "\n".join(json.dumps(each) for each in events) + "\n")
        for name, data in pictures.items():
            archive.writestr(f"resources/{name}", data)
    return path


class Flows(unittest.TestCase):
    def test_every_state_a_row_names_is_on_a_journey_and_each_rows_state_is_given_once(self):
        drawn = journeys.flows(STATES, ROWS)
        named = {each["state"] for row in ROWS for each in row["shown"]}
        on = [state for held in drawn.values() for state in held["rows"]]
        self.assertEqual(sorted(on), sorted(named))
        self.assertEqual(len(on), len(set(on)), "a state's rows are one journey's steps")
        self.assertEqual(journeys.rows_of(drawn)["A944"], journeys.rows_of(drawn)["renew-and-pay / 1"], "two rows of one state are on one journey")
        self.assertNotIn("A932", journeys.rows_of(drawn), "a row no state shows is no step")

    def test_each_path_starts_where_nothing_leads_in_and_follows_the_ways_out(self):
        drawn = journeys.flows(STATES, ROWS)
        out = journeys.ways_out(STATES)
        for held in drawn.values():
            path = held["states"]
            self.assertIn(path[0], ("S4", "S5", "S6", "S7") + ("S1",), path)
            self.assertTrue(all(after in out[before] for before, after in zip(path, path[1:])), path)
            self.assertEqual(len(set(zip(path, path[1:]))), len(path) - 1, "no way is taken twice")
            self.assertLessEqual(len(path), journeys.MOST)
            self.assertTrue(not [each for each in out[path[-1]] if (path[-1], each) not in set(zip(path, path[1:]))] or len(path) == journeys.MOST,
                            "it ends where no way not taken leads on")

    def test_the_fewest_paths_greedily(self):
        drawn = journeys.flows(STATES, ROWS)
        self.assertEqual(len(drawn), 3, drawn)
        self.assertEqual(sorted(held["states"][0] for held in drawn.values()), ["S6", "S7", "S7"], "the office's screen, which no state leads into, from its first")

    def test_a_state_no_start_reaches_is_drawn_from_itself(self):
        loop = {"S1": state("S2"), "S2": state("S1"), "S3": state("S4"), "S4": state("S3")}
        drawn = journeys.flows(loop, [{"name": "A1", "shown": [{"state": "S4"}]}])
        self.assertEqual(list(drawn), ["J1"])
        self.assertIn("S4", drawn["J1"]["states"])

    def test_a_long_line_of_states_is_cut_at_the_most_and_the_rest_drawn_again(self):
        line = {f"S{n}": state(f"S{n + 1}") for n in range(1, 30)}
        line["S30"] = state()
        drawn = journeys.flows(line, [{"name": "A1", "shown": [{"state": "S30"}]}, {"name": "A2", "shown": [{"state": "S3"}]}])
        self.assertTrue(all(len(held["states"]) <= journeys.MOST for held in drawn.values()))
        self.assertEqual(sorted(journeys.rows_of(drawn)), ["A1", "A2"])

    def test_the_file_says_how_it_is_made_and_is_the_same_each_time(self):
        text = journeys.drawn(STATES, ROWS)
        self.assertEqual(text, journeys.drawn(STATES, ROWS))
        held = json.loads(text)
        self.assertIn("never written by hand", held["drawn"])
        self.assertEqual(held["journeys"], journeys.flows(STATES, ROWS))
        self.assertEqual(json.loads(journeys.drawn({}, []))["journeys"], {})


class Marks(unittest.TestCase):
    def test_a_step_in_node_and_a_group_in_python_java_and_dotnet(self):
        node = "await test.step('renew-and-pay / 1: her renewal is recorded', async () => {\n  await test.step(`A944: the season's last day`, f)\n"
        python = 'page.context.tracing.group("renew-and-pay / 2: the card is refused")\ncontext.tracing.group(name=\'A913: only Jo\')\n'
        java = 'context.tracing().group("A943: the renewals listed");\n'
        dotnet = 'await Context.Tracing.GroupAsync("refund-a-renewal / 1: refunded");\n'
        self.assertEqual(journeys.step_marks(node, NAMES), [("renew-and-pay / 1", "renew-and-pay / 1: her renewal is recorded"), ("A944", "A944: the season's last day")])
        self.assertEqual(journeys.step_marks(python, NAMES), [("renew-and-pay / 2", "renew-and-pay / 2: the card is refused"), ("A913", "A913: only Jo")])
        self.assertEqual(journeys.step_marks(java, NAMES), [("A943", "A943: the renewals listed")])
        self.assertEqual(journeys.step_marks(dotnet, NAMES), [("refund-a-renewal / 1", "refund-a-renewal / 1: refunded")])

    def test_a_title_built_at_run_time_names_its_row_by_its_literal_opening(self):
        # Met in a real build, 2026-12-21: `test.step(`A3: ${said}`, ...)`. Each binding's way of building a title: its row is its literal opening.
        node = "await test.step(`A944: ${said}`, f)\nawait test.step('A913: ' + who, g)\n"
        python = 'with page.context.tracing.group(f"A943: {said}"):\ncontext.tracing.group(name=f\'A913: {who}\')\n'
        java = 'context.tracing().group("A944: " + said);\n'
        dotnet = 'await Context.Tracing.GroupAsync($"refund-a-renewal / 1: {said}");\nawait Context.Tracing.GroupAsync($@"A913: {who}");\n'
        self.assertEqual(journeys.step_marks(node, NAMES), [("A944", "A944: ${said}"), ("A913", "A913: ")])
        self.assertEqual(journeys.step_marks(python, NAMES), [("A943", "A943: {said}"), ("A913", "A913: {who}")])
        self.assertEqual(journeys.step_marks(java, NAMES), [("A944", "A944: ")])
        self.assertEqual(journeys.step_marks(dotnet, NAMES), [("refund-a-renewal / 1", "refund-a-renewal / 1: {said}"), ("A913", "A913: {who}")])

    def test_a_step_that_names_no_row_is_none(self):
        self.assertEqual(journeys.step_marks("test.step('opens the page', f); test.step('A9999: nothing', g)", NAMES), [])


class Traces(unittest.TestCase):
    def setUp(self):
        self.folder = pathlib.Path(tempfile.mkdtemp(prefix="kd-trace-"))
        self.addCleanup(__import__("shutil").rmtree, self.folder, True)

    def test_steps_frames_and_moments_of_the_runners_form(self):
        path = trace(self.folder / "trace.zip", [
            {"type": "context-options", "monotonicTime": 1000, "wallTime": 1},
            {"type": "screencast-frame", "sha1": "f1.jpeg", "timestamp": 1500},
            {"type": "before", "callId": "s1", "startTime": 1400, "title": "renew-and-pay / 1: her renewal is recorded", "class": "Test", "method": "step"},
            {"type": "screencast-frame", "sha1": "f2.jpeg", "timestamp": 42000},
            {"type": "after", "callId": "s1", "endTime": 42400},
            {"type": "screencast-frame", "sha1": "f3.jpeg", "timestamp": 50000},
            {"type": "screencast-frame", "sha1": "gone.jpeg", "timestamp": 51000}], {"f1.jpeg": JPEG + b"1", "f2.jpeg": JPEG + b"2", "f3.jpeg": JPEG + b"3"})
        held = journeys.read_trace(path)
        title = "renew-and-pay / 1: her renewal is recorded"
        self.assertEqual([each["title"] for each in held["steps"]], [title])
        self.assertEqual(len(held["frames"]), 3, "a frame whose picture the zip lacks is none")
        self.assertEqual(journeys.frame_of(held, title), JPEG + b"2")
        self.assertTrue(journeys.is_jpeg(journeys.frame_of(held, title)))
        self.assertEqual(journeys.moment(held, title), 41)
        self.assertEqual(journeys.at_clock(41), "0:41")
        self.assertIsNone(journeys.frame_of(held, "A944: not there"))
        self.assertIsNone(journeys.moment(held, "A944: not there"))
        self.assertEqual(journeys.frame_of(held, "renew-and-pay / 1"), JPEG + b"2", "a row's step by its name and a colon")
        self.assertEqual(journeys.moment(held, "renew-and-pay / 1"), 41)
        self.assertIsNone(journeys.frame_of(held, "renew-and-pay / 2"))
        self.assertIsNone(journeys.step_of(held, "renew-and-pay"), "a name that only opens the row's name is not it")

    def test_a_row_whose_step_was_named_at_run_time_is_found_expanded_the_last_of_several(self):
        path = trace(self.folder / "trace.zip", [
            {"type": "context-options", "monotonicTime": 0},
            {"type": "before", "callId": "a", "startTime": 100, "title": "A3: she says yes"}, {"type": "screencast-frame", "sha1": "1", "timestamp": 200},
            {"type": "after", "callId": "a", "endTime": 300},
            {"type": "before", "callId": "b", "startTime": 400, "title": "A3: she says no"}, {"type": "screencast-frame", "sha1": "2", "timestamp": 3500},
            {"type": "after", "callId": "b", "endTime": 3600}], {"1": JPEG + b"1", "2": JPEG + b"2"})
        held = journeys.read_trace(path)
        row, title = journeys.step_marks("await test.step(`A3: ${said}`, f)", ["A3", "A30"])[0]
        self.assertEqual((row, title), ("A3", "A3: ${said}"))
        self.assertIsNone(journeys.step_of(held, title), "the source's title is not the trace's")
        self.assertEqual(journeys.step_of(held, row)["title"], "A3: she says no", "the last, as for a title used twice")
        self.assertEqual(journeys.frame_of(held, row), JPEG + b"2")
        self.assertEqual(journeys.moment(held, row), 4)
        self.assertIsNone(journeys.step_of(held, "A30"))

    def test_a_group_of_another_binding_and_the_older_form_of_one_action(self):
        path = trace(self.folder / "trace.zip", [
            {"type": "before", "callId": "g1", "startTime": 10, "class": "Tracing", "method": "tracingGroup", "params": {"name": "A913: only Jo"}},
            {"type": "after", "callId": "g1", "endTime": 2010},
            {"type": "action", "metadata": {"apiName": "A943: listed", "startTime": 3000, "endTime": 4000}},
            {"type": "screencast-frame", "sha1": "a", "timestamp": 1000}], {"a": JPEG})
        held = journeys.read_trace(path)
        self.assertEqual([each["title"] for each in held["steps"]], ["A913: only Jo", "A943: listed"])
        self.assertEqual(journeys.frame_of(held, "A913: only Jo"), JPEG)
        self.assertEqual(journeys.moment(held, "A913: only Jo"), 2, "with no context's start, the first time the trace holds")

    def test_a_frame_named_by_its_own_file_in_the_zip_is_read(self):
        """Newer versions of the journey tool name a frame by `file`, its path in the zip, and keep none under `resources/`."""
        name = "screencast/page@b6f9-1797887250831.jpeg"
        path = self.folder / "trace.zip"
        events = [{"type": "context-options", "monotonicTime": 100},
                  {"type": "before", "callId": "s", "startTime": 200, "title": "step 0: the page opens"},
                  {"type": "screencast-frame", "pageId": "page@b6f9", "file": name, "width": 412, "height": 839, "timestamp": 1592.025},
                  {"type": "screencast-frame", "file": "screencast/gone.jpeg", "timestamp": 1600},
                  {"type": "after", "callId": "s", "endTime": 2000}]
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("1-trace.trace", "\n".join(json.dumps(each) for each in events))
            archive.writestr(name, JPEG + b"new")
        held = journeys.read_trace(path)
        self.assertEqual([each["picture"] for each in held["frames"]], [name], "a frame whose file the zip lacks is none")
        self.assertEqual(journeys.frame_of(held, "step 0: the page opens"), JPEG + b"new")

    def test_a_step_with_no_frame_before_its_end_has_the_first_frame_after_it(self):
        # Met in two real builds, 2026-12-22: a step of 37 ms whose only frame came just after its end stopped step 0, and passed when run again.
        path = trace(self.folder / "trace.zip", [{"type": "before", "callId": "s", "startTime": 563.8, "title": "A913: x"}, {"type": "after", "callId": "s", "endTime": 600.9},
                                                 {"type": "screencast-frame", "sha1": "late", "timestamp": 612.4},
                                                 {"type": "screencast-frame", "sha1": "later", "timestamp": 900}], {"late": JPEG + b"late", "later": JPEG + b"later"})
        self.assertEqual(journeys.frame_of(journeys.read_trace(path), "A913: x"), JPEG + b"late")

    def test_a_step_with_no_frame_at_all_has_none(self):
        path = trace(self.folder / "trace.zip", [{"type": "before", "callId": "s", "startTime": 1, "title": "A913: x"}, {"type": "after", "callId": "s", "endTime": 5}], {})
        self.assertIsNone(journeys.frame_of(journeys.read_trace(path), "A913: x"))

    def test_what_is_no_trace_is_said(self):
        (self.folder / "trace.zip").write_bytes(b"not a zip")
        with self.assertRaises(ValueError) as said:
            journeys.read_trace(self.folder / "trace.zip")
        self.assertIn("is not a trace the journey tool wrote", str(said.exception))

    def test_what_the_tool_wrote_under_a_folder(self):
        (self.folder / "j1-chromium").mkdir()
        for name in ("j1-chromium/video.webm", "j1-chromium/trace.zip", "j1-chromium/test-failed-1.png"):
            (self.folder / name).write_bytes(b"x")
        videos, traces = journeys.recorded(self.folder)
        self.assertEqual([path.name for path in videos], ["video.webm"])
        self.assertEqual([path.name for path in traces], ["trace.zip"])
        self.assertEqual(journeys.recorded(self.folder / "none"), ([], []))


if __name__ == "__main__":
    unittest.main()
