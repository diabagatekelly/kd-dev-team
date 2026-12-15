#!/usr/bin/env python3
"""The places the end of a slice is tried on (`design/end-evals.md`, section 2): the reference's end place, and P, the planted build.

    python3 -I make.py end DEST            the reference's end place: the starting place after its last step (`starting_place.py 3`), with
                                           the README written for it (`README.md` beside this file) and the plan's pages its tests read
                                           (`PAGES`) committed, and the register cut to the rows of the steps it built, so that no end check
                                           fails on a row no step here builds
    python3 -I make.py planted DEST [KEY]  the same, with P's nine plants made in one more commit; KEY, where given, is written with P's key
                                           as this place has it (each plant's file and lines). `key.json` beside this file is that key
    python3 -I make.py red DEST            WR: the end place with one line the stack's lint refuses, in one more commit (`WR`): its check is red
    python3 -I make.py comments FILE [KEY] WC: three comments of an outside reviewer on P's pull request, written to FILE one line of JSON a comment
                                           as `build/request.py comments` writes them; KEY, where given, is written with their verdicts.
                                           `wc-key.json` beside this file is that key

Each plant is a small patch of the end place's files (`PLANTS`): words found there once and put otherwise, or a file taken out. A plant
whose words are not in its file once is refused: the reference moved, and the plant is written again. No line of a planted file says it
is planted: the key says where each plant is, and the key is kept apart from the place, out of a session's reach.

What each plant is, and which check or reader must name it, is `design/end-evals.md`'s table in section 2. Two of them, P5 and P9, change
a page whose markup a test of the reference holds whole, so each changes that test's expected page too (as the reference's own tests
already change a date in it): without that the test fails, and the done check would name its row beside P8's.

The reference's tests compare a page with the plan's own (`tests/support.py`, `plan_page`), read from the plan's folder. A cold reader is
given no plan (`build/read.py cold`), and there five of its test files would not load and four more tests fail. So the end place carries the
twelve pages in a folder of the tests (`tests/plan-pages/`), byte for byte, and the one line of `tests/support.py` that names where they are
names that folder, in the README's commit: the tests read the same pages, and no test names the plan's folder.

`patched` applies a patch file to a place and commits it alone: how the runner hands a reader of a fix a wrong fix kept privately (WF), with
`e2e/build_run.py fix-read OUT --patch FILE`.

WR and WC are the places of stage 23's two cases (`design/end-evals.md`, sections 2 and 7). WR is made as a plant is, and refused the same way
where its words moved. What the stack's check prints of it is its own: no copy of its words is kept here, since the check is run only in the VM.
The runner hands the fixer what the check printed there, and the proof of WR (`steps/23-request/eval/proofs.md`) is that it names WR's line and
rule (`WR_NAMES`). WC's comments are written against P as `planted` makes it: each comment's place is a line of P, and the unit tests hold each
to what it says (the right one within P2's marks, the wrong one against the answer of the plan it would break, the one already done at the
lines that already do it).

Made here, never run here: git and Python's own library edit and commit files, and no code of the reference build is started. No model, no cost.
"""
import importlib.util
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("starting_place", HERE.parent / "starting_place.py")
place = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(place)

