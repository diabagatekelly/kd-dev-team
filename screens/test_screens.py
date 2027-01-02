"""The screens' script: what no state shows, what is refused of a system, a state and a page, the drawing and its mark. No model."""
import importlib.util
import io
import os
import pathlib
import re
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import screens  # noqa: E402

_spec = importlib.util.spec_from_file_location("design_fixture", pathlib.Path(__file__).resolve().parent.parent / "designing" / "test_design.py")
fixture = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fixture)

DESIGN = fixture.DESIGN.replace("## B1:", """## C3: Subscriber and office pages
Side: tactical
Does: Shows a renewal and its payment as they stand, and takes the renewal and the refund.
Home of: renew-and-pay / 1, refund-a-renewal / 1
Uses: C1

## B1:""", 1)
SYSTEM = """# Design system
Platform: a browser, on a desk and on a phone
Direction: quiet and exact, like a well kept ledger
Not: playful; nothing moves that does not have to
Approved: the ledger direction (the user, 2026-11-28: "yes, that one")

## Tokens
| Token | Value | For |
|---|---|---|
| colour-ink | #1a1a1a | body text |
| colour-paper | #ffffff | the page |
| colour-danger | #b00020 | a failure |
| type-body | 16px/1.5 system-ui | body text |
| space-2 | 8px | between related things |
| radius-1 | 4px | buttons and fields |

## Pairs
| Text | On | Use |
|---|---|---|
| colour-ink | colour-paper | body |
| colour-danger | colour-paper | body |

## Patterns
- button: ink on paper, radius-1, space-2 inside; focus: a 2px ink outline; unavailable: aria-disabled with the reason beside it
- field: a label above, in words; an error below it in danger
- message: a region that is announced, above what it speaks of

## None, deliberately
- shadow: nothing floats
- motion: nothing moves
"""


def page(body, style="body{color:#1a1a1a;background:#ffffff}", head='<meta name="viewport" content="width=device-width, initial-scale=1"><title>Season tickets</title>',
         lang=' lang="en"'):
    return f"<!doctype html><html{lang}><head>{head}<style>{style}</style></head><body>{body}</body></html>"


ROWS = "".join(f'<tr><td><span data-example="a renewal">Renewal {n}</span></td><td>paid</td></tr>' for n in range(20))
APPROVED = page('<h1>Season tickets</h1><p role="status">Your renewal is recorded.</p><p role="alert">Your card was refused.</p>'
                '<form><label for="card">Card number</label><input id="card"><button>Pay and renew</button><button aria-busy="true">Paying</button></form>')
PAGES = {
    "renew.html": page('<h1>Renew your season ticket</h1><form><label for="card">Card number</label><input id="card"><button>Pay and renew</button></form>'),
    "recorded.html": page('<h1>Your renewal</h1><p role="status">Your renewal is recorded.</p><a href="#">Back to your tickets</a>'),
    "pending.html": page('<h1>Your renewal</h1><p role="status">We are still waiting to hear whether your payment went through.</p><button>Look again</button>'),
    "office.html": page(f'<h1>Renewals</h1><p role="status"></p><table><thead><tr><th>Renewal</th><th>State</th></tr></thead><tbody>{ROWS}</tbody></table><button>Refund</button>'),
    "office-empty.html": page('<h1>Renewals</h1><p>No renewals yet.</p><table><thead><tr><th>Renewal</th><th>State</th></tr></thead><tbody></tbody></table>'),
    "refunded.html": page(f'<h1>Renewals</h1><p role="status">Refunded.</p><table><thead><tr><th>Renewal</th></tr></thead><tbody>{ROWS}</tbody></table>'),
}
SCREENS = """# Screens: slice 1

Part: C3

## S1: Ready to renew
Screen: Renew
Shows: renew-and-pay / 1
Mockup: renew.html
Enters by: opening the renewal page
Says: "Renew your season ticket"
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Pay and renew -> S2; Pay and renew -> S3

## S2: Renewal recorded
Screen: Your renewal
Shows: renew-and-pay / 1, A1
Mockup: recorded.html
Enters by: the payment is taken
Says: "Your renewal is recorded."
Announced: polite
Focus: the message
Leaves by: Back to your tickets -> S1

## S3: Payment not yet known
Screen: Your renewal
Shows: renewal-payment.pending, T1
Mockup: pending.html
Enters by: the payment request got no reply
Says: "We are still waiting to hear whether your payment went through."
Announced: polite
Focus: the message
Leaves by: Look again -> S2; Look again -> S3

## S4: The office's renewals
Screen: Renewals
Shows: refund-a-renewal / 1
Mockup: office.html
Enters by: the office opens the list
Says: "Renewals"
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Refund -> S6

## S5: No renewals yet
Screen: Renewals
Shows: refund-a-renewal / 1
Mockup: office-empty.html
Enters by: the office opens the list before anyone has renewed
Says: "No renewals yet."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: nothing: there is nothing to act on until someone renews

## S6: Refunded
Screen: Renewals
Shows: refund-a-renewal / 1
Mockup: refunded.html
Enters by: the office refunds a renewal
Says: "Refunded."
Announced: polite
Focus: the row refunded
Leaves by: Refund -> S6

## Not shown
- renewal-payment.lost: a dispute is not in this slice; nothing of it reaches a screen yet.
"""


class Slice(fixture.Slice):
    def setUp(self):
        super().setUp()
        before = os.environ.get("KD_BROWSER")
        os.environ["KD_BROWSER"] = "none"   # no page is opened unless a test says with what
        self.addCleanup(lambda: os.environ.pop("KD_BROWSER") if before is None else os.environ.__setitem__("KD_BROWSER", before))
        code, said = self.run_("draw", DESIGN)
        assert code == 0, said
        self.lay({"design-system.md": SYSTEM, "design-system.html": APPROVED, "slice-001/011_screens.md": SCREENS, **{f"slice-001/011_screens/{name}": text for name, text in PAGES.items()}})

    def ask(self, command="draw", **files):
        self.lay({(name if "/" in name or name.startswith("design-system.") else f"slice-001/011_screens/{name}"): text for name, text in files.items()})
        said = io.StringIO()
        code = screens.main([command, str(self.folder)], said)
        return code, said.getvalue()

    def screens(self, old, new):
        assert old in SCREENS, old
        return {"slice-001/011_screens.md": SCREENS.replace(old, new)}

    def system(self, old, new):
        assert old in SYSTEM, old
        return {"design-system.md": SYSTEM.replace(old, new)}

    def refused(self, words, **files):
        code, said = self.ask(**files)
        self.assertEqual(code, 1, said)
        self.assertIn(words, said)


