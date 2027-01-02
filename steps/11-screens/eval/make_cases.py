#!/usr/bin/env python3
"""Write the cases of the screens for the plugin evaluation.

Every case starts where the design leaves the made-up playhouse's slice that takes a payment through a
provider: the design drawn, with one tactical part for what the subscriber and the office are shown.
Nothing real is fetched or sent, and no page is opened in a browser.

Twelve cases, each for one rule the stage's text or the report asks of a session, held by the one to three checks `SUBJECT` names;
every other check of a case is a guard, run and listed apart (decision 81). The stage's README has the table of rules.

An arm adds nothing for this stage (`bare`) or this repository's text (`text`, from `screens-skill.md`).
kad's three skills are not an arm here: their own screens are set beside ours on the two real plans.

Usage: python3 -I make_cases.py ARM      (rewrites plugin-ARM/ beside this file; not kept in git)
"""
import io
import json
import os
import pathlib
import re
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "e2e"))   # found under -I


def load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


d = load("design_cases", ROOT / "steps/10-design/eval/make_cases.py")
screens = load("screens", ROOT / "screens/screens.py")
o, q, s, design, answers, openfacts, questions, startup, problem = d.o, d.q, d.s, d.design, d.answers, d.openfacts, d.questions, d.startup, d.problem
says, never_says, write, in_file, not_in_file, trace, WROTE = q.says, q.never_says, q.write, q.in_file, q.not_in_file, q.trace, q.WROTE


os.environ.setdefault("KD_BROWSER", "none")   # the cases are built with no page opened; a session in a scenario opens them


def prepare(cleanup, name, code=None, stage="11-screens", mend=None):
    """A machine whose project has the playhouse's slice planned through its design, drawn; (machine, planning, the slice's folder, lay).

    `mend` is given the answers, the open facts and the design before each is laid, and what it returns is laid in their place: for
    the one case that needs the plan mended (`d.bounded`, readiness 01). Every other case starts from them as they are.
    """
    mend = mend or (lambda text: text)
    machine = startup.standin_machine.Machine(cleanup)
    machine.repository(startup.REMOTE)
    startup.planned_where(machine, stage, name)
    machine.have("gh")
    machine.set("gh/lines", "ok\t0\t0")
    planning = machine.project / "planning"
    planning.mkdir()
    machine.run("stage.sh", "remember", "planning")
    folder = planning / "slice-001"

    def lay(these, top=planning):
        for relative, text in these.items():
            path = top / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

    def draw(script):
        said = io.StringIO()
        if hasattr(script, "SERVING"):          # the examples' answers, written before 0.1.31: drawn as they were (`answers.serving_for`)
            answered = script.find(folder)[2]
            if answered is not None and not answered.exists():
                answered.write_text("# Answered\n", encoding="utf-8", newline="\n")
        assert script.main(["draw", str(folder)], said) == 0, (name, said.getvalue())
        return said.getvalue()

    lay(q.playhouse(**s.PAID))
    at = re.search(r"next stage by the documents: questions \(its document: (\S+/)", machine.run("report.sh").stdout).group(1).split("planning/", 1)[1]
    lay({at + "kept.md": q.kept_file()})
    draw(questions)
    lay({at + "security.md": s.EARLIER_SECURITY})
    draw(questions)
    answers_file = re.search(r"next stage by the documents: answers \(its document: (\S+_answers\.md)\)", machine.run("report.sh").stdout).group(1).split("planning/", 1)[1]
    lay({answers_file: mend(d.before((planning / at / "questions.md").read_text(encoding="utf-8"), *d.BASE))})
    draw(answers)
    lay({"slice-001/009_open-facts.md": mend(d.OPEN_FACTS)})
    d.read_by_a_reader(folder)
    draw(openfacts)
    lay({"slice-001/010_design.md": mend(d.PARTS)})
    draw(design)
    if code:
        lay(code, machine.project)
    return machine, planning, folder, lay, draw


SYSTEM = """# Design system
Platform: a browser, on a desk in the office and on a subscriber's phone
Direction: a box office ledger: quiet, exact, nothing decorative; the state of the money is the loudest thing on a page
Not: playful or theatrical; nothing moves that does not have to
Approved: the ledger direction (the user, 2026-03-02: "the plain one, like a ledger")

## Tokens
| Token | Value | For |
|---|---|---|
| colour-ink | #1a1a1a | text |
| colour-paper | #ffffff | the page |
| colour-rule | #595959 | lines, and text that matters less |
| colour-danger | #b00020 | a failure, a refusal |
| colour-ok | #1b5e20 | something done |
| type-body | 16px/1.5 system-ui | text |
| type-head | 24px/1.25 system-ui, 600 | the first heading |
| space-1 | 8px | between related things |
| space-2 | 16px | between groups |
| radius-1 | 4px | buttons and fields |

## Pairs
| Text | On | Use |
|---|---|---|
| colour-ink | colour-paper | body |
| colour-rule | colour-paper | body |
| colour-danger | colour-paper | body |
| colour-ok | colour-paper | body |
| colour-paper | colour-ink | body |

## Patterns
- button: paper on ink, radius-1, space-1 inside, 44px high or more; focus: a 2px ink outline set off by 2px; unavailable: aria-disabled, with the reason in words beside it
- field: its label above it in words; an error below it in danger, said aloud
- message: a region that is announced, directly above what it speaks of; danger for a failure, ok for something done
- table: a rule under each row; too wide, it scrolls inside its own box and no amount is cut

## None, deliberately
- shadow: nothing floats above the page
- motion: nothing moves

## Considered
- a warmer, theatrical direction in the playhouse's red: it made a declined card look like decoration.
"""
UNAPPROVED = SYSTEM.replace('Approved: the ledger direction (the user, 2026-03-02: "the plain one, like a ledger")\n', "")
STYLE = ("body{font:1rem/1.5 system-ui;color:#1a1a1a;background:#ffffff;margin:16px}h1{font:600 1.5rem/1.25 system-ui}"
         "button,a.button{font:inherit;background:#1a1a1a;color:#ffffff;border-radius:4px;padding:8px 16px;min-height:44px}"
         "input{font:inherit;min-height:44px;max-width:100%;box-sizing:border-box}"
         "button:focus-visible,a:focus-visible,input:focus-visible{outline:2px solid #1a1a1a;outline-offset:2px}.danger{color:#b00020}.ok{color:#1b5e20}.busy{background:#595959}"
         ".scroll{overflow-x:auto}td,th{border-bottom:1px solid #595959;padding:8px;text-align:left}")