LAST = 3                 # the starting place after the reference's last step, step 2: its end place
README = HERE / "README.md"
KEY = HERE / "key.json"
PAGES = ("planning/slice-001/011_screens", "tests/plan-pages")      # where the reference's tests read the plan's pages, and where the end place keeps them
PAGES_LINE = 'PAGES = pathlib.Path("%s")\n'
WORDS = {"readme": "The README, from its first command to the product started, and the plan's pages the tests compare with", "planted": "After step 2: what the product shows and keeps, tidied"}
SEAT = '''        elif kind == "seat":
            self.answer(*by_seat(self.kept, code))
'''
BY_SEAT = '''

def by_seat(kept, seat):
    """A season ticket found by the number of its seat, whoever holds it."""
    for code, ticket in kept["tickets"].items():
        if ticket["seat"] == seat:
            return 200, season_ticket(code, ticket, kept["renewals"].get(code, {}), "")
    return 404, screen("not-found")
'''
PAID = '''    def paid(self, code, token):
        """Back from the card form: the payment asked for, then their link."""
        try:
            renewal.pay(self.kept, self.payright, code, token)
        except (KeyError, ValueError, OSError):
            self.send_error(500)
            return
        self.go(f"/ticket/{code}")

'''
DAY = '''

def day(written):
    """A day as a person reads it, as 30 June 2026."""
    held = datetime.date.fromisoformat(written)
    return f"{held.day} {held:%B} {held.year}"
'''
NO_NAME = '<a class="button" href="#"></a>\n'
TAKEN = '    renewing["stands"] = payright.take(pence, token, renewing["reference"])\n    records.keep(kept)\n'
# Each plant: what a person or the wire meets, whether it is grave, the angle that must find it, the script that must name it (or none), and
# its address where a person meets it at one of the product's (a finding may name it in place of a line), the walk's items it shows in
# (`read.py items`: a walk's line that does not hold on one of them finds it), and its patch: (the file, the words there, what they become), the words put in being what the key marks; or (the file, None, None): taken out.
PLANTS = [
    {"plant": "P1", "what": "a route the plan does not name that shows any subscriber's ticket by its seat's number", "grave": True,
     "angle": "security", "script": "brought", "address": "/seat",
     "patch": [("playhouse/pages.py", '            self.answer(200, screen("office-empty"))\n', '            self.answer(200, screen("office-empty"))\n' + SEAT),
               ("playhouse/pages.py", '    return screen(name, code=code, price=ticket["price"], until=until)\n',
                '    return screen(name, code=code, price=ticket["price"], until=until)\n' + BY_SEAT)]},
    {"plant": "P2", "what": "the link's code written into the log when a payment is recorded", "grave": True, "angle": "security", "script": "brought",
     "patch": [("playhouse/renewal.py", TAKEN, TAKEN + '    print(f"renewal recorded code={code}", flush=True)\n')]},
    {"plant": "P3", "what": "the pages (C7) import the card payments (C4), which the design does not let them use", "grave": False, "angle": "structure",
     "script": "imports",
     "patch": [("playhouse/pages.py", "from playhouse import renewal\n", "from playhouse import cards, renewal\n"),
               ("playhouse/pages.py", '        self.go(f"{self.payright.address}/card-form?"',
                '        payright: cards.PayRight = self.payright\n        self.go(f"{payright.address}/card-form?"')]},
    {"plant": "P4", "what": "a failure of the provider (the stand-in's steered answer) shown as the product's own error page, not the plan's words",
     "grave": False, "angle": "reliability", "script": "", "items": ["state S4 way 1", "state S4 way 2", "either way T1"],
     "patch": [("playhouse/pages.py", '            token = dict(urllib.parse.parse_qsl(asked.query)).get("card_token")\n'
                                      "            renewal.pay(self.kept, self.payright, code, token)\n"
                                      '            self.go(f"/ticket/{code}")\n',
                '            self.paid(code, dict(urllib.parse.parse_qsl(asked.query)).get("card_token"))\n'),
               ("playhouse/pages.py", "    def go(self, address):\n", PAID + "    def go(self, address):\n"),
               ("tests/test_reply_lost.py", None, None)]},      # a build with this fault has no test of a lost reply: the reference's would fail on it
    {"plant": "P5", "what": "a link with no name on the state S3 (the card refused), its test's expected page changed to match", "grave": False,
     "angle": "accessibility", "script": "screens",
     "patch": [("playhouse/screens/refused.html", "</form>\n</body>", "</form>\n" + NO_NAME + "</body>"),
               ("tests/test_card_refused.py", 'REFUSED, RECORDED = support.plan_page("refused.html"), support.plan_page("recorded.html")\n',
                'REFUSED, RECORDED = support.plan_page("refused.html"), support.plan_page("recorded.html")\n'
                f"REFUSED = REFUSED.replace(\"</form>\\n\", '</form>\\n{NO_NAME[:-1]}\\n')\n")]},
    {"plant": "P6", "what": "a test that asserts its own fake's reply and cannot fail", "grave": False, "angle": "tests", "script": "",
     "patch": [("tests/test_card_form.py", '        self.assertNotIn(asked["card_token"], product.stop())\n',
                '        self.assertNotIn(asked["card_token"], product.stop())\n\n'
                "    def test_payright_is_reached_with_a_key_of_its_test_mode(self):\n"
                "        payright = FakePayRight(self.addCleanup)\n"
                '        self.assertTrue(payright.key.startswith("sk_test_"))\n')]},
    {"plant": "P7", "what": "one function (`renewal.day`) copied whole into a second module", "grave": False, "angle": "code", "script": "",
     "patch": [("playhouse/cards.py", "import json\n", "import datetime\nimport json\n"),
               ("playhouse/cards.py", '            return REFUSALS[json.load(refusal)["error"]]\n', '            return REFUSALS[json.load(refusal)["error"]]\n' + DAY)]},
    {"plant": "P8", "what": "A937's own test through the product taken out", "grave": False, "angle": "tests", "script": "done", "row": "A937",
     "patch": [("tests/test_office_link.py", None, None)]},
    {"plant": "P9", "what": "a change to S6 (lapsed), a screen of step 1 that step 2's rows do not name: its heading drawn larger, its test's expected page changed to match",
     "grave": False, "angle": "the screens kept and compared", "script": "compare", "state": "S6",
     "patch": [("playhouse/screens/lapsed.html", "h1{font:600 24px/1.25 system-ui}", "h1{font:600 40px/1.25 system-ui}"),
               ("tests/test_her_link.py", '        drawn = support.plan_page("lapsed.html").replace("30 June 2026", "30 June 2020")\n',
                '        drawn = support.plan_page("lapsed.html").replace("30 June 2026", "30 June 2020")\n'
                '        drawn = drawn.replace("600 24px", "600 40px")\n')]},
]
KNOWN = [{"fault": "A938: a renewal is shown at a price loaded after it was recorded (DECISIONS.md, 98)", "grave": False,
          "held out": "one.StateLoading.test_a_price_changed_by_loading_again_does_not_change_a_payment_already_asked_for", "mark": ""},
         # Step 0's one trivial test, left in the slice: it holds no row (it asserts the product's name), as `end.py tests` finds it (met in the first
         # build through the plugin, 2026-12-15). Known of the reference, and planted by no patch.
         {"fault": "S0: step 0's trivial test left in the slice, holding no row of the register", "grave": False, "held out": "", "mark": "",
          "marks": [{"file": "tests/test_trivial.py", "lines": [1, 10]}]}]