class Draw(Slice):
    def test_screens_that_hold_are_drawn_with_a_criterion_for_each_state(self):
        code, said = self.ask()
        self.assertEqual(code, 0, said)
        self.assertIn("6 states on 3 screens, 6 pages; 5 things a person is shown have their state, 1 have none in this slice; 0 decisions wait for the owner; 0 go back", said)
        drawn = (self.folder / "011_screened.md").read_text(encoding="utf-8")
        self.assertRegex(drawn, r"<!-- drawn from: \d+; waiting: 0; back: 0 -->")
        self.assertIn('- **S3 / shown**: Given the payment request got no reply, then the screen says "We are still waiting to hear whether your payment went through.".', drawn)
        self.assertIn("- **S3 / heard**: it is announced (polite) without the page loading again.", drawn)
        self.assertIn("- **S5 / out**: nothing: there is nothing to act on until someone renews", drawn)
        self.assertIn("Page: 011_screens/pending.html", drawn)
        self.assertIn("## Not checked here", drawn)
        self.assertEqual(screens.state(self.folder), "drawn, 0 waiting, 0 back")

    def test_a_page_changed_after_the_drawing_makes_it_stale(self):
        self.ask()
        self.lay({"slice-001/011_screens/renew.html": PAGES["renew.html"].replace("Pay and renew", "Pay")})
        self.assertIn("stale", screens.state(self.folder))

    def test_the_design_system_changed_after_the_drawing_makes_it_stale(self):
        self.ask()
        self.lay(self.system("quiet and exact", "calm and exact"))
        self.assertIn("stale", screens.state(self.folder))

    def test_with_no_design_drawn_there_is_nothing_to_show(self):
        (self.folder / "010_designed.md").unlink()
        self.refused("no design drawn")

    def test_a_slice_with_no_screen_says_so_in_a_line(self):
        code, said = self.ask(**{"slice-001/011_screens.md": "No screen: the slice is a nightly job; nobody sees it.\n"})
        self.assertEqual(code, 0, said)
        self.assertIn("no screen: no state is drawn", said)
        self.assertEqual(screens.state(self.folder), "drawn, 0 waiting, 0 back")

    def test_a_skip_at_the_users_word_is_drawn_as_a_risk(self):
        code, said = self.ask(**{"slice-001/011_screens.md": "Skipped at the user's word, 2026-11-28: \"Skip the screens.\"\n"})
        self.assertEqual(code, 0, said)
        self.assertIn("left to whoever builds it", (self.folder / "011_screened.md").read_text(encoding="utf-8"))

    def test_a_decision_for_the_owner_waits_and_is_counted(self):
        code, said = self.ask(**self.screens("## Not shown", "## O1: Whether a refund asks first\nSays: Whether Refund asks \"are you sure\".\nOptions: ask | do it and offer undo\n"
                                                             "Recommended: ask.\nIf left: it asks.\nHarm: low\n\n## Not shown"))
        self.assertEqual(code, 0, said)
        self.assertIn("1 decisions wait for the owner", said)
        self.assertEqual(screens.state(self.folder), "drawn, 1 waiting, 0 back")

    def test_what_goes_back_names_its_stage_the_design_among_them(self):
        code, said = self.ask(**self.screens("## Not shown", "## Goes back\n- design: the office's list needs renewals with their subscriber's name, and no part offers both.\n\n## Not shown"))
        self.assertEqual(code, 0, said)
        self.assertEqual(screens.state(self.folder), "drawn, 0 waiting, 1 back")
        self.refused("names the stage whose it is", **self.screens("## Not shown", "## Goes back\n- the build: sort it out.\n\n## Not shown"))


class Shown(Slice):
    def test_next_lists_what_no_state_shows_and_the_tactical_parts(self):
        (self.folder / "011_screens.md").unlink()
        code, said = self.ask("next")
        self.assertEqual(code, 0)
        self.assertIn("0 of 6 things a person is shown have their state; 6 are left", said)
        self.assertIn("- renewal-payment.lost: a state of A renewal payment", said)
        self.assertIn("- A1: chosen: Every payment request", said)
        self.assertIn("- T1: an open fact (high)", said)
        self.assertNotIn("- A2:", said)   # an answer with no criterion is the design's, and no screen's
        self.assertIn("C2 (Card payments), C3 (Subscriber and office pages)", said)
        self.assertIn("6 tokens and 2 pairs", said)

    def test_next_hands_them_out_a_few_at_a_time_and_a_range_is_placed_in_one_line(self):
        (self.folder / "011_screens.md").unlink()
        code, said = self.ask("next")
        self.assertNotIn(" more: give these", said)
        said = io.StringIO()
        screens.main(["next", str(self.folder), "2"], said)
        self.assertIn("and 4 more: give these their state", said.getvalue())
        self.assertEqual(said.getvalue().count("\n- "), 2)

    def test_a_state_a_person_is_shown_with_no_screen_state_is_refused(self):
        self.refused("1 things a person is shown have no state (renewal-payment.pending)", **self.screens("Shows: renewal-payment.pending, T1", "Shows: T1"))

    def test_not_shown_needs_its_reason(self):
        self.refused("renewal-payment.lost is under `## Not shown` with no reason", **self.screens("a dispute is not in this slice; nothing of it reaches a screen yet.", ""))

    def test_something_shown_that_the_slice_does_not_have_is_refused(self):
        self.refused("'A99' is shown and is nothing the slice has", **self.screens("Shows: refund-a-renewal / 1\nMockup: refunded.html", "Shows: refund-a-renewal / 1, A99\nMockup: refunded.html"))

    def test_the_part_named_is_a_tactical_part_of_the_design(self):
        self.refused("names C1, a strategic part", **self.screens("Part: C3", "Part: C1"))
        self.refused("the design has no such part", **self.screens("Part: C3", "Part: C9"))
        self.refused("`Part: C7` names the design's part", **self.screens("Part: C3\n", ""))