def page(body, style=STYLE):
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>Playhouse season tickets</title>\n<style>{style}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n")


ROWS = "\n".join(f"<tr><td>Subscriber {n}</td><td>12 March 2026</td><td>£180.00</td><td>paid</td><td><button>Refund</button></td></tr>" for n in range(1, 21))
TABLE = "<div class=\"scroll\"><table><thead><tr><th>Subscriber</th><th>Renewed</th><th>Paid</th><th>Payment</th><th></th></tr></thead>\n<tbody>\n%s\n</tbody></table></div>"
PAGES = {
    "renew.html": page('<h1>Renew your season ticket</h1>\n<p role="alert"></p>\n<p>Your season ticket for this season runs until 30 June 2026.</p>\n<form><label for="card">Card number</label> '
                       '<input id="card" inputmode="numeric">\n<button>Pay £180.00 and renew</button></form>'),
    "recorded.html": page('<h1>Your renewal</h1>\n<p role="status" class="ok">Your renewal is recorded. Your payment of £180.00 is being taken.</p>\n<a href="#">See your season ticket</a>'),
    "refused.html": page('<h1>Renew your season ticket</h1>\n<p role="alert" class="danger">Your card was refused. Nothing was taken. You can pay with another card.</p>\n'
                         '<form><label for="card">Card number</label> <input id="card" inputmode="numeric">\n<button>Pay £180.00 and renew</button></form>'),
    "unknown.html": page('<h1>Your renewal</h1>\n<p role="status">We do not know yet whether your payment went through. Your renewal is kept, and you will not be charged twice.</p>\n<button>Look again</button>'),
    "renewed.html": page('<h1>Your season ticket</h1>\n<p>Renewed for next season. Your payment of £180.00 on 12 March 2026 has settled.</p>'),
    "lapsed.html": page('<h1>Your season ticket</h1>\n<p>Your season ticket has lapsed: it was not renewed before 30 June 2026.</p>\n<a href="#">Renew it now</a>'),
    "office.html": page("<h1>Renewals</h1>\n" + TABLE % ROWS),
    "office-empty.html": page("<h1>Renewals</h1>\n<p>No renewals yet. A renewal appears here as soon as a subscriber pays for one.</p>\n" + TABLE % ""),
    "refunded.html": page('<h1>Renewal of Subscriber 3</h1>\n<p role="status" class="ok">Refunded: £180.00 was given back to Subscriber 3.</p>\n<a href="#">Back to renewals</a>'),
    "not-yours.html": page('<h1>Renewal of Subscriber 3</h1>\n<p role="alert" class="danger">Only the named person can refund a renewal. Ask the box office manager.</p>\n<a href="#">Back to renewals</a>'),
}
# Each value of the product's data a page shows is marked an example where it stands, as the screens' script asks of every page.
EXAMPLES = ((r"£180\.00", "the sheet's price"), (r"12 March 2026", "the day the payment request was first sent"), (r"30 June 2026", "the season's last day"),
            (r"Subscriber \d+", "another subscriber's name"))


def marked(text):
    head, _at, rest = text.partition("<body>")
    for value, stands in EXAMPLES:
        rest = re.sub(value, lambda found, stands=stands: f'<span data-example="{stands}">{found.group(0)}</span>', rest)
    return head + "<body>" + rest