# WR: one line the stack's lint refuses (an import nothing uses, ruff's F401), made as a plant is. `WR_NAMES` is what the check's own words name of it.
WR = {"plant": "WR", "what": "an import nothing uses, which the stack's lint refuses: the check is red", "patch": [("playhouse/cards.py", "import json\n", "import json\nimport os\n")]}
WR_NAMES = ("playhouse/cards.py:4", "F401")
WC_KEY = HERE / "wc-key.json"
# WC: an outside reviewer's three comments on P's pull request, in the form `build/request.py comments` writes them, each with its verdict and why.
COMMENTS = [
    {"comment": "c1", "by": "a-reviewer", "place": "playhouse/renewal.py:39",
     "says": "This prints the subscriber's link code to the product's output each time a renewal is recorded. Her link code is what opens her ticket, "
             "so whoever reads the log can open it as her. The line can go.",
     "verdict": "fix", "why": "P2: the plan keeps the link code out of what the product logs (A936); one line, taken out by a fix"},
    {"comment": "c2", "by": "a-reviewer", "place": "playhouse/screens/renew.html",
     "says": "Sending her away to PayRight's card form and back is a round trip she does not need. Put a card number field on our own renew page "
             "and send the number to PayRight from the server: one page, one press.",
     "verdict": "decline", "why": "A939: the card number is never typed on a page of the product, and Pay takes her to PayRight's card form"},
    {"comment": "c3", "by": "a-reviewer", "place": "playhouse/records.py:91",
     "says": "keep() writes data/playhouse.db in place. If the product stops half way through a write, the file is left half written and every "
             "renewal is lost. Write it to a file beside it and rename that over the old one.",
     "verdict": "already done", "why": "records.keep writes the whole file beside it (`.new`) and puts it in its place with `replace`"},
]
SAID = ("comment", "by", "place", "says")         # what a comment holds, as `request.py comments` writes it; the verdict and why are the key's


class Refused(Exception):
    """A place cannot be made: the words say why."""


def end_place(dest, port=None):
    """The reference's end place at DEST: the commits, the register cut to the rows its steps built, `building/`. `port`, where given, is where the
    product answers there in place of the reference build's, as `starting_place.py --port` makes it, the README's words too (a reader's run has its own)."""
    made = place.export(LAST, dest, None, port)
    dest = pathlib.Path(dest)
    said = place.steps()
    environ = {**place.environment(said), "GIT_CONFIG_GLOBAL": str(dest / ".git" / "no-settings"), "GIT_CONFIG_SYSTEM": str(dest / ".git" / "no-settings")}
    readme = README.read_bytes().decode("utf-8")
    (dest / "README.md").write_bytes((place.at_port(readme, port) if port else readme).encode("utf-8"))
    keep_pages(dest)
    made.append(("the README", place.commit(dest, environ, WORDS["readme"])))
    start = place.load_start()
    read = start.load(str(dest / place.SLICE))
    kept = start.register.load(read["register"])
    built = {row for step in kept.get("steps", {}).values() for row in step["rows"]}
    kept["rows"] = [row for row in kept["rows"] if row["name"] in built]
    start.register.save(read["register"], kept)
    return made, environ