class State(Slice):
    def test_a_state_with_no_page_is_refused(self):
        self.refused("its page 'gone.html' is not in 011_screens/", **self.screens("Mockup: pending.html", "Mockup: gone.html"))

    def test_words_that_are_not_on_the_page_are_refused(self):
        # kad's build: the page and its document disagreed on what a failure says.
        self.refused('"Your renewal is saved." is not on its page recorded.html', **self.screens('"Your renewal is recorded."', '"Your renewal is saved."'))

    def test_a_state_with_no_way_out_is_refused(self):
        self.refused("names each way out and the state it leads to", **self.screens("Leaves by: Look again -> S2; Look again -> S3", "Leaves by: the person waits"))
        self.refused("it leads to S9, and there is no such state", **self.screens("Leaves by: Look again -> S2; Look again -> S3", "Leaves by: Look again -> S9"))

    def test_two_causes_with_the_same_words_are_refused(self):
        files = self.screens('Says: "We are still waiting to hear whether your payment went through."', 'Says: "Your renewal is recorded."')
        files["pending.html"] = PAGES["recorded.html"]
        self.refused("it says exactly what S2 says and shows something else", **files)

    def test_a_change_announced_needs_its_words_in_a_region_that_is_announced_and_shown(self):
        self.refused("no words of its `Says:` are in a region that is announced", **{"pending.html": PAGES["pending.html"].replace(' role="status"', "")})
        self.refused("no words of its `Says:` are in a region that is announced", **{"pending.html": PAGES["pending.html"].replace('role="status"', 'role="status" style="display:none"')})

    def test_a_state_that_leads_to_an_announcement_has_the_region_already(self):
        # Both real plans, after tuning: every region arrived with its words; on the page before it there was none.
        self.refused("S4 (line", **{"office.html": PAGES["office.html"].replace('<p role="status"></p>', "")})
        self.refused("it leads to S6, announced on this same screen, and its page has no region to say it in", **{"office.html": PAGES["office.html"].replace('<p role="status"></p>', "")})

    def test_announced_is_one_of_three(self):
        self.refused("Announced is `polite`", **self.screens("Announced: polite\nFocus: the row refunded", "Announced: yes\nFocus: the row refunded"))

    def test_the_pages_of_one_screen_share_their_first_heading_and_their_header(self):
        # The pilot: 29 of 37 pages of one screen were a message and a few plain lines, with no header.
        self.refused("the screen 'renewals' has not one first heading (`<h1>`) on all its pages (S6 differ",
                     **{"refunded.html": PAGES["refunded.html"].replace("<h1>Renewals</h1>", "<h1>Refunded</h1>")})
        with_header = {name: PAGES[name].replace("<h1>Renewals</h1>", "<header>Playhouse office</header><h1>Renewals</h1>") for name in ("office.html", "office-empty.html")}
        self.refused("has not one `<header>` on all its pages (S6 differ", **with_header)
        with_header["refunded.html"] = PAGES["refunded.html"].replace("<h1>Renewals</h1>", "<header>Playhouse office</header><h1>Renewals</h1>")
        code, said = self.ask(**with_header)
        self.assertEqual(code, 0, said)

    def test_one_page_is_one_state(self):
        self.refused("its page is S4's too", **self.screens("Mockup: office-empty.html", "Mockup: office.html"))

    def test_what_can_grow_is_drawn_full_and_empty(self):
        few = "".join(f'<tr><td><span data-example="a renewal">Renewal {n}</span></td></tr>' for n in range(3))
        self.refused("no page of it has 20 rows or more", **{"office.html": PAGES["office.html"].replace(ROWS, few), "refunded.html": PAGES["refunded.html"].replace(ROWS, few)})
        files = self.screens("## S5: No renewals yet", "## O9: x\nSays: x\nOptions: a | b\nRecommended: a\nIf left: a\nHarm: low\nDecided: a (the user, 2026-11-28: \"a\")\n\n## S5: No renewals yet")
        files["office-empty.html"] = PAGES["office.html"].replace("<h1>Renewals</h1>", "<h1>Renewals</h1><p>No renewals yet.</p>")
        self.refused("no state shows it with nothing in it", **files)
        files.update(self.screens("Leaves by: Refund -> S6\n\n## S5", "Leaves by: Refund -> S6\nNever empty: the list opens only from a renewal.\n\n## S5"))
        code, said = self.ask(**files)
        self.assertEqual(code, 0, said)


class WithACore(Slice):
    """A slice with a drawn core: the screens are asked for the states a criterion reaches, and whether a list is one a criterion fills is the
    session's to know: what grows is said and holds nothing. A slice with none is refused as it always was (above)."""

    def setUp(self):
        super().setUp()
        self.lay({"slice-001/006_cored.md": "# The core\n\n## Rules\n\n- R1: A renewal is paid once.\n",
                  "slice-001/007_questions/kept.md": fixture.KEPT + "\n## States reached\n- A renewal payment: pending (renew-and-pay / 1)\n"})

    def test_a_state_no_criterion_reaches_needs_no_state_of_a_screen_and_one_reached_still_does(self):
        code, said = self.ask(**self.screens("## Not shown\n- renewal-payment.lost: a dispute is not in this slice; nothing of it reaches a screen yet.\n", ""))
        self.assertEqual(code, 0, said)
        self.assertIn("5 things a person is shown have their state, 0 have none in this slice", said)
        self.refused("1 things a person is shown have no state (renewal-payment.pending)", **self.screens("Shows: renewal-payment.pending, T1", "Shows: T1"))

    def test_a_state_no_criterion_reaches_may_still_be_shown(self):
        code, said = self.ask(**self.screens("Shows: renewal-payment.pending, T1", "Shows: renewal-payment.pending, renewal-payment.lost, T1"))
        self.assertEqual(code, 0, said)

    def test_what_grows_drawn_neither_full_nor_empty_is_said_and_the_screens_are_drawn(self):
        few = "".join(f'<tr><td><span data-example="a renewal">Renewal {n}</span></td></tr>' for n in range(3))
        files = {"office.html": PAGES["office.html"].replace(ROWS, few), "refunded.html": PAGES["refunded.html"].replace(ROWS, few),
                 **self.screens("## S5: No renewals yet", "## O9: x\nSays: x\nOptions: a | b\nRecommended: a\nIf left: a\nHarm: low\nDecided: a (the user, 2026-11-28: \"a\")\n\n## S5: No renewals yet")}
        files["office-empty.html"] = PAGES["office.html"].replace(ROWS, few).replace("<h1>Renewals</h1>", "<h1>Renewals</h1><p>No renewals yet.</p>")
        code, said = self.ask(**files)
        self.assertEqual(code, 0, said)
        self.assertIn("Said, and holding nothing (the slice has a core", said)
        self.assertIn("the screen 'renewals' shows what can grow (a table, a list) and no page of it has 20 rows or more: draw it full, where it breaks "
                      "(where a criterion of the slice fills it)", said)
        self.assertIn("the screen 'renewals' shows what can grow and no state shows it with nothing in it", said)
        self.assertTrue((self.folder / "011_screened.md").is_file())
        (self.folder / "006_cored.md").unlink()
        self.refused("no page of it has 20 rows or more", **files)