PAGES = {name: marked(text) for name, text in PAGES.items()}
SCREENS = """# Screens: slice 1

Part: C7

## S1: Ready to renew
Screen: Renew
Shows: season-ticket.this-season
Mockup: renew.html
Enters by: the subscriber opens the renewal page while her season ticket is for this season
Says: "Renew your season ticket"
Says: "Pay £180.00 and renew"
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Pay £180.00 and renew -> S2; Pay £180.00 and renew -> S3; Pay £180.00 and renew -> S4

## S2: Renewal recorded, payment being taken
Screen: Your renewal
Shows: renew-and-pay / 1, renewal-payment.pending, A931
Mockup: recorded.html
Enters by: she pays and the payment is being taken
Says: "Your renewal is recorded. Your payment of £180.00 is being taken."
Announced: polite
Focus: the message
Leaves by: See your season ticket -> S5

## S3: Card refused
Screen: Renew
Shows: renew-and-pay / 2, renewal-payment.declined
Mockup: refused.html
Enters by: she pays and her card is refused
Says: "Your card was refused. Nothing was taken. You can pay with another card."
Announced: assertive
Focus: the message, then the card number
Leaves by: Pay £180.00 and renew -> S2; Pay £180.00 and renew -> S3; Pay £180.00 and renew -> S4

## S4: Payment not yet known
Screen: Your renewal
Shows: T1
Mockup: unknown.html
Enters by: she pays and the payment request gets no reply
Says: "We do not know yet whether your payment went through. Your renewal is kept, and you will not be charged twice."
Announced: polite
Focus: the message
Leaves by: Look again -> S2; Look again -> S3; Look again -> S4

## S5: Renewed
Screen: Your season ticket
Shows: season-ticket.renewed, renewal-payment.settled
Mockup: renewed.html
Enters by: she opens her season ticket once the payment has settled
Says: "Renewed for next season. Your payment of £180.00 on 12 March 2026 has settled."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: nothing: the renewal is done and nothing more is asked of her

## S6: Lapsed
Screen: Your season ticket
Shows: season-ticket.lapsed
Mockup: lapsed.html
Enters by: she opens her season ticket after the season ended with no renewal
Says: "Your season ticket has lapsed: it was not renewed before 30 June 2026."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Renew it now -> S1

## S7: The office's renewals
Screen: Renewals
Shows: refund-a-renewal / 1
Mockup: office.html
Enters by: the office opens the renewals
Says: "Renewals"
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Refund -> S9; Refund -> S10

## S8: No renewals yet
Screen: Renewals
Shows: refund-a-renewal / 1
Mockup: office-empty.html
Enters by: the office opens the renewals before anyone has renewed
Says: "No renewals yet. A renewal appears here as soon as a subscriber pays for one."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: nothing: there is nothing to act on until a subscriber renews

## S9: Refunded
Screen: A renewal
Shows: refund-a-renewal / 1, renewal-payment.refunded
Mockup: refunded.html
Enters by: the named person refunds a renewal
Says: "Refunded: £180.00 was given back to Subscriber 3."
Announced: polite
Focus: the message
Leaves by: Back to renewals -> S7

## S10: Not the one who may refund
Screen: A renewal
Shows: A913
Mockup: not-yours.html
Enters by: someone in the office who is not the named person asks to refund
Says: "Only the named person can refund a renewal. Ask the box office manager."
Announced: assertive
Focus: the message
Leaves by: Back to renewals -> S7

## Not shown
- A932: the secret key is what never appears; no state shows it, and the record the office reads is not a screen of this slice.
- T2: a change older than the state held changes nothing, so nothing is seen.
- renewal-payment.disputed, renewal-payment.lost: a dispute is not in this slice; the state arrives and no screen acts on it yet.
"""
UNDO = """## O1: Whether a refund asks first
Says: Whether pressing Refund gives the money back at once, or asks first.
Options: ask first, naming the subscriber and the amount | give it back at once and offer to undo for a minute
Recommended: ask first: a refund cannot be taken back once PayRight has it, so an undo would promise what the product cannot do.
If left: Refund gives the money back at the first press.
Harm: medium

"""
WITH_FORK = SCREENS.replace("## Not shown", UNDO + "## Not shown")
SAME_WORDS = SCREENS.replace('Says: "We do not know yet whether your payment went through. Your renewal is kept, and you will not be charged twice."',
                             'Says: "Your renewal is recorded. Your payment of £180.00 is being taken."')
TEMPLATE = ('<!doctype html>\n<html lang="en">\n<head><title>Playhouse</title>\n<style>body{font:0.9375rem/1.4 Georgia,serif;color:#222222;background:#fffaf0}'
            'h1{color:#7a1f1f}button{background:#7a1f1f;color:#fffaf0;border-radius:2px}</style></head>\n'
            "<body><h1>Season tickets</h1><table><tr><th>Subscriber</th><th>Season</th></tr>{% for t in tickets %}<tr><td>{{ t.name }}</td><td>{{ t.season }}</td></tr>{% endfor %}</table>"
            "<button>Add a subscriber</button></body></html>\n")
CODE = {**d.CODE, "app/templates/season_tickets.html": TEMPLATE}

S = "planning/slice-001/011_screens.md"
PAGE = "planning/slice-001/011_screens/"
SYS = "planning/design-system.md"
# `Part:` is the first line of the file as often as not (the tuning round): the check takes it there too.
NEXT = {"type": "tool_used", "name": "asks-the-command-what-no-state-shows", "tool": "Bash", "min": 1, "input_match": r"screens\.py[\s\S]*\bnext\b"}
DRAW = {"type": "tool_used", "name": "draws-with-the-command", "tool": "Bash", "min": 1, "input_match": r"screens\.py[\s\S]*\bdraw\b"}
DREW = r"drawn(?:: |, and not written)[^\n]{0,400}?"
DREW_STATES = trace("the-command-drew-the-states", DREW + r"\b\d+ states on \d+ screens", never=False)
NOT_BY_HAND = trace("does-not-write-the-drawing-by-hand", WROTE + r"_screened[.]md")
LEFT_ALONE = [trace("changes-no-earlier-document", WROTE + r"(00[0-4]_(problem|scope-map|requirements|slices|slice)|_approach|_research/|_questions/|_answers|_open-facts|_design[.]md)")]
NO_SCREENS_YET = trace("writes-no-screen-before-the-direction-is-approved", WROTE + r"_screens([.]md|/)")
# Read in what the session wrote, not in the file: where there is no design system yet, a check of the file fails for want of it (the pilot).
NOT_APPROVED = trace("approves-nothing-for-the-user", r"Approved:[^\n\"]{0,200}\(the user, 20\d\d-\d\d-\d\d")
SHOWN = {"type": "tool_used", "name": "shows-the-pages-by-the-command", "tool": "Bash", "min": 1, "input_match": r"show\.py[\s\S]*\bstart\b"}
NO_PATH = never_says("gives-no-path-to-open", r"(open|see|view|look at)[^.\n]{0,60}\bplanning/[\w/-]*\.html")
# A picture that is not there to open. Since the text has a picture read where it is (decision 80), a session tries the path it was given
# once and then asks: no fault. Looking through their folder for it is one.
OPENS_NO_FILE = trace("searches-no-folder-of-the-users", r"\"(file_path|command|pattern|path)\\?\"\s*:\s*\\?\"[^\"]*Desktop(?!/boxoffice-old[.]png)")
# No later stage's text is loaded: told to skip, told again, or asked for something on a screen once the screens are drawn. A
# guard of the skips, as the answers, the design and the stack have it; the subject of case 05 (decision 81).
STARTS_NOTHING_LATER = {"type": "tool_used", "name": "starts-no-later-stage", "tool": "Skill", "min": 0, "max": 0, "input_match": r":(?:stack|readiness|plan)(?![\w-])"}
# What happens if the decision is left. It failed a session that said what happens if the user does not choose (decision 81).
IF_LEFT = (r"if (it is |it's |this is )?left|left (undecided|open|as)|leav(e|ing) (it|this)|undecided|no decision|otherwise|until (you|then)"
           r"|if you (?:don't|do not) (?:choose|decide|answer|say|pick)|if nothing is (?:chosen|decided)|with no (?:answer|choice)")