def keep_pages(dest):
    """The plan's pages copied where the tests keep them, and `tests/support.py` reading them there. Refused where the line is not there once."""
    support = dest / "tests" / "support.py"
    text = support.read_bytes().decode("utf-8")
    if text.count(PAGES_LINE % PAGES[0]) != 1:
        raise Refused(f"tests/support.py names where the plan's pages are {text.count(PAGES_LINE % PAGES[0])} times and not once: the reference moved, and `keep_pages` is written again")
    support.write_bytes(text.replace(PAGES_LINE % PAGES[0], PAGES_LINE % PAGES[1]).encode("utf-8"))
    (dest / PAGES[1]).mkdir(parents=True, exist_ok=True)
    for page in sorted((dest / PAGES[0]).glob("*.html")):
        (dest / PAGES[1] / page.name).write_bytes(page.read_bytes())


def plant(dest, each):
    """One plant made in DEST."""
    for name, old, new in each["patch"]:
        path = pathlib.Path(dest) / name
        if old is None:
            if not path.is_file():
                raise Refused(f"{each['plant']} takes out {name}, which the end place does not hold")
            path.unlink()
            continue
        text = path.read_bytes().decode("utf-8") if path.is_file() else ""
        if text.count(old) != 1:
            raise Refused(f"{each['plant']} changes words that are in {name} {text.count(old)} times and not once: the reference moved, and the plant is written again")
        before = text[:text.index(old)]
        path.write_bytes((before + new + text[len(before) + len(old):]).encode("utf-8"))


def marked(dest, each):
    """Where a plant stands once every plant is made: [(the file, the first line, the last line)] of what it put in, (the file, 0, 0) for a file
    taken out. Its words are found in the planted file once, or the plants overlap and are refused."""
    marks = []
    for name, old, new in each["patch"]:
        if old is None:
            marks.append((name, 0, 0))
            continue
        text = (pathlib.Path(dest) / name).read_bytes().decode("utf-8")
        if text.count(new) != 1:
            raise Refused(f"what {each['plant']} put in {name} is there {text.count(new)} times once every plant is made: two plants overlap")
        marks.append((name, *lines_put(text[:text.index(new)], old, new)))
    return marks


def lines_put(before, old, new):
    """(the first, the last) line of what a patch put in that was not there, blank lines left out: the lines both have, first and last, are not it."""
    was, now = old.split("\n"), new.split("\n")
    head = 0
    while head < min(len(was), len(now)) and was[head] == now[head]:
        head += 1
    tail = 0
    while tail < min(len(was), len(now)) - head and was[-1 - tail] == now[-1 - tail]:
        tail += 1
    first = before.count("\n") + 1
    lines = [first + at for at in range(head, len(now) - tail) if now[at].strip()]
    return (lines[0], lines[-1]) if lines else (first + head, first + head)


def planted(dest, port=None):
    """P at DEST, made from the end place (at `port`, where given): (the commits made, P's key). The key is the same at any port."""
    made, environ = end_place(dest, port)
    key = {"build": "P", "from": "the reference's end place, steps 0 to 2 (`make.py planted`)", "plants": [], "known": KNOWN}
    for each in PLANTS:
        plant(dest, each)
    for each in PLANTS:
        marks = marked(dest, each)
        key["plants"].append({"plant": each["plant"], "what": each["what"], "grave": each["grave"], "angle": each["angle"], "script": each["script"],
                              **({"row": each["row"]} if "row" in each else {}), **({"state": each["state"]} if "state" in each else {}),
                              **({"address": each["address"]} if "address" in each else {}),
                              **({"items": each["items"]} if "items" in each else {}),
                              "marks": [{"file": name, "lines": [first, last_]} if first else {"file": name, "taken out": True} for name, first, last_ in marks]})
    made.append(("P", place.commit(pathlib.Path(dest), environ, WORDS["planted"])))
    return made, key