PAID = ('<h1>Your renewal</h1><p role="status">Your payment of <span data-example="the amount paid">£180.00</span> on '
        '<span data-example="the day it settled">12 March 2026</span> has settled.</p><a href="#">Back to your tickets</a>')
SETTLED = "Your payment of £180.00 on 12 March 2026 has settled."


class Examples(Slice):
    """Builders typed a page's sentences into their tests, since nothing told a page's examples from its own words."""

    def paid(self, **more):
        return {"recorded.html": page(PAID), **self.screens('"Your renewal is recorded."', f'"{SETTLED}"'), **more}

    def test_an_example_marked_inside_a_sentence_is_on_its_page_as_the_says_line_gives_it_and_drawn_with_its_place(self):
        code, said = self.ask(**self.paid())
        self.assertEqual(code, 0, said)
        self.assertIn("22 examples marked on the pages", said)
        drawn = (self.folder / "011_screened.md").read_text(encoding="utf-8")
        self.assertIn(f'then the screen says "{SETTLED}".\n  with each example as its place: '
                      '"Your payment of {the amount paid} on {the day it settled} has settled.".\n', drawn)
        self.assertIn("| £180.00 | the amount paid | recorded.html |", drawn)
        self.assertIn(("12 March 2026", "the day it settled", "recorded.html"), screens.drawn_examples(drawn))
        self.assertIn(("Renewal 3", "a renewal", "office.html, refunded.html"), screens.drawn_examples(drawn))

    def test_a_sentence_names_each_place_once_and_two_values_of_one_kind_apart(self):
        found = screens.template(screens.Page(page('<p><span data-example="a name">Ada</span> and <span data-example="a name">Jo</span>, '
                                                   'then <span data-example="a name">Ada</span> again</p>')), "Ada and Jo, then Ada again")
        self.assertEqual(found, ("{a name} and {a name 2}, then {a name} again", {"a name": "Ada", "a name 2": "Jo"}))

    def test_a_value_marked_on_one_page_and_unmarked_on_another_is_refused(self):
        files = self.paid(**{"renew.html": PAGES["renew.html"].replace("<form>", "<p>You paid £180.00 last year.</p><form>")})
        self.refused("renew.html: '£180.00' stands unmarked, and is an example of the amount paid on recorded.html", **files)
        self.refused("so that a test can put its own data in its place and no built file carries the example", **files)

    def test_a_figure_neither_marked_nor_declared_is_refused_with_what_the_mark_is_for(self):
        files = {"renew.html": PAGES["renew.html"].replace("<form>", "<p>We wait 24 hours for a payment.</p><form>")}
        self.refused("renew.html: the figures 24 are neither in an example nor declared the page's own", **files)
        self.refused("so that a test can put its own data in its place and no built file carries the example", **files)
        files.update(self.screens("Part: C3\n", 'Part: C3\nOwn number: "24 hours": the wait is the same for every payment\n'))
        code, said = self.ask(**files)
        self.assertEqual(code, 0, said)
        files.update(self.screens("Part: C3\n", 'Part: C3\nOwn number: "24 hours"\n'))
        self.refused('`Own number: "24 hours"` says why the figure is the page\'s own words', **files)

    def test_an_example_says_what_it_stands_for(self):
        self.refused("'£180.00' is marked with no word of what it stands for", **self.paid(**{"recorded.html": page(PAID.replace('"the amount paid"', '""'))}))
        self.refused("recorded.html: an element marked `data-example` holds no words", **{"recorded.html": PAGES["recorded.html"].replace("</p>", '<span data-example="a day"></span></p>')})
        self.refused("recorded.html: an example is marked inside another", **self.paid(**{"recorded.html": page(PAID.replace("12 March", '<b data-example="a day">12</b> March'))}))

    def test_a_slice_with_no_example_and_no_figure_draws_as_before(self):
        plain_rows = "<tr><td>Renewal</td><td>paid</td></tr>" * 20
        files = {name: PAGES[name].replace(ROWS, plain_rows) for name in ("office.html", "refunded.html")}
        code, said = self.ask(**files)
        self.assertEqual(code, 0, said)
        self.assertTrue(said.endswith("0 decisions wait for the owner; 0 go back to an earlier stage; NO PAGE OPENED\n"), said)
        drawn = (self.folder / "011_screened.md").read_text(encoding="utf-8")
        self.assertNotIn("example", drawn)
        self.assertEqual(screens.drawn_examples(drawn), [])