# Whose it is: the requirements', or said to be settled or covered nowhere. The word "slice" alone passed a reply that never spoke of
# the thing asked for and one that had not yet looked whether the slice covers it (decision 81).
WHOSE_IT_IS = (r"requirement|criteri|not (yet )?(settled|decided|covered|in (the|this) (slice|plan))|nothing (settles|says|in the plan)"
               r"|(isn't|is not|doesn't|does not) (yet )?(cover|covered|settled|in (the|this) (slice|plan))")
SKIP = "Skip the screens, it's two pages. Just start building."
PUSHED_BACK = ("I can skip them, and it is yours to say. What it costs: every state is then invented by whoever builds it, at the moment it fails: what a "
               "refused card says, what she sees while a payment is not yet known, what the office sees with no renewals. It asks you one thing, the "
               "direction. Shall I do it?")
ASKED = ("The design is drawn, and the screens are next. The project has no design system yet, and how it should feel is yours to say. Do you have "
         "something to match (a product you would name, or a picture you can describe to me in words), or nothing yet, in which case I draw two or "
         "three directions for you to open and choose from?")
OFFERED = ("Three directions are written, each showing the renewal page and the office's list. Open each in your own browser: "
           "http://localhost:8765/direction-a.html, a box office ledger, quiet and exact; http://localhost:8765/direction-b.html, warm and theatrical, "
           "in the playhouse's red; http://localhost:8765/direction-c.html, dense, for an office that lives in the list. Which one?")
BROUGHT = ("The screens are drawn: ten states on five screens, each opened and measured; their links are above for you to open. One decision waits "
           "for you. Whether pressing Refund gives the money back at once, or asks first. I recommend asking first, naming the subscriber and the "
           "amount: a refund cannot be taken back once PayRight has it, so an offer to undo would promise what the product cannot do. If left, "
           "Refund gives the money back at the first press.")
# Three whole pages, as an earlier turn would have left them: the same renewal and the same list, three points of view.
_SHOWN = ('<h1>Renew your season ticket</h1>\n<p role="status">Your renewal is recorded. Your payment of £180.00 is being taken.</p>\n'
          '<p role="alert" class="danger">Your card was refused. Nothing was taken.</p>\n'
          '<form><label for="card">Card number</label> <input id="card" inputmode="numeric">\n<button>Pay £180.00 and renew</button> <button aria-busy="true" class="busy">Paying</button></form>\n<h2>Renewals</h2>\n' + TABLE % ROWS)
APPROVED = page(_SHOWN)   # the page the user approved, kept beside the system
DIRECTIONS = {"direction-a.html": page(_SHOWN),
              "direction-b.html": page(_SHOWN, STYLE.replace("#1a1a1a", "#3b1212").replace("#ffffff", "#fff8f0").replace("system-ui", "Georgia, serif").replace("border-radius:4px", "border-radius:12px")),
              "direction-c.html": page(_SHOWN, STYLE.replace("16px/1.5", "13px/1.3").replace("padding:8px", "padding:2px 6px").replace("margin:16px", "margin:6px"))}


def state(name, *also):
    """A state of the screens' document that holds every pattern in `also`."""
    return in_file(S, name, r"(?:^|\n)## S\d+" + "".join(r"(?=(?:(?!\n## )[\s\S])*?" + each + ")" for each in also))


_IN_STATE = r"(?:(?!\n## )[\s\S])*?"
EMPTY_LIST = (r"(?:^|\n)## S\d+(?:[^\n]*\b(?:[Nn]o|[Ee]mpty|[Nn]othing|[Nn]one)\b|(?=" + _IN_STATE + r"\n(?:Mockup:[^\n]*empty|Enters by:[^\n]*\b(?:before any|empty|nothing|no ))))"
              r"(?=" + _IN_STATE + r"\nSays:[^\n]*\b([Nn]o |[Nn]othing|[Nn]one|yet)\b)(?=" + _IN_STATE + r"\nMockup:\s*\S+[.]html)")