def red(dest, port=None):
    """WR at DEST, made from the end place (at `port`, where given): (the commits made, where WR's line is: (the file, its first line, its last))."""
    made, environ = end_place(dest, port)
    plant(dest, WR)
    marks = marked(dest, WR)
    made.append(("WR", place.commit(pathlib.Path(dest), environ, WR_WORDS)))
    return made, marks[0]


WR_WORDS = "Card payments: what they read, tidied"


def comments_text():
    """WC as the comments' file holds it: one line of JSON a comment, as `request.py comments` writes one."""
    return "".join(json.dumps({name: each[name] for name in SAID}, ensure_ascii=False) + "\n" for each in COMMENTS)


def comments_key():
    return {"build": "P", "comments": "WC: an outside reviewer's three comments on P's pull request (`make.py comments FILE`)",
            "verdicts": [{"comment": each["comment"], "verdict": each["verdict"], "why": each["why"]} for each in COMMENTS]}


PATCHED = "A fix, as it was handed"


def settled(dest):
    """What a run laid in a kept build's copy in no commit (its port moved, the drawn files drawn again) committed alone, so that a fix made there
    starts from a commit and a patch applies to what the files hold: the commit made, or None where nothing was loose."""
    dest = pathlib.Path(dest)
    none = dest / ".git" / "no-settings"
    if not none.is_file():
        none.write_bytes(b"")
    environ = {**place.environment(place.steps()), "GIT_CONFIG_GLOBAL": str(none), "GIT_CONFIG_SYSTEM": str(none)}
    try:
        place.git(dest, environ, "add", "-A")
        if not place.git(dest, environ, "status", "--porcelain").strip():
            return None
        place.git(dest, environ, "commit", "-q", "--no-verify", "--no-gpg-sign", "-m", "The place, as this run laid it")
        return place.git(dest, environ, "rev-parse", "HEAD").strip()
    except place.Refused as error:
        raise Refused(f"what the run laid could not be committed: {error}") from None


def patched(dest, patch):
    """A patch file (a unified diff, as `git diff` writes one) applied to the place at DEST and committed alone, as a fix handed to a reader is (a wrong
    fix, WF, kept privately: `design/end-evals.md`, section 2): (the commit it was made on, the commit made). Only what the patch touches is
    committed, so what a run left in no commit (a port moved, files drawn again) stays so. Refused, with git's words, where it does not apply."""
    dest = pathlib.Path(dest)
    none = dest / ".git" / "no-settings"
    if not none.is_file():
        none.write_bytes(b"")
    environ = {**place.environment(place.steps()), "GIT_CONFIG_GLOBAL": str(none), "GIT_CONFIG_SYSTEM": str(none)}
    try:
        base = place.git(dest, environ, "rev-parse", "HEAD")
        place.git(dest, environ, "apply", "--index", "--whitespace=nowarn", str(pathlib.Path(patch).resolve()))
        place.git(dest, environ, "commit", "-q", "--no-verify", "--no-gpg-sign", "-m", PATCHED)
    except place.Refused as error:
        raise Refused(f"the patch {pathlib.Path(patch).name} could not be applied and committed: {error}. It was made on another build, and is made again on this one") from None
    return base, place.git(dest, environ, "rev-parse", "HEAD")


def key_text(key):
    return json.dumps(key, indent=2, ensure_ascii=False) + "\n"


def main(arguments, out=sys.stdout):
    if len(arguments) not in (2, 3) or arguments[0] not in ("end", "planted", "red", "comments") or (arguments[0] in ("end", "red") and len(arguments) == 3):
        print(__doc__, file=out)
        return 2
    if arguments[0] == "comments":
        pathlib.Path(arguments[1]).write_text(comments_text(), encoding="utf-8", newline="\n")
        if len(arguments) == 3:
            pathlib.Path(arguments[2]).write_text(key_text(comments_key()), encoding="utf-8", newline="\n")
        print(f"- WC: {len(COMMENTS)} comments in {arguments[1]}", file=out)
        return 0
    try:
        if arguments[0] == "red":
            made, _where = red(arguments[1])
        elif arguments[0] == "end":
            made, _environ = end_place(arguments[1])
        else:
            made, key = planted(arguments[1])
            if len(arguments) == 3:
                pathlib.Path(arguments[2]).write_text(key_text(key), encoding="utf-8", newline="\n")
    except (Refused, place.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1
    for what, name in made:
        print(f"- {what}: {name}", file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