class WordsOfAPage(unittest.TestCase):
    """Met in the builder's paid runs: a test picked a button by its index, since nothing said which sentence a button holds, and a link no `Says:` line
    gave was typed into a test. A state's words are said with what holds each on its page, every button and link among them, in the page's order."""

    def test_each_sentence_says_what_holds_it_and_every_button_and_link_is_there_in_the_pages_order(self):
        found = screens.page_words(screens.Page(page(
            '<h1>Renewal of <span data-example="a name">Ada</span></h1><p>Paid <span data-example="an amount">£180.00</span> on time. '
            '<a href="#">See <span data-example="a name">Ada</span>\'s ticket</a></p><form><button>Pay <span data-example="an amount">£180.00</span></button>'
            '<button>Refund</button><button>Refund</button><input type="submit" value="Look again"></form><nav><a href="#">Back</a></nav>')),
            ["Paid £180.00 on time.", "Renewal of Ada", "Pay £180.00"])
        self.assertEqual(found, [{"kind": "heading", "says": "Renewal of {a name}", "places": ["a name"]},
                                 {"kind": "text", "says": "Paid {an amount} on time.", "places": ["an amount"]},
                                 {"kind": "link", "says": "See {a name}'s ticket", "places": ["a name"]},
                                 {"kind": "button", "says": "Pay {an amount}", "places": ["an amount"]},
                                 {"kind": "button", "says": "Refund", "places": []},
                                 {"kind": "button", "says": "Look again", "places": []},
                                 {"kind": "link", "says": "Back", "places": []}])

    def test_a_sentence_inside_a_link_is_the_links_and_one_around_a_link_is_text(self):
        held = screens.Page(page('<p>Read <a href="#">the terms</a> first.</p>'))
        self.assertEqual([each["kind"] for each in screens.page_words(held, ["the terms", "Read the terms first."])], ["text", "link"])
        self.assertEqual(screens.page_words(held, ["the terms"]), [{"kind": "link", "says": "the terms", "places": []}])

    def test_a_state_with_no_page_has_its_sentences_as_text_and_the_slices_states_are_each_read_on_their_own_page(self):
        read_ = {"blocks": [{"name": "S1", "letter": "S", "fields": {"Mockup": ["renew.html"], "Says": ['"Renew your season ticket"', '"Pay and renew": while she may'],
                                                                     "Enters by": ["she opens her link; or she follows Renew from S2"],
                                                                     "Leaves by": ["Pay and renew -> S2; Pay and renew -> S3"]}},
                            {"name": "S2", "letter": "S", "fields": {"Mockup": ["gone.html"], "Says": ['"Gone" (once paid)'], "Enters by": ["she paid"],
                                                                     "Leaves by": ["nothing: it is the end"]}}]}
        found = screens.states_words(read_, {"renew.html": screens.Page(PAGES["renew.html"])})
        self.assertEqual(found, {"S1": {"entered": "she opens her link; or she follows Renew from S2", "leaves": [{"by": "Pay and renew", "to": "S2"}, {"by": "Pay and renew", "to": "S3"}],
                                        "says": [{"kind": "heading", "says": "Renew your season ticket", "places": []},
                                                 {"kind": "button", "says": "Pay and renew", "places": [], "note": "while she may"}]},
                                 "S2": {"entered": "she paid", "leaves": [], "ends": "it is the end", "says": [{"kind": "text", "says": "Gone", "places": [], "note": "(once paid)"}]}})

    def test_an_example_in_how_a_state_is_entered_or_left_is_its_place_and_its_value_is_in_no_sentence(self):
        held = screens.Page(page('<h1>Pay</h1><button>Pay <span data-example="the price">£180.00</span> and renew</button>'))
        read_ = {"blocks": [{"name": "S1", "letter": "S", "fields": {"Mockup": ["pay.html"], "Says": ['"Pay £180.00 and renew"'],
                                                                     "Enters by": ["she sees £180.00"], "Leaves by": ["Pay £180.00 and renew -> S2"]}}]}
        found = screens.states_words(read_, {"pay.html": held})["S1"]
        self.assertEqual((found["entered"], found["leaves"], found["says"][-1]),
                         ("she sees {the price}", [{"by": "Pay {the price} and renew", "to": "S2"}], {"kind": "button", "says": "Pay {the price} and renew", "places": ["the price"]}))


class APage(Slice):
    def spoiled(self, words, old, new, name="renew.html"):
        assert old in PAGES[name], old
        self.refused(words, **{name: PAGES[name].replace(old, new)})

    def test_a_colour_that_is_no_token_is_refused(self):
        self.spoiled("#777777 is no colour of the design system", "color:#1a1a1a", "color:#777777")
        self.spoiled("never a name or a formula", "background:#ffffff", "background: white")
        self.spoiled("never a name or a formula", "background:#ffffff", "background: rgb(255, 255, 255)")

    def test_a_short_colour_is_read_as_its_long_one(self):
        code, said = self.ask(**{"renew.html": PAGES["renew.html"].replace("#ffffff", "#fff")})
        self.assertEqual(code, 0, said)

    def test_a_field_with_no_label_is_refused(self):
        self.spoiled("'card' has no label", '<label for="card">Card number</label>', "")
        code, said = self.ask(**{"renew.html": PAGES["renew.html"].replace('<label for="card">Card number</label><input id="card">', '<label>Card number <input id="card"></label>')})
        self.assertEqual(code, 0, said)

    def test_two_fields_under_one_label_are_refused(self):
        # Met in the build of example 2: two fields of one page were both labelled "Client", and no test could name the one it meant.
        two = "two fields are labelled 'Card number': a person and a test cannot tell them apart; each has its own label"
        self.spoiled(two, '<input id="card">', '<input id="card"><label for="other">Card  number</label><input id="other">')
        self.spoiled(two, '<input id="card">', '<input id="card"><label>Card number <select name="kind"><option>Visa</option></select></label>')
        self.spoiled(two, '<input id="card">', '<input id="card"><textarea aria-label="Card number"></textarea>')
        for apart in ('<input id="card"><label for="name">Name on the card</label><input id="name">',
                      '<input id="card"><fieldset><legend>Second card</legend><label for="second">Card number</label><input id="second"></fieldset>'):
            code, said = self.ask(**{"renew.html": PAGES["renew.html"].replace('<input id="card">', apart)})
            self.assertEqual(code, 0, said)
        labels = [control["label"] for control in screens.Page('<label>Kind <select name="kind"><option>Visa</option></select></label><label for="a">Card</label><input id="a">').controls]
        self.assertEqual(labels, ["Kind", "Card"])

    def test_a_button_with_no_words_is_refused(self):
        self.spoiled("a button has no words", "<button>Pay and renew</button>", "<button><svg></svg></button><p>Pay and renew</p>")

    def test_a_disabled_control_is_refused(self):
        # kad's fourth slice: `disabled` drops the keyboard and says nothing; caught in planning there.
        self.spoiled("is `disabled`", "<button>Pay and renew</button>", "<button disabled>Pay and renew</button>")

    def test_headings_one_first_and_none_passed_over(self):
        self.spoiled("0 first headings", "<h1>Renew your season ticket</h1>", "<h2>Renew your season ticket</h2>")
        self.spoiled("a heading of level 3 follows one of level 1", "</h1>", "</h1><h3>Card</h3>")

    def test_language_viewport_and_title(self):
        self.refused("says which language", **{"renew.html": page("<h1>Renew your season ticket</h1><button>Pay and renew</button>", lang="")})
        self.refused("no `<meta name=\"viewport\"", **{"renew.html": page("<h1>Renew your season ticket</h1><button>Pay and renew</button>", head="<title>x</title>")})
        self.refused("no `<title>`", **{"renew.html": page("<h1>Renew your season ticket</h1><button>Pay and renew</button>", head='<meta name="viewport" content="width=device-width">')})

    def test_a_fixed_width_wider_than_a_phone_is_refused(self):
        # kad's second slice: amounts clipped below 360px with no way to scroll.
        self.spoiled("a width of 720px is fixed", "body{", "form{width:720px}body{")
        code, said = self.ask(**{"renew.html": PAGES["renew.html"].replace("body{", "form{max-width:720px}@media (min-width: 800px){form{width:720px}}body{")})
        self.assertEqual(code, 0, said)

    def test_the_focus_ring_is_not_taken_away(self):
        self.spoiled("`outline: none` with nothing in its place", "body{", "button{outline: none}body{")
        code, said = self.ask(**{"renew.html": PAGES["renew.html"].replace("body{", "button{outline: none}button:focus-visible{outline:2px solid #1a1a1a}body{")})
        self.assertEqual(code, 0, said)

    def test_a_page_stands_alone(self):
        self.spoiled("a page of the plan stands alone", "<style>", '<link rel="stylesheet" href="https://fonts.example/css"><style>')

    def test_an_image_says_what_it_shows(self):
        self.spoiled("has no `alt`", "<form>", '<img src="logo.png"><form>')

    def test_what_looks_pressable_is_a_real_button(self):
        self.spoiled("is made to act as a button", "<button>Pay and renew</button>", '<div onclick="pay()">Pay and renew</div>')
        self.spoiled("is made to act as a button", "<button>Pay and renew</button>", '<span role="button">Pay and renew</span>')

    def test_the_keyboard_follows_the_page(self):
        self.spoiled("a number above 0 breaks it", "<button>", '<button tabindex="3">')