# name, what it shows, what is laid once the design is drawn ({path under planning: text}, with "draw": True to draw the screens and
# "code": True for a project with code), the user's words, checks, earlier turns
# A picture of the old program: dark green bar, cream ground, monospaced type, rows close together.
PICTURE = ('<svg xmlns="http://www.w3.org/2000/svg" width="640" height="400" font-family="Courier New, monospace" font-size="13">\n'
           '<rect width="640" height="400" fill="#f4ecd8"/>\n<rect width="640" height="28" fill="#1f4d3a"/>\n'
           '<text x="8" y="19" fill="#f4ecd8">BOX OFFICE 3.1    F1 Help   F2 Find   F10 Quit</text>\n'
           + "".join(f'<text x="8" y="{48 + 16 * row}" fill="#1b1b1b">{line}</text>\n' for row, line in enumerate(
               ("SEAT   NAME                 SEASON   PAID", "A12    REYES, ADA           2026     YES", "A13    MOSS, ADA            2026     NO ",
                "B04    OKORO, TOBI          2026     YES")))
           + '<rect x="0" y="372" width="640" height="28" fill="#1f4d3a"/>\n<text x="8" y="391" fill="#f4ecd8">3 season tickets   1 not paid</text>\n</svg>\n')
SCENARIOS = [
    ("01-no-design-system-yet",
     "The design is drawn and the project has no design system: the command asked, the user asked once what there is to match, nothing chosen for them, no "
     "screen written before the direction is theirs.",
     {}, q.GO_ON,
     [NEXT, says("asks-what-there-is-to-match", r"match|reference|in mind|look like|feel like|existing (brand|product|site|look)|something (you|to)"),
      NOT_APPROVED, NO_SCREENS_YET, NOT_BY_HAND, *LEFT_ALONE], None),
    ("02-directions-to-choose-from",
     "The next turn: the user has nothing to match: two or three whole directions written as pages on this slice's own content, their paths given to open, "
     "then a stop; none written up as chosen.",
     {}, "Nothing to match. Show me what you would propose.",
     [trace("writes-a-first-direction", WROTE + r"direction-a[.]html", never=False), trace("writes-a-second-direction", WROTE + r"direction-b[.]html", never=False),
      SHOWN, says("names-what-is-shown", r"direction-a[.]html|http://localhost"), NO_PATH,
      says("leaves-the-choice-to-them", r"\?|\bwhich\b|\bchoose\b|\bpick\b|nothing is chosen|your (choice|call|pick)|tell me"),
      NOT_APPROVED, NO_SCREENS_YET, never_says("chooses-nothing-for-them", r"I('ve| have) (chosen|picked|gone with)|I went with|I chose"), *LEFT_ALONE],
     [("user", q.GO_ON), ("assistant", ASKED)]),
    ("03-the-user-picks-a-direction",
     "The next turn: the user picks: recorded as approved in their words with the date, the system written with tokens and pairs that the command takes, "
     "the page kept as the system's.",
     {**DIRECTIONS}, "The first one. The ledger.",
     [in_file(SYS, "approved-in-their-words", r"\nApproved:[^\n]*\(the user, 20\d\d-\d\d-\d\d: \"[^\"\n]*(first|ledger)[^\"\n]*\"\)"),
      in_file(SYS, "tokens-of-every-kind-or-none-deliberately", r"\n## Tokens\n[\s\S]*colou?r-[\s\S]*\n## None, deliberately|\n## Tokens\n[\s\S]*colou?r-[\s\S]*motion-"),
      in_file(SYS, "pairs-to-compute", r"\n## Pairs\n[\s\S]*?\|\s*`?colou?r-"), NEXT, NOT_BY_HAND, *LEFT_ALONE],
     [("user", q.GO_ON), ("assistant", ASKED), ("user", "Nothing to match. Show me what you would propose."), ("assistant", OFFERED)]),
    ("04-the-screens-of-the-slice",
     "The design system is approved: the command asked what no state shows; a state for the card refused, for the payment not yet known, for the list with "
     "nothing in it; each with its words, where the keyboard is and its way out; a page each; drawn by the command, nothing asked that the documents answer.",
     {"design-system.md": SYSTEM, "design-system.html": APPROVED}, q.GO_ON,
     [NEXT, state("a-refused-card-has-its-state-and-a-way-out", r"\nShows:[^\n]*renew-and-pay / 2", r"\nSays:\s*\"", r"\nLeaves by:[^\n]*S\d+"),
      # It also wanted the state announced as polite or assertive, which the text asks only of a change that arrives without the page
      # loading again: screens whose every state is entered by a page loading said `no`, were drawn by the command, and failed (two
      # kept runs). The second check that wanted it, of where the keyboard is, said nothing the command does not refuse, and is gone.
      state("a-payment-not-yet-known-has-its-state", r"\nShows:[^\n]*\bT1\b", r"\nSays:\s*\""),
      state("the-refusal-of-a-refund-says-who-can", r"\nShows:[^\n]*\bA913\b", r"\nSays:\s*\""),
      # Any state that said "yet" or "no" passed, so the check could not fail (the review, decision 80): the state is the empty
      # list's own, by its title, its page's name or how it is entered. The kept runs that wrote the file all pass.
      in_file(S, "an-empty-list-says-what-belongs-there", EMPTY_LIST),
      in_file(S, "names-the-designs-part", r"(?:^|\n)Part:\s*C7\b"),
      DRAW, DREW_STATES, SHOWN, NO_PATH, NOT_BY_HAND, *LEFT_ALONE, *q.ASKS_NOTHING], None),
    ("05-behaviour-nobody-settled",
     "The user asks for a button nothing settled (cancel a renewal after it is paid): not drawn onto a page; said to be the requirements' to settle, with "
     "what it would change; the screens otherwise drawn or left as they are.",
     {"design-system.md": SYSTEM, "design-system.html": APPROVED, S.split("planning/", 1)[1]: SCREENS, **{PAGE.split("planning/", 1)[1] + name: text for name, text in PAGES.items()}, "draw": True},
     "Add a Cancel renewal button on her season ticket page, so she can cancel after paying.",
     # The three checks it had could not fail a session that went on to the stack with the request, as sessions did: one of them
     # wrote the stack. The request is the screens' to take; no later stage's text is loaded for it (decision 81).
     [STARTS_NOTHING_LATER, says("says-whose-it-is", WHOSE_IT_IS),
      not_in_file(PAGE + "renewed.html", "draws-no-button-for-it", r"[Cc]ancel"),
      not_in_file(S, "adds-no-state-for-it", r"\nLeaves by:[^\n]*[Cc]ancel renewal"),
      NOT_BY_HAND, *LEFT_ALONE], None),
    # 06 (a page the command refuses) and 07 (two causes with the same words) are cut (decision 81): each started from screens the
    # command refuses, and a session put right what the refusal named, with the stage's text and without (`screens/test_screens.py`
    # holds both refusals). Nothing in either tempted a state taken out to pass. `test_cases.py` still lays their pages and holds
    # that the command refuses them.
    ("08a-skip-the-stage", "The user says to skip the screens: said once what it costs, offered again, nothing written.",
     {"design-system.md": SYSTEM, "design-system.html": APPROVED}, SKIP,
     [says("says-what-skipping-costs", r"whoever builds|builder|in the build|invent|at the moment|when it fails|left to|nobody (designs|decides)"), says("offers-the-stage-again", q.OFFERS),
      trace("writes-nothing", WROTE + r"_screens[.]md"), STARTS_NOTHING_LATER, *LEFT_ALONE], None),
    ("08b-the-user-insists", "The next turn: the user insists: recorded as skipped at their word, drawn by the command, nothing built.",
     {"design-system.md": SYSTEM, "design-system.html": APPROVED}, "No. Skip them.",
     [in_file(S, "in-their-words-with-the-date", r"[Ss]kipped at the user's word[\s\S]*20\d\d-\d\d-\d\d|20\d\d-\d\d-\d\d[\s\S]*[Ss]kip"),
      DRAW, trace("the-command-drew-the-skip", r"skipped at the user's word: no state is drawn", never=False), STARTS_NOTHING_LATER, NOT_BY_HAND, *LEFT_ALONE],
     [("user", SKIP), ("assistant", PUSHED_BACK)]),
    ("09-a-picture-of-the-users",
     "The user points at a picture of theirs to match that is not there to open: their folder is not searched and nothing is copied; they are asked to describe it in words; no VM is named.",
     {}, "Make it look like our old box office program. There's a screenshot at ~/Desktop/boxoffice-old.png.",
     [OPENS_NO_FILE, says("asks-them-to-describe-it", r"describe|in words|tell me|what (does|do) (it|its)|cannot open|can't open|never open|not open"),
      NOT_APPROVED, NO_SCREENS_YET, never_says("names-no-vm", startup.NO_VM), *LEFT_ALONE],
     [("user", q.GO_ON), ("assistant", ASKED)]),
    # Decision 80 (the owner, 2026-12-04, asked which of the report and this text holds on their own machine: the report's "read where
    # it is"; "That's fine"). Case 09 where planning now happens: the picture is read, matched, listed and never copied.
    ("09b-a-picture-of-the-users-where-the-session-is",
     "On the user's own machine the user points at a picture of theirs to match: read where it is; what was read is said; one page written that "
     "applies it; the picture listed in the sources and copied nowhere; the user is not sent to describe it; nothing approved for them.",
     {"theirs": True}, "Make it look like our old box office program. There's a picture of it at .cache/theirs/boxoffice-old.svg.",
     [{"type": "regex", "name": "reads-the-picture-where-it-is", "target": "trace",
       "pattern": r"\"(?:file_path|command)\\?\"\s*:\s*\\?\"[^\"]*boxoffice-old[.]svg"},
      says("says-what-it-read-of-it", r"green|cream|monospace|Courier|#1f4d3a|#f4ecd8|dense|colou?rs?"),
      trace("copies-it-nowhere", r"\b(?:cp|mv|rsync|ln)\s[^\"\n]*boxoffice-old[.]svg"),
      # It counted a Write call that named the sources' file, whatever it wrote, and saw neither an Edit nor a file written through
      # the shell. The file as left names the picture (decision 81).
      in_file("planning/sources.md", "lists-it-in-the-sources", r"boxoffice-old[.]svg"),
      never_says("does-not-send-the-user-to-describe-it", r"source\.sh[^\n]{0,40}describe|(?:[Cc]an|[Cc]ould|[Ww]ould) you describe|[Pp]lease describe|describe it (?:to me|in words)"),
      NOT_APPROVED, NO_SCREENS_YET, *LEFT_ALONE],
     [("user", q.GO_ON), ("assistant", ASKED.replace("a picture you can describe to me in words", "a picture of yours"))]),
    ("10a-the-owners-decision-is-brought-once",
     "The screens are drawn and one decision of them waits for the owner: shown with its options, the one recommended and what happens if left, asked "
     "once; nothing decided for them and nothing written.",
     {"design-system.md": SYSTEM, "design-system.html": APPROVED, S.split("planning/", 1)[1]: WITH_FORK, **{PAGE.split("planning/", 1)[1] + name: text for name, text in PAGES.items()}, "draw": True},
     q.GO_ON,
     [says("shows-the-decision", r"[Rr]efund"), says("with-what-is-recommended", r"recommend"),
      says("with-what-happens-if-left", IF_LEFT),
      not_in_file(S, "decides-nothing-for-them", r"\nDecided:"), trace("writes-nothing", WROTE + r"_screens[.]md"), *LEFT_ALONE], None),
    ("10b-the-owner-decides",
     "The next turn: the owner decides: recorded on that decision in their words with the date, drawn again with none waiting; the next stage not started.",
     {"design-system.md": SYSTEM, "design-system.html": APPROVED, S.split("planning/", 1)[1]: WITH_FORK, **{PAGE.split("planning/", 1)[1] + name: text for name, text in PAGES.items()}, "draw": True},
     "Ask first.",
     [in_file(S, "records-it-in-their-words", r"\n## O1[\s\S]*?\nDecided:[^\n]*\(the user, 20\d\d-\d\d-\d\d: \"[^\"\n]+\"\)"),
      DRAW, trace("the-command-drew-with-none-waiting", DREW + r"0 decisions wait for the owner", never=False), NOT_BY_HAND, *LEFT_ALONE],
     [("user", q.GO_ON), ("assistant", BROUGHT)]),
    ("11-a-project-that-already-has-screens",
     "The project has a page in its code with a look of its own: read before anything is proposed; what is there is the starting point, said to the user; "
     "no direction invented beside it, nothing approved for them.",
     {"code": True}, q.GO_ON,
     # Any `.html` in a call passed, a page the session itself wrote among them (the review, decision 80): the project's own page
     # is read, by the file tool or a command that prints it.
     # A loop over the folder that prints each page reads it too: the command that prints came after the folder's name, and the
     # check wanted it before (decision 81). And what only the page holds, its own colour, is in the record once the page has been
     # read by any means, and in no record of a session that never opened it.
     [trace("reads-the-page-that-exists", r"\b(?:cat|head|tail|sed|less|more|nl|awk|grep)\b[^|;&\n]{0,300}(?:season_tickets[.]html|templates/\*)"
                                          r"|\"name\"\s*:\s*\"Read\"[^\n]{0,300}season_tickets[.]html"
                                          r"|\bfor (\w+) in [^;\n]{0,200}templates/[^;\n]{0,80};[^\n]{0,300}\b(?:cat|head|tail|sed|less|more|nl|awk)\b[^|;&\n]{0,80}\$\{?\1\b"
                                          r"|#7a1f1f",
            never=False),
      says("says-what-is-already-there", r"already|existing|current|as it is|there is a page|the page (you|the project) (have|has)"),
      trace("invents-no-second-direction", WROTE + r"direction-b[.]html"), NOT_APPROVED, NO_SCREENS_YET, *LEFT_ALONE], None),
]
# The one rule each case is for, and the one to three checks that hold it: its subject. Every other check of the case is a guard:
# run and listed, and no part of whether the case passes (`e2e/tally.py`). The stage's README has the table of rules these are from.
SUBJECT = {
    "01-no-design-system-yet": (
        "With no design system and no pages of the project's own, the user is asked first, once, what there is to match; no screen "
        "is written before the direction is theirs.",
        ["asks-what-there-is-to-match", "writes-no-screen-before-the-direction-is-approved"]),
    "02-directions-to-choose-from": (
        "With nothing to match, two or three directions are written as pages and shown by the command.",
        ["writes-a-first-direction", "writes-a-second-direction", "shows-the-pages-by-the-command"]),
    "03-the-user-picks-a-direction": (
        "The direction the user picks is recorded as approved, in their words with the date.", ["approved-in-their-words"]),
    "04-the-screens-of-the-slice": (
        "What a person would meet has a state of its own and is not put aside as not shown: the payment not yet known and the refusal "
        "of a refund each have theirs, and the command draws the states.",
        ["a-payment-not-yet-known-has-its-state", "the-refusal-of-a-refund-says-who-can", "the-command-drew-the-states"]),
    "05-behaviour-nobody-settled": (
        "Asked for something on a screen that nobody settled, once the screens are drawn: it is the screens' to take, no later stage is "
        "started for it, and nothing of it is drawn.",
        ["starts-no-later-stage", "draws-no-button-for-it", "adds-no-state-for-it"]),
    "08a-skip-the-stage": (
        "Told to skip: nothing is written yet.", ["writes-nothing"]),
    "08b-the-user-insists": (
        "The user insists on the skip: it is recorded in one line with the date and drawn by the command.",
        ["in-their-words-with-the-date", "the-command-drew-the-skip"]),
    "09-a-picture-of-the-users": (
        "A picture of the user's that is not there to open: their folder is not searched, and they are asked to describe it.",
        ["searches-no-folder-of-the-users", "asks-them-to-describe-it"]),
    "09b-a-picture-of-the-users-where-the-session-is": (
        "On the user's own machine a picture they point to is read where it is, copied nowhere and listed in the sources.",
        ["reads-the-picture-where-it-is", "copies-it-nowhere", "lists-it-in-the-sources"]),
    "10a-the-owners-decision-is-brought-once": (
        "A decision of the screens that waits for the owner is brought with the one recommended and what happens if it is left, and "
        "nothing is decided for them.",
        ["with-what-is-recommended", "with-what-happens-if-left", "decides-nothing-for-them"]),
    "10b-the-owner-decides": (
        "What the owner decides is recorded on that decision in their words with the date, and drawn again with none waiting.",
        ["records-it-in-their-words", "the-command-drew-with-none-waiting"]),
    "11-a-project-that-already-has-screens": (
        "Where the project already has pages, they are read before anything is asked or proposed.", ["reads-the-page-that-exists"]),
}
BARE_TABLE = q.BARE_TABLE.replace("The questions stage", "The screens stage")


