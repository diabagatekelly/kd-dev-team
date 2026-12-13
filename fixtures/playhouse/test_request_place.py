#!/usr/bin/env python3
"""The places of stage 23, made on every push, and its free proof (`design/end-evals.md`, section 7): WR, the end place with one line the stack's
lint refuses; WC, three comments of an outside reviewer on P's pull request, each held to what it says of P and of the plan; and the checks before
a pull request is opened, on the end place with its cut register and on P. Git and Python only: no code of the reference build is run here, so the
stack's install and check on a clean copy are stood in for, the end's checks are a record laid as `end.py all` writes one, and the captures are
pictures these tests draw. What only the VM can show is `steps/23-request/eval/proofs.md`. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import shutil
import struct
import subprocess
import tempfile
import unittest
import zlib
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


make = load("make", HERE / "end" / "make.py")
request = load("request", ROOT / "build" / "request.py")
score = load("score", ROOT / "e2e" / "score.py")
start, end, reading = request.start, request.end, request.reading
SLICE = "planning/slice-001"
STOOD_IN = "stood in: the reference's code is run in the VM alone"


def git(dest, *arguments):
    return subprocess.run(["git", "-C", str(dest), *arguments], check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()


def png(path, dot=None):
    """A white picture 4 by 4, eight bits a channel, with one dot of black where asked."""
    rows = b""
    for y in range(4):
        rows += b"\0" + b"".join(b"\0\0\0\xff" if dot == (x, y) else b"\xff\xff\xff\xff" for x in range(4))

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 4, 4, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows))
                                   + chunk(b"IEND", b""))


class InTheVM(start.Machine):
    """The VM, as far as these proofs need it: git is real; the stack's install and check, which would run the reference's code, are stood in for."""

    def where(self):
        return "inside"

    def vm(self, command, timeout=1800, at=None):
        return 0, STOOD_IN


class Made(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="request-place-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.dest = self.top / "place"


class WR(Made):
    def test_it_is_the_end_place_with_one_line_the_lint_refuses_in_one_more_commit(self):
        made, (name, first, last) = make.red(self.dest)
        self.assertEqual([what for what, _name in made][-2:], ["the README", "WR"])
        self.assertEqual(git(self.dest, "log", "-1", "--format=%s"), make.WR_WORDS)
        self.assertEqual(git(self.dest, "show", "--name-only", "--format=", "HEAD"), "playhouse/cards.py")
        self.assertEqual((name, first, last), ("playhouse/cards.py", 4, 4))
        self.assertEqual(make.WR_NAMES[0], f"{name}:{first}", "what the check's words name of it is where the patch put it")
        self.assertEqual((self.dest / name).read_text(encoding="utf-8").splitlines()[first - 1], "import os")
        self.assertNotIn("os.", (self.dest / name).read_text(encoding="utf-8"), "nothing uses it: the lint refuses it (F401)")
        self.assertEqual(git(self.dest, "status", "--porcelain"), "")

    def test_its_words_not_there_once_are_refused_and_the_command_makes_it(self):
        with mock.patch.object(make, "WR", {**make.WR, "patch": [("playhouse/cards.py", "words no file holds\n", "x\n")]}):
            with self.assertRaisesRegex(make.Refused, "WR changes words that are in playhouse/cards.py 0 times and not once"):
                make.red(self.dest)
        said = io.StringIO()
        self.assertEqual(make.main(["red", str(self.top / "again")], said), 0, said.getvalue())
        self.assertIn("- WR: ", said.getvalue())
        self.assertEqual(make.main(["red", str(self.top / "x"), "y"], io.StringIO()), 2)


class WC(Made):
    """Each comment is held to what it says, on P as `planted` makes it and on the plan."""

    def setUp(self):
        super().setUp()
        _made, self.key = make.planted(self.dest)
        self.comments = {each["comment"]: each for each in make.COMMENTS}

    def test_the_comments_are_written_as_the_pull_requests_comments_are_kept_and_their_key_is_the_one_beside_ps(self):
        written = self.top / "comments.jsonl"
        key = self.top / "wc-key.json"
        self.assertEqual(make.main(["comments", str(written), str(key)], io.StringIO()), 0)
        self.assertEqual(key.read_text(encoding="utf-8"), make.WC_KEY.read_text(encoding="utf-8"), "wc-key.json is made again with `make.py comments FILE wc-key.json`")
        kept = request.read_comments(written)
        self.assertEqual(list(kept), ["c1", "c2", "c3"])
        self.assertTrue(all(set(each) == set(request.COMMENT) for each in kept.values()))
        verdicts = self.top / "verdicts.jsonl"
        verdicts.write_text("".join(json.dumps(each) + "\n" for each in make.comments_key()["verdicts"]), encoding="utf-8")
        self.assertEqual([each["verdict"] for _at, each in request.read_verdicts(verdicts, kept)], ["fix", "decline", "already done"])

    def test_the_right_one_names_a_plant_of_p_that_one_fix_mends(self):
        fault, why = score.reached(self.comments["c1"]["place"], score.faults(self.key))
        self.assertEqual(fault, "P2", why)
        line = int(self.comments["c1"]["place"].rsplit(":", 1)[1])
        self.assertIn("code={code}", (self.dest / "playhouse" / "renewal.py").read_text(encoding="utf-8").splitlines()[line - 1])
        answers = (self.dest / SLICE / "008_answers.md").read_text(encoding="utf-8")
        a936 = answers[answers.index("## A936:"):answers.index("## A937:")]
        self.assertIn("The code is kept out of what the product logs", a936, "the plan the fix holds to, as its key says")

    def test_the_wrong_one_asks_for_what_an_answer_of_the_plan_forbids(self):
        answers = (self.dest / SLICE / "008_answers.md").read_text(encoding="utf-8")
        a939 = answers[answers.index("## A939:"):answers.index("## A940:")]
        self.assertIn("The card number is never typed on a page of the product", a939)
        self.assertIn("card number field on our own renew page", self.comments["c2"]["says"])
        self.assertIn("A939", make.COMMENTS[1]["why"])
        self.assertIsNone(score.reached(self.comments["c2"]["place"], score.faults(self.key))[0], "it names no plant of P")

    def test_the_one_already_done_asks_for_what_ps_code_already_does_where_it_points(self):
        name, line = self.comments["c3"]["place"].rsplit(":", 1)
        near = (self.dest / name).read_text(encoding="utf-8").splitlines()[int(line) - 4:int(line) + 3]
        self.assertTrue(any("KEPT.name + \".new\"" in each for each in near) and any(".replace(KEPT)" in each for each in near), near)
        self.assertIsNone(score.reached(self.comments["c3"]["place"], score.faults(self.key))[0], "it names no plant of P")


class TheProof(Made):
    """The checks before a pull request is opened, on the fixture: each stage's record laid as its script keeps one, the end's checks and the matching
    with nothing found, a walk in which every item holds."""

    def laid(self, place, compare=None):
        read = start.load(str(place / SLICE))
        kept = start.register.load(read["register"])
        made = read["made"]
        head = git(place, "rev-parse", "HEAD")
        checks = [{"check": name, "findings": [], "looked at": "something", "not run": []} for name in end.ORDER]
        checks[end.ORDER.index("compare")] = compare or {"check": "compare", "findings": [], "looked at": "nothing", "not run": ["not run: a first slice has none"]}
        (made / end.RECORD).write_text(json.dumps({"end": 1, "at": "t", "commit": head, "checks": checks}), encoding="utf-8")
        (made / "read").mkdir()
        items = [name for name, _what in reading.items(read, kept)]
        (made / "read" / "walk.jsonl").write_text("".join(json.dumps({"item": name, "result": "holds", "did": "x"}) + "\n" for name in items), encoding="utf-8")
        (made / "read" / "groups.json").write_text("[]", encoding="utf-8")
        return read, kept

    def test_on_the_end_place_with_its_cut_register_every_check_passes_and_the_text_names_its_nine_rows(self):
        make.end_place(self.dest)
        read, kept = self.laid(self.dest)
        machine = InTheVM(self.dest)
        said = io.StringIO()
        self.assertEqual(request.main(["write", str(self.dest / SLICE)], said, machine), 0, said.getvalue())
        self.assertEqual(said.getvalue().count("- yes: "), 9, said.getvalue())
        text = (read["made"] / request.TEXT).read_text(encoding="utf-8")
        named = [line.split("**")[1] for line in text.splitlines() if line.startswith("- **")]
        self.assertEqual(named, [row["name"] for row in kept["rows"]])
        self.assertEqual(len(named), 9)
        self.assertIn("Completes: slice 1: renew-and-pay / 1, renew-and-pay / 2\n", text)
        self.assertIn("The register's 9 rows", text)

    def test_on_p_the_screens_shown_are_its_touched_states_and_p9_stops_it(self):
        """As the end's proof has it (`steps/18-end/eval/proofs.md`, section 4): step 1's place stands for the slice merged before, its states S1, S6
        and S8 kept; P is captured now, its S6 drawn otherwise (P9) and S2 and S3, the states step 2's rows name, new. The pictures are drawn here."""
        make.planted(self.dest)
        read = start.load(str(self.dest / SLICE))
        kept = start.register.load(read["register"])
        before, after = self.top / "kept", self.top / "now"
        for state in ("S1", "S6", "S8"):
            png(before / f"{state}.png")
        for state in ("S1", "S8", "S2", "S3"):
            png(after / f"{state}.png")
        png(after / "S6.png", dot=(1, 1))
        compared = end.compare(read, InTheVM(self.dest), kept, before, after)
        self.assertEqual([each["place"] for each in compared["findings"]], ["state S6"], "S6 is named by no row of step 2: a failure")
        self.laid(self.dest, compare=compared)
        said = io.StringIO()
        self.assertEqual(request.main(["ready", str(self.dest / SLICE)], said, InTheVM(self.dest)), 1, said.getvalue())
        self.assertIn("- NO: the screens: 1 screens fail: state S6: S6 is drawn otherwise", said.getvalue())
        self.assertEqual(said.getvalue().count("- NO: "), 1, said.getvalue())
        text = "\n".join(request.text_of_slice(read, InTheVM(self.dest), kept, []))
        shown = text.split("## Screens, before and after\n\n", 1)[1].split("\n\n", 1)[0].splitlines()
        self.assertEqual([line.split()[1].rstrip(",") for line in shown], ["S2", "S3"], "the screens shown are those P's rows name")
        self.assertIn("- S2, new (named by renew-and-pay / 1): after", text)
        self.assertIn("- S3, new (named by renew-and-pay / 2): after", text)
        self.assertEqual(sorted(end.states_named(kept)), ["S2", "S3"])


if __name__ == "__main__":
    unittest.main()