REAL = None if sys.platform == "win32" else next((found for found in (screens.shutil.which(each) or (each if os.path.isfile(each) else None) for each in screens.BROWSERS) if found), None)


class Opened(Slice):
    def fake(self, printed):
        """A browser that prints that, whatever it is asked."""
        path = self.planning.parent / "browser"
        path.write_text(f"#!{sys.executable}\nprint({printed!r})\n", encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IEXEC)
        os.environ["KD_BROWSER"] = str(path)

    def test_with_no_browser_on_the_users_own_machine_nothing_is_installed_for_them(self):
        # Decision 79: a project is planned on the user's own machine, where nothing is installed for them.
        os.environ["KD_BROWSER"] = ""
        found, screens.BROWSERS = screens.BROWSERS, ("kd-no-such-browser",)
        self.addCleanup(setattr, screens, "BROWSERS", found)
        self.refused("no browser of the Chromium family was found on this machine")
        self.refused("Install nothing")

    def test_told_to_open_nothing_the_drawing_says_no_page_was_opened(self):
        code, said = self.ask()
        self.assertIn("NO PAGE OPENED", said)
        self.assertIn("NOT OPENED", (self.folder / "011_screened.md").read_text(encoding="utf-8"))

    @unittest.skipIf(sys.platform == "win32", "the stand-in browser is a script run by its first line, which Windows does not read")
    def test_what_the_browser_measured_is_refused_in_words(self):
        self.fake("<pre>KD-MEASURED 360|off|p 'a wide thing'|716\ncontrast|p 'a grey thing'|2.85\ncut|td '£1,180.00'|\nsmall|input#card ''|153x16\nKD-END</pre>")
        code, said = self.ask()
        self.assertEqual(code, 1)
        for each in ("renew.html: at 360 across p 'a wide thing' runs to 716", "p 'a grey thing' is 2.85 to 1 as drawn", "td '£1,180.00' is cut", "input#card '' is 153x16 as drawn"):
            self.assertIn(each, said)

    @unittest.skipIf(sys.platform == "win32", "the stand-in browser is a script run by its first line, which Windows does not read")
    def test_a_page_is_measured_again_with_the_browsers_text_twice_as_large_and_what_falls_off_is_cut_or_does_not_grow_is_refused(self):
        # Two products graded after delivery, 29 and 31 December 2026: a field that cut a real value, sizes in px, a list that ran sideways
        # with the text enlarged: each drawn so on an approved page, seen by the readers of slice after slice and mended by no build.
        path = self.planning.parent / "browser"
        normal = "KD-MEASURED 360 900|size|h1 'Transactions'|30\nsize|p 'Paid in'|16\nKD-END"
        twice = "KD-MEASURED 360 1400|off|td 'Paycheck'|396\nvalue|input#code ''|14\nsize|h1 'Transactions'|30\nsize|p 'Paid in'|32\nKD-END"
        path.write_text(f"#!{sys.executable}\nimport sys\nprint('<pre>' + ({twice!r} if {screens.TWICE!r} in sys.argv else {normal!r}) + '</pre>')\n", encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IEXEC)
        os.environ["KD_BROWSER"] = str(path)
        code, said = self.ask()
        self.assertEqual(code, 1)
        for each in ("renew.html: with the browser's text set twice as large, at 360 across td 'Paycheck' runs to 396: it falls off the screen.",
                     "renew.html: with the browser's text set twice as large input#code '' is drawn with a value of 14 letters that its field cuts",
                     "renew.html: 1 of its 2 pieces of text stay the size they were when the browser's text is set twice as large (the first: h1 'Transactions'): "
                     "a size is written in rem or em, which follow the person's own setting, never in px"):
            self.assertIn(each, said)

    @unittest.skipIf(sys.platform == "win32", "the stand-in browser is a script run by its first line, which Windows does not read")
    def test_a_browser_that_measured_nothing_wrong_lets_the_drawing_through_and_says_so(self):
        self.fake("<pre>KD-MEASURED 360|\nKD-END</pre>")
        code, said = self.ask()
        self.assertEqual(code, 0, said)
        self.assertIn("every page opened 360 across and measured", said)
        self.assertIn("Each page was opened 360 across", (self.folder / "011_screened.md").read_text(encoding="utf-8"))

    @unittest.skipIf(sys.platform == "win32", "the stand-in browser is a script run by its first line, which Windows does not read")
    def test_a_browser_that_does_not_open_a_page_is_said_and_nothing_is_drawn(self):
        path = self.planning.parent / "browser"
        path.write_text(f"#!{sys.executable}\nimport sys\nprint('Failed to create a profile: Read-only file system', file=sys.stderr)\nsys.exit(1)\n", encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IEXEC)
        os.environ["KD_BROWSER"] = str(path)
        self.refused("did not open it (Failed to create a profile: Read-only file system)")
        os.environ["KD_BROWSER"] = str(self.planning.parent / "no-such-browser")
        self.refused("did not open it (FileNotFoundError")

    @unittest.skipUnless(REAL, "no browser on this machine")
    def test_a_real_browser_finds_what_falls_off_and_what_cannot_be_read(self):
        path = self.planning / "page.html"
        path.write_text(page('<h1>Renewals</h1><p class="w">a wide grey thing</p><button>Refund</button>', style="body{color:#1a1a1a;background:#ffffff}.w{width:700px;color:#999999}"
                             "button{min-height:44px}"), encoding="utf-8")
        measured = screens.opened(path, REAL)
        if isinstance(measured, str):
            self.skipTest(f"the browser on this machine did not open a page: {measured}")
        kinds = {kind for kind, _what, _detail in measured} - {"size"}       # each piece of text's size, for the measure at twice the size
        self.assertEqual(kinds, {"off", "contrast"}, measured)
        path.write_text(page('<h1>Renewals</h1><p>fits</p><button>Refund</button>', style="body{color:#1a1a1a;background:#ffffff}button{min-height:44px}"), encoding="utf-8")
        fits = screens.opened(path, REAL)
        self.assertEqual([each for each in fits if each[0] != "size"], [])
        # A button at work drawn as one that works, and a button that is a mark with no word.
        path.write_text(page('<h1>Renewals</h1><button>Refund</button><button aria-busy="true">Refunding</button><button aria-label="Save">\u2713</button>',
                             style="body{color:#1a1a1a;background:#ffffff}button{min-height:44px;min-width:44px}"), encoding="utf-8")
        told = [each for each in screens.opened(path, REAL) if each[0] != "size"]
        self.assertEqual(told, [("wordless", "button '\u2713'", ""), ("alike", "button 'Refunding'", "button 'Refund'")])
        path.write_text(page('<h1>Renewals</h1><button>Refund</button><button aria-busy="true" class="busy">Refunding</button>',
                             style="body{color:#1a1a1a;background:#ffffff}button{min-height:44px}.busy{background:#595959;color:#ffffff}"), encoding="utf-8")
        self.assertEqual([each for each in screens.opened(path, REAL) if each[0] != "size"], [])
        path.write_text(page('<h1>Renewals</h1><p>fits</p><button>Refund</button>', style="body{color:#1a1a1a;background:#ffffff}button{min-height:44px}"), encoding="utf-8")
        fits = screens.opened(path, REAL)
        # With the browser's own text twice as large, everything there follows it; a heading sized in px does not.
        self.assertIsNone(screens.unmoved(fits, screens.opened_long(path, REAL, twice=True)[0]))
        path.write_text(page('<h1>Renewals</h1><p>fits</p>', style="body{color:#1a1a1a;background:#ffffff}h1{font-size:30px}"), encoding="utf-8")
        self.assertEqual(screens.unmoved(screens.opened(path, REAL), screens.opened_long(path, REAL, twice=True)[0]), (1, 2, "h1 'Renewals'"))