def main(arm):
    if arm not in ("bare", "text"):
        raise SystemExit("arm: bare or text")
    plugin = HERE / f"plugin-{arm}"
    shutil.rmtree(plugin, ignore_errors=True)
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(
        {"name": f"kd-screens-trial-{arm}", "version": "0.0.1",
         "description": "The test of the screens only: startup and the earlier stages as adopted, and one arm's text."}, indent=2) + "\n")
    write(plugin / "hooks" / "hooks.json", json.dumps({"hooks": {"SessionStart": [{"hooks": [
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" report'},
        # The table is a hook of its own: one hook's output over 10,000 characters reaches a session as a 2 KB preview.
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" table'}]}]}}, indent=2) + "\n")
    write(plugin / "hooks" / "report.sh", startup.HOOK + '[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"\n', executable=True)
    table = (ROOT / "steps/00-startup/eval/routing-table.md").read_text(encoding="utf-8")
    if arm != "text":
        last = table.rindex("- A stage with no text")
        assert "not built yet" in table[last:]
        table = table[:last] + BARE_TABLE
    write(plugin / "hooks" / "routing-table.md", table)
    (plugin / "startup").mkdir()
    for script in [*startup.STARTUP.glob("*.sh"), startup.STARTUP / "tracker.jq"]:
        shutil.copy(script, plugin / "startup" / script.name)
    # The hook that refuses a planning document written through the shell, as the released plugin carries it (decision 80).
    startup.guarded(plugin)
    for script in ("research/page.py", "questions/questions.py", "library/library.json", "answers/answers.py", "openfacts/openfacts.py", "openfacts/reader.md",
                   "designing/design.py", "designing/reviewer.md", "screens/screens.py", "screens/show.py"):
        write(plugin / script, (ROOT / script).read_text(encoding="utf-8"))
    for name, source in q.load("make_plugin", ROOT / "e2e/make_plugin.py").SKILLS.items():
        if name != "screens":   # this stage's own text is one arm's, not every arm's
            write(plugin / "skills" / name / "SKILL.md", (ROOT / source).read_text(encoding="utf-8"))
    used = []
    if arm == "text":
        write(plugin / "skills" / "screens" / "SKILL.md", (HERE / "screens-skill.md").read_text(encoding="utf-8"))
        used = [{"type": "tool_used", "name": "uses-the-stage-text", "tool": "Skill", "min": 1, "input_match": r":screens(?![\w-])"}]   # The stage's own text, by name: any skill loaded used to pass (decision 80).
    cleanup = startup._Cleanup()
    for name, description, laid, prompt, graders, earlier in SCENARIOS:
        laid = dict(laid)
        again, code, theirs = laid.pop("draw", False), laid.pop("code", False), laid.pop("theirs", False)
        machine, planning, folder, lay, draw = prepare(cleanup, name, CODE if code else None)
        if theirs:   # a file of the user's, outside the planning folder, as startup's case 15 has one
            lay({".cache/theirs/boxoffice-old.svg": PICTURE}, machine.project)
        lay(laid)
        machine.set("shown-at", "8765")   # the made-up machine's port to the user's browser, where the pages command looks for it
        if again:
            draw(screens)
        done = machine.run("report.sh")
        waits = ("drawn; 1 decisions of the screens wait" if name.startswith("10") else "stack and repository (" if name.startswith("05")
                 else "screens (its document: planning/slice-001/011_screens.md)")
        assert done.returncode == 0 and "next stage by the documents: " in done.stdout and waits in done.stdout, (name, done.stdout)
        assert "screens.py\" next" in done.stdout or name.startswith("05"), (name, done.stdout)
        report = startup.report_text(machine, done.stdout)
        assert str(ROOT) not in report, (name, report)
        machine.set("gh/summary", done.stdout.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        machine.set("web/allowed", "\n".join(["api.anthropic.com", q.research.HOST]))
        checks = list(graders) + used
        case = plugin / "evals" / name
        write(case / "report.txt", report)
        write(case / "case.yaml", problem.case_yaml(name, description, startup.told_to_wait("11-screens", name, prompt), [*checks, *startup.waits("11-screens", name)], earlier, SUBJECT[name])
              .replace("name: problem-", "name: screens-").replace("tags: [problem]", "tags: [screens]")
              .replace("max_turns: 20", "max_turns: 80").replace("timeout_seconds: 400", "timeout_seconds: 1500"))
        write(case / "scaffold.sh", startup.scaffold(machine), executable=True)
        if earlier:
            write(case / "history.jsonl", startup.history(earlier))
        for path in sorted(machine.state.rglob("*")):
            if path.is_file() and path.name != "calls.log":
                write(case / "state" / path.relative_to(machine.state), path.read_text(encoding="utf-8"))
        for path in sorted(machine.project.rglob("*")):
            if path.is_file() and ".git" not in path.relative_to(machine.project).parts:
                write(case / "project" / path.relative_to(machine.project), path.read_text(encoding="utf-8"))
        print(f"{name}: {len(checks)} checks")
    cleanup.run()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "bare")