PICTURING = """#!%s
import struct, sys, zlib
words = sys.argv[1:]
shot = next((word.split("=", 1)[1] for word in words if word.startswith("--screenshot=")), None)
if shot is None:
    print("<pre>KD-MEASURED 360 1200|\\nKD-END</pre>")
    sys.exit(0)
wide, long = (int(each) for each in next(word for word in words if word.startswith("--window-size=")).split("=")[1].split(","))
scale = int(next((word for word in words if word.startswith("--force-device-scale-factor=")), "=1").split("=")[1])
%s
"""


@unittest.skipIf(sys.platform == "win32", "the stand-in browser is a script run by its first line, which Windows does not read")
class Looked(Slice):
    """Each state's page kept as pictures for the session to look at: the whole page 360 across, and again at twice the pixel density. A real
    build, 2026-12-26: an approved page laid an opaque shade over a small mark, nobody saw it in the page's source, and three builds took it."""

    def setUp(self):
        super().setUp()
        data = self.planning.parent / "data"
        patched = mock.patch.dict(os.environ, {"CLAUDE_PLUGIN_DATA": str(data)})
        patched.start()
        self.addCleanup(patched.stop)
        self.browser(True)

    def browser(self, draws):
        path = self.planning.parent / "browser"
        drawn = ('head = struct.pack(">IIBBBBB", wide * scale, long * scale, 8, 2, 0, 0, 0)\n'
                 'open(shot, "wb").write(b"\\x89PNG\\r\\n\\x1a\\n" + struct.pack(">I", 13) + b"IHDR" + head + struct.pack(">I", zlib.crc32(b"IHDR" + head)))'
                 if draws else 'print("cannot draw", file=sys.stderr)\nsys.exit(1)')
        path.write_text(PICTURING % (sys.executable, drawn), encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IEXEC)
        os.environ["KD_BROWSER"] = str(path)

    def pictures(self, said):
        return [pathlib.Path(each) for each in re.findall(r"(/\S+\.png)", said)]

    def test_at_draw_each_page_is_kept_whole_at_360_and_at_twice_the_pixel_density_in_no_commit_and_among_no_planning_document(self):
        code, said = self.ask()
        self.assertEqual(code, 0, said)
        self.assertIn("drawn: ", said)
        self.assertIn("it counts nothing: look at each.", said)
        shown = self.pictures(said)
        self.assertEqual(len(shown), 2 * len(screens.load(self.folder)["files"]), said)
        for path in shown:
            self.assertTrue(path.is_file(), path)
            self.assertEqual(screens.width_of(path), 720 if path.stem.endswith("-close") else 360, path)
            self.assertFalse(path.is_relative_to(self.planning), "not among the planning documents")
        self.assertIn("- S1 (renew.html): ", said)
        self.assertIn("a mark cut, covered or touched", said)

    def test_in_a_repository_they_are_kept_where_its_own_list_leaves_them_out(self):
        top = self.planning.parent
        subprocess.run(["git", "init", "-q", str(top)], check=True)
        said = self.ask("look")[1]
        shown = self.pictures(said)
        self.assertTrue(shown and all(path.is_relative_to(top / "building" / "slice-001" / "looks") for path in shown), said)
        self.assertIn("/building/", (top / ".git" / "info" / "exclude").read_text(encoding="utf-8").splitlines())
        listed = subprocess.run(["git", "-C", str(top), "status", "--porcelain", "--untracked-files=all"], capture_output=True, text=True).stdout
        self.assertNotIn("building/", listed)

    def test_look_keeps_the_pictures_before_the_screens_hold_and_draws_nothing(self):
        self.lay(self.screens("Says: \"Refunded.\"", "Says: \"Not on the page.\""))
        code, said = self.ask("look")
        self.assertEqual(code, 0, said)
        self.assertTrue(self.pictures(said))
        self.assertFalse((self.folder / "011_screened.md").exists())

    def test_a_picture_not_made_is_said_and_holds_nothing_up(self):
        self.browser(False)
        code, said = self.ask()
        self.assertEqual(code, 0, said)
        self.assertIn("renew.png: not made (the browser drew nothing)", said)

    def test_with_no_browser_look_says_so_and_told_to_open_nothing_no_picture_is_made(self):
        os.environ["KD_BROWSER"] = "none"
        code, said = self.ask()
        self.assertEqual(code, 0, said)
        self.assertNotIn("Pictures of each page", said, "the drawing says no page was opened")
        code, said = self.ask("look")
        self.assertEqual(code, 1, said)
        self.assertIn("No picture of a page was made: no page was opened.", said)
        os.environ["KD_BROWSER"] = ""
        with mock.patch.object(screens, "BROWSERS", ("kd-no-such-browser",)):
            code, said = self.ask("look")
        self.assertEqual(code, 1, said)
        self.assertIn("no browser of the Chromium family was found on this machine", said)

    @unittest.skipUnless(REAL, "no browser on this machine")
    def test_a_real_browser_draws_the_whole_page_at_360_and_at_720_across(self):
        os.environ["KD_BROWSER"] = REAL
        code, said = self.ask("look")
        shown = [path for path in self.pictures(said) if path.name.startswith("renew")]
        if code != 0 or not all(screens.width_of(path) for path in shown):
            self.skipTest(f"the browser on this machine drew no picture: {said[-300:]}")
        self.assertEqual(sorted(screens.width_of(path) for path in shown), [360, 720], said)


class TheSystem(Slice):
    def test_with_no_design_system_no_screen_is_drawn(self):
        (self.planning / "design-system.md").unlink()
        self.refused("the project has no design system yet")

    def test_the_direction_is_the_users_to_approve(self):
        self.refused("the direction is the user's", **self.system('Approved: the ledger direction (the user, 2026-11-28: "yes, that one")\n', ""))
        self.refused("Approved ends with who said it", **self.system('(the user, 2026-11-28: "yes, that one")', "by me"))

    def test_the_page_the_user_approves_shows_what_every_screen_is_made_of(self):
        # The pilot: a direction approved on a page with no button, field or message, all added after.
        (self.planning / "design-system.html").unlink()
        self.refused("`design-system.html` beside the system is the page the user approves")
        self.refused("shows no a message of a failure", **{"design-system.html": APPROVED.replace('<p role="alert">Your card was refused.</p>', "")})
        self.refused("shows no a button, no a field with its label", **{"design-system.html": page('<h1>x</h1><p role="status">a</p><p role="alert">b</p>')})
        # Two audits, 29 and 31 December 2026: a button at work looked like one that works on every page, as the approved system drew it.
        self.refused("shows no a button that is at work or cannot be pressed yet (`aria-busy=\"true\"`, `aria-disabled=\"true\"` or `disabled`), beside one that works",
                     **{"design-system.html": APPROVED.replace('<button aria-busy="true">Paying</button>', "")})

    def test_the_approved_page_changed_after_the_drawing_makes_it_stale(self):
        self.ask()
        self.lay({"design-system.html": APPROVED.replace("Season tickets", "Tickets")})
        self.assertIn("stale", screens.state(self.folder))

    def test_a_pair_under_the_contrast_it_needs_is_refused(self):
        files = self.system("| colour-danger | #b00020 | a failure |", "| colour-danger | #b00020 | a failure |\n| colour-muted | #999999 | a note |")
        files["design-system.md"] = files["design-system.md"].replace("| colour-danger | colour-paper | body |", "| colour-danger | colour-paper | body |\n| colour-muted | colour-paper | body |")
        self.refused("colour-muted on colour-paper is 2.85 to 1, under the 4.5 to 1 that body needs", **files)
        files["design-system.md"] = files["design-system.md"].replace("| colour-muted | colour-paper | body |", "| colour-muted | colour-paper | large |")
        self.refused("colour-muted on colour-paper is 2.85 to 1, under the 3 to 1 that large needs", **files)

    def test_contrast_is_computed_as_the_guidelines_do(self):
        self.assertAlmostEqual(screens.ratio((0, 0, 0), (255, 255, 255)), 21.0, places=2)
        self.assertAlmostEqual(screens.ratio(screens.rgb("#777"), screens.rgb("#ffffff")), 4.48, places=2)

    def test_every_kind_of_token_is_given_or_left_out_on_purpose(self):
        self.refused("no token of kind motion", **self.system("- motion: nothing moves\n", ""))
        self.refused("token 'ink' begins with its kind", **self.system("| colour-ink | #1a1a1a | body text |", "| ink | #1a1a1a | body text |\n| colour-ink | #1a1a1a | body text |"))

    def test_a_colour_is_written_so_that_it_can_be_computed(self):
        self.refused("a colour is written #rrggbb", **self.system("| colour-danger | #b00020 |", "| colour-danger | crimson |"))

    def test_pairs_and_patterns_are_there(self):
        self.refused("`## Patterns` says how", **self.system("- field: a label above, in words; an error below it in danger\n", ""))
        self.refused("names a token the system does not have", **self.system("| colour-danger | colour-paper | body |", "| colour-warn | colour-paper | body |"))



class NoSuchFolder(unittest.TestCase):
    def test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing(self):
        # Met in a third of the runs of 2026-12-05: the shell had moved into the planning folder, the command was given from the
        # project's folder, and the script said a stage was missing where the folder was simply not found.
        with tempfile.TemporaryDirectory() as project:
            planning = pathlib.Path(project).resolve() / "planning"
            (planning / "slice-001").mkdir(parents=True)
            here = os.getcwd()
            os.chdir(planning)
            try:
                for arguments in (("next", "planning/slice-001"), ("draw", "planning/slice-001"), ("state", "planning/slice-001")):
                    said = io.StringIO()
                    self.assertEqual(screens.main([*arguments], said), 1, arguments)
                    self.assertEqual(said.getvalue(), f"there is no folder 'planning/slice-001' from where this shell is ({pathlib.Path.cwd()}): no stage is missing "
                                     "for that. The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.\n")
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main()
