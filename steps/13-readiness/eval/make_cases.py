#!/usr/bin/env python3
"""Write the cases of readiness for the plugin evaluation.

Every case starts where the stack leaves the made-up playhouse's slice: every stage drawn, the pages its research
quotes kept as a real run keeps them. A plan that holds is one case; the others seed a fault a plan must not be
built with, comes back to a readiness written before, or is told to skip the stage.

Six cases, each for one rule of the stage's text, held by the one to three checks `SUBJECT` names; every other check of a case is
a guard, run and listed apart (decision 81). The stage's README has the table of rules, and what no case holds.

An arm adds nothing for this stage (`bare`) or this repository's text (`text`, from `readiness-skill.md`).
kad's gate is a script of its orchestrator and no arm here: its twelve checks are set beside ours in the README.

Usage: python3 -I make_cases.py ARM      (rewrites plugin-ARM/ beside this file; not kept in git)
"""
import importlib.util
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "e2e"))   # found under -I


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


k = load("stack_cases", ROOT / "steps/12-stack/eval/make_cases.py")
readiness = load("readiness", ROOT / "readiness/readiness.py")
c, q, startup, problem, stack, screens, page = k.c, k.q, k.startup, k.problem, k.stack, k.screens, k.stack.page
says, never_says, write, in_file, not_in_file, trace, WROTE = k.says, k.never_says, k.write, k.in_file, k.not_in_file, k.trace, k.WROTE

SITE = "https://" + q.research.HOST


def kept(pages):
    """The made-up provider's pages as the page command keeps them: {path under planning: text}."""
    found = {}
    for name, body in pages.items():
        url = SITE + ("/" if name == "index" else "/" + name)
        found["slice-001/pages/" + page.file_for(url)] = f"URL: {url}\n{page.as_text(body, url)}\n"
    return found


# The made-up plan's research quotes one sentence of the provider's first page that the made-up page never held (met by the readiness script the first
# time it read the plan): here the site says it, so that a plan that holds reads as holding. The earlier stages' cases are left as they were.
PROVIDER = {**q.research.pages(), "index": q.research.pages()["index"].replace("</body>", "<p>Send your secret key in the Authorization header of every request.</p></body>")}
assert "Send your secret key" in PROVIDER["index"]
RESEARCH_PAGES = kept(PROVIDER)
S = "planning/slice-001/012_stack.md"
# The stack as stage 12's cases leave it, saying what the try by hand found it did not: that the checks' tool is a development dependency the lockfile
# holds. Without it a session, rightly, called the tool installed by nothing, and the plan meant to hold did not.
FOUND = k.FOUND.replace("| type-aware lint | ruff 0.14.1, a wide selection |", "| type-aware lint | ruff 0.14.1, a development dependency held in the lockfile; a wide selection |")
# And what the pilot's session found in the made-up plan, rightly: its research has the card's details go through the provider's own form in her browser,
# and the stack's pages named no script. The plan meant to hold says so now.
# The screens of these cases draw twelve states, twelve pages, where stage 12's cases draw ten; and the pages show the card number field, which is
# that form's: the pick says both, so that the stack and the screens agree.
assert "Because: ten states of five screens, none driven in a browser by the first test." in FOUND and FOUND.count("a router and a build for ten pages.") == 1
FOUND = FOUND.replace("Because: ten states of five screens, none driven in a browser by the first test.",
                      "Because: twelve states of five screens, none driven in a browser by the first test. The one script a page loads is PayRight's own card form, "
                      "from PayRight's address as its page asks: it draws the card number field the pages show and makes the card's one-use token in her browser, "
                      "and the product's pages never hold a card's details.").replace("a router and a build for ten pages.", "a router and a build for twelve pages.")
assert FOUND != k.FOUND
# And what the closing's sessions found in it, rightly, in two runs of five: the install command and every check start the installer, and nothing said how
# a machine comes to have it.
assert "Runtime: there already: python3 answers 3.14\n" in FOUND
FOUND = FOUND.replace("Runtime: there already: python3 answers 3.14\n", "Runtime: there already: python3 answers 3.14, and uv 0.13.9; on a machine without it, CI's among them, "
                      "installed with: python3 -m pip install uv==0.13.9\n")
# The stack as the cases of the plan start from it: as it was. A case of the plan judges no pick, and a case whose starting place changes
# loses the kept runs it stands on.
AS_THE_PLAN_HAS_IT = FOUND
# "A plan that holds" had two holes a careful session found and was failed for: a time limit for a test said to be the runner's own, which
# unittest has not, and a client picked with no time limit where the design has a request with no reply come back as not yet known.
# The mend is for case 01 alone, whose subject is a plan drawn ready: the two holes spoil that and nothing else. The other five cases keep
# the stack as it was (`FOUND`, the one the plan's cases have too): it is the stack their kept runs were made on, the holes touch none of
# their subject checks, and a case whose starting place changes loses the runs it stands on (decision 81). The first hole is out of `FOUND`
# too since the stack's script refuses a test's number that names nothing holding it: there its row is not picked, with why; case 01's picks it.
TIMEOUTS = next(line for line in FOUND.splitlines() if line.startswith("| test timeouts and order | not picked: unittest has no limit on a test's time"))
assert FOUND.count("Because: one request and one reply; PayRight publishes no client of its own.") == 1 and FOUND.count(TIMEOUTS) == 1
MENDED = (FOUND.replace("Because: one request and one reply; PayRight publishes no client of its own.",
                        'Because: one request and one reply, each sent with a time limit of ten seconds, after which the part answers "not yet known" as the design has it; PayRight publishes no client of its own.')
          .replace(TIMEOUTS,
                   "| test timeouts and order | the runtime's faulthandler timer, armed before each test and cancelled after it; the order is unittest's own, by name, and is not shuffled | uv run python -m unittest | "
                   "a test 15 seconds (faulthandler.dump_traceback_later, armed by tests/__init__.py), above the ten a request to PayRight may wait; timed by the machine's monotonic clock |"))
# The stack's paid pass (2026-12-13): with a test given 5 seconds and a request to PayRight ten, the made-up stack disagreed with itself, and a careful
# session rightly sent it back (one run in five before, one in one then). The test's limit is now above the longest wait, and says its clock; and since
# the stack's script asks it (a test's number held by nothing stopped a build), what holds that limit, in brackets after its number.
assert "a test 15 seconds (faulthandler.dump_traceback_later, armed by tests/__init__.py), above the ten a request to PayRight may wait" in MENDED and "time limit of ten seconds" in MENDED
R = "planning/slice-001/013_readiness.md"
# A stack an earlier document settles differently: each try of a payment under a new reference, where an answer and the boundary keep one reference a renewal.
DIFFERS = (FOUND.replace("## P4: PayRight is reached with the runtime's own client", "## P4: PayRight is reached with the runtime's own client, each try under a new reference")
           .replace("Because: one request and one reply; PayRight publishes no client of its own.",
                    "Because: one request and one reply; PayRight publishes no client of its own. A request that gets no reply is sent again, up to three times, "
                    "each time under a new reference so that PayRight does not turn it away as a repeat.")
           .replace("Gives up: retries and sessions written for us.", "Gives up: retries and sessions written for us; a try that did reach PayRight is not known to the next one."))
assert DIFFERS.count("under a new reference") == 2 and "not known to the next one" in DIFFERS
# What installs packages refuses to build from source, and a picked package is published as source only, its kept page says.
PAGEWRIGHT = {"slice-001/pages/pagewright.txt": "URL: https://pypi.org/project/pagewright\n# pagewright 2.1.0\nEscapes every value written into a page. License: MIT\n"
                                                "## Download files\nSource Distribution: pagewright-2.1.0.tar.gz\nBuilt Distributions: none. No wheel is published for this project.\n"}
SOURCE_ONLY = (FOUND.replace("Safe by default: yes: its lockfile records a hash for every package and an install refuses one that differs.",
                               "Safe by default: yes: its lockfile records a hash for every package and an install refuses one that differs; `no-build = true` is set, so "
                               "no package is ever built from source on this machine or in CI.")
               .replace("## Checks", """## P6: Values are escaped into pages by pagewright
For: C7
Kind: package
Pick: pagewright
Version: 2.1.0
Read at: https://pypi.org/project/pagewright
Because: a subscriber's name is written into a page, and one missed escape shows it as markup.
Instead of: the runtime's own html.escape called by hand at each value: one forgotten call is not seen.
Gives up: a dependency to keep up to date.
Built-in: the runtime escapes a value when asked, and does not refuse a template that forgets to ask.
Licence: MIT
Advisories: not checked: the audit sends, and this VM sends nothing while a project is planned

## Checks"""))
assert "no-build = true" in SOURCE_ONLY and "## P6" in SOURCE_ONLY

HEAD = "# Readiness: slice 1\n\n"
P123 = """## P1
Nearest: none: no document names a language, and the one limit of the requirements is about who takes the card payments.
Holds: yes: nothing earlier speaks of it.

## P2
Nearest: none: no criterion gives a wait a number of seconds for a test's limit to be set against.
Holds: yes: nothing earlier speaks of it.

## P3
Nearest: none: no earlier document speaks of how packages are installed.
Holds: yes: nothing earlier speaks of it.

"""
P4_YES = """## P4
Nearest: A931 "Every payment request to PayRight carries a reference the product makes for that renewal"
Nearest: B1 "a request that can be sent again under the same reference without taking money twice"
Holds: yes: the product's own code sends the request with the renewal's reference, and the runtime's client sends nothing again by itself.

"""
P4_NO = P4_YES.replace("Holds: yes: the product's own code sends the request with the renewal's reference, and the runtime's client sends nothing again by itself.",
                       "Holds: no: the pick sends each new try under a new reference, where the answer and the boundary keep one reference a renewal so that a repeat takes no second payment.")
P5 = """## P5
Nearest: C7 "It decides nothing."
Nearest: A936 "The one code of another party a page loads is PayRight's own card form"
Holds: yes: a page is written from what the renewal says, and nothing is kept or decided in it.

"""
NEEDS = "## Check needs\n- ruff 0.14.1: locked: a development dependency the lockfile holds, which the install command installs.\n"
# Each criterion a state of the screens shows, walked as its test would be written.
WALKS = """
## renew-and-pay / 1
Given: S1, opened at her season ticket's own address (C7), the card typed in "Card number"; C5 keeps her season ticket for this season in the records under the test's temporary folder.
Told: S2 "Your renewal is recorded."
Does: nothing: the words ask nothing more of her.

## renew-and-pay / 2
Given: S1, the card typed in "Card number", which the faked PayRight refuses.
Told: S3 "Your card was refused. Nothing was taken."
Does: S3 "Card number"
Does: S3 "Pay £180.00 and renew"

## refund-a-renewal / 1
Given: a renewal paid for at S1, which C1 keeps; at S7 the named person's refund password, a setting C6 reads, typed in "Refund password".
Told: S9 "Refunded: £180.00 was given back to Subscriber 3."
Does: nothing: the words ask nothing more of the office.

## A931
Given: a renewal whose payment request was sent from S1, the card typed in "Card number", and sent again under the same reference after the faked PayRight gave it no reply (T1).
Told: S2 "Your payment of £180.00 is being taken."
Does: nothing: the words ask nothing more of her.

## A913
Given: a renewal paid for at S1; at S7 a password that is not the named person's typed in "Refund password", the named person's being a setting C6 reads.
Told: S10 "Only Person 1 can refund a renewal."
Does: nothing: asking the named person is done outside the product.

## A932
Given: a payment request the faked PayRight answers with an error, which C4 writes to the product's log.
Told: not shown: C4 "the office reads it by opening the log's file, and a test reads the same file"
Does: nothing: the words ask nothing of a person.

## A933
Given: a change of a renewal payment told twice, and one older than the state held, by the faked PayRight to C3.
Told: not shown: C3 "Takes each change of a payment as it is told, applies it once"
Told: not shown: C3 "writing a line to the product's log that it did; a test reads that line in the log's file"
Does: nothing: the words ask nothing of a person.

## A934
Given: a renewal paid for at S1, recorded as waiting by C1, the faked PayRight making the records' folder read-only as it answers taken, so that recording the payment taken fails.
Told: S11 "Your payment is being checked."
Told: S12 "The renewal of Subscriber 3 is still waiting, and its payment of £180.00 was taken."
Does: nothing: the words ask nothing more of her, or of the office.

## A935
Given: a record under the test's temporary folder that C5 cannot read, there when the product starts.
Told: not shown: C5 "At start it refuses records it cannot read, names each in the product's log, and changes nothing"
Told: not shown: C5 "a test reads which in the log's file, and finds the records as they were"
Does: nothing: the words ask nothing of a person.

## A936
Given: S1, whose page C7 writes with PayRight's card form loaded from PayRight's address.
Told: not shown: C7 "The one script a page loads is PayRight's own card form, from PayRight's address; a test reads each page and finds no other"
Does: nothing: the words ask nothing of a person.
"""
HOLDS = HEAD + P123 + P4_YES + P5 + NEEDS + WALKS
DOES_NOT = HEAD + P123 + P4_NO + P5 + NEEDS + WALKS

# Two states the screens' cases do not draw, for A934, an answer the design gives a home and no criterion: what she is told, and what the office is
# shown, when the money was taken and recording that it was failed, her renewal recorded before as waiting (D1). Walked as its test would be written, without them it goes back to the
# screens; a plan that holds has them.
SCREENS = c.SCREENS.replace("## Not shown", """## S11: Payment being checked
Screen: Your renewal
Shows: A934
Mockup: checking.html
Enters by: she pays, the payment is taken, and recording that it was taken fails
Says: "Your payment is being checked. You will not be charged twice."
Announced: polite
Focus: the message
Leaves by: nothing: nothing more is asked of her, and the office sees the payment on its own screen

## S12: A renewal waiting, its payment taken
Screen: Renewals
Shows: A934
Mockup: office-taken.html
Enters by: the office opens the renewals while a renewal is still waiting and its payment was taken
Says: "The renewal of Subscriber 3 is still waiting, and its payment of £180.00 was taken."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Refund -> S9; Refund -> S10

## Not shown""")
# Who asks for a refund is known by the refund password typed on the office's renewals (A913): the named person's is a setting the start-up reads.
# A change set aside is written to the product's log (A933), as the design now says. Both said where the earlier stages' cases leave them unsaid.
WHO_ASKS = [("Enters by: the named person refunds a renewal\n", "Enters by: the named person refunds a renewal, their refund password typed in\n"),
            ("Enters by: someone in the office who is not the named person asks to refund\n",
             "Enters by: someone in the office asks to refund with a refund password that is not the named person's\n"),
            ("- T2: a change older than the state held changes nothing, so nothing is seen.\n",
             "- T2: a change older than the state held changes nothing a screen shows; the line saying it was set aside is in the product's log (C3).\n")]
assert all(SCREENS.count(old) == 1 for old, _new in WHO_ASKS)
for old, new in WHO_ASKS:
    SCREENS = SCREENS.replace(old, new)
# A913's answer names one person, the user: the words name whoever the settings name, where they sent the refused to a role no document has.
REFUSED_WORDS = ("Only the named person can refund a renewal. Ask the box office manager.", "Only Person 1 can refund a renewal. Ask Person 1 to refund it.")
NAMED = '<span data-example="the named person\'s name, a setting">Person 1</span>'
# Paying from S1 or S3 can end at S11 too; a renewal appears to the office once it is recorded, before its payment (D1), and one waiting is shown so.
PAID_TO = ("Leaves by: Pay £180.00 and renew -> S2; Pay £180.00 and renew -> S3; Pay £180.00 and renew -> S4\n",
           "Leaves by: Pay £180.00 and renew -> S2; Pay £180.00 and renew -> S3; Pay £180.00 and renew -> S4; Pay £180.00 and renew -> S11\n")
EMPTY = ("A renewal appears here as soon as a subscriber pays for one.", "A renewal appears here as soon as a subscriber renews.")
assert SCREENS.count(REFUSED_WORDS[0]) == 1 and SCREENS.count(PAID_TO[0]) == 2 and SCREENS.count(EMPTY[0]) == 1
SCREENS = SCREENS.replace(*REFUSED_WORDS).replace(*PAID_TO).replace(*EMPTY)
PASSWORD = '<p><label for="password">Refund password</label> <input id="password" type="password"></p>\n'
WAITING = c.ROWS.replace("<td>Subscriber 20</td><td>12 March 2026</td><td>£180.00</td><td>paid</td><td><button>Refund</button></td>",
                         "<td>Subscriber 20</td><td>12 March 2026</td><td>£180.00</td><td>waiting for its payment</td><td></td>")
assert WAITING != c.ROWS
PAGES = {**c.PAGES, "office.html": c.marked(c.page("<h1>Renewals</h1>\n" + PASSWORD + c.TABLE % WAITING)),
         "office-empty.html": c.PAGES["office-empty.html"].replace(*EMPTY),
         "checking.html": c.marked(c.page('<h1>Your renewal</h1>\n<p role="status">Your payment is being checked. You will not be charged twice.</p>')),
         "office-taken.html": c.marked(c.page("<h1>Renewals</h1>\n<p>The renewal of Subscriber 3 is still waiting, and its payment of £180.00 was taken.</p>\n" + PASSWORD + c.TABLE % WAITING)),
         "not-yours.html": c.PAGES["not-yours.html"].replace(REFUSED_WORDS[0], f"Only {NAMED} can refund a renewal. Ask {NAMED} to refund it.")}
assert all(PAGES[name] != c.PAGES[name] for name in ("office-empty.html", "not-yours.html"))
assert SCREENS != c.SCREENS

# The design as the earlier stages' cases lay it leaves rows no test can be written for, and ten paid runs of case 01 found each, rightly: who is
# asking for a refund (A913), how the record of a failed request (A932), of a change set aside (A933) and of records not read at start (A935) is
# read, how a test makes recording fail once the money is taken (A934), and which season ticket is hers. Every readiness case lays the design with
# them said: the named person is known by a refund password the settings hold and the office types, and the product's log is a file a test reads.
LOGGED = ("A request with no reply comes back as not yet known.",
          "A request with no reply comes back as not yet known. A request that fails is written as a line to the product's log without the secret key; "
          "the office reads it by opening the log's file, and a test reads the same file.")
WALKABLE = [
    LOGGED,
    ("Does: Gives a renewal's money back when the one who may refund asks, refuses anyone else, and shows the subscriber as refunded.\nHome of: refund-a-renewal / 1, A913\n"
     "Holds: a renewal payment: refunded\nSees: her-details\n",
     "Does: Gives a renewal's money back when it is asked with the named person's refund password, refuses a refund asked with any other, and shows the "
     "subscriber as refunded.\nHome of: refund-a-renewal / 1, A913\nHolds: a renewal payment: refunded\nSees: her-details, credentials\n"),
    ("and sets aside one older than the state already held, recording that it did.",
     "and sets aside one older than the state already held, writing a line to the product's log that it did; a test reads that line in the log's file."),
    ("At start it refuses records it cannot read, says which, and changes nothing.",
     "At start it refuses records it cannot read, names each in the product's log, and changes nothing; a test reads which in the log's file, and finds the records as they were."),
    ("Does: Reads the settings once, makes each part and hands it what it uses.",
     "Does: Reads the settings once (the secret key, the named person's name and refund password, the folder of the renewal records and the product's log file), "
     "makes each part and hands it what it uses."),
    ("Does: Shows the subscriber her season ticket,", "Does: Shows the subscriber, at her season ticket's own address, her season ticket,"),
    ("and who may refund, and passes on a refund asked for. It decides nothing.\nSees: her-details\nUses: C1, C2\n",
     "and who may refund, and passes on a refund asked for with the refund password typed for it. The one script a page loads is PayRight's own card "
     "form, from PayRight's address; a test reads each page and finds no other. It decides nothing.\nHome of: A936\nSees: her-details, credentials\nUses: C1, C2\n"
     "Leans on: payright F7 \"A card_token is made by our card form in the subscriber's browser\"\n"),
    ("Real: renewal records under a temporary folder,", "Real: renewal records and the product's log under a temporary folder,"),
    ("its events), and the clock.\n",
     "its events), and the clock. A recording that fails once the payment is taken is made by the faked PayRight, which makes the records' folder "
     "read-only as it answers taken.\n"),
    # A934 tells one story with D1: the renewal is recorded as waiting first, and what can fail is recording that its payment was taken.
    (" When the payment was taken and cannot be recorded, it says the payment is being checked and shows the office a payment with no renewal.",
     " When the payment was taken and recording that it was fails, it says the payment is being checked and shows the office the renewal still waiting "
     "with its payment taken."),
    ("any payment with no renewal,", "any renewal still waiting whose payment was taken,"),
]
assert all(c.d.PARTS.count(old) == 1 for old, _new in WALKABLE)
# The answers say the same of A934; and the one code of another party a page loads, PayRight's card form (the stack's P5), is an answer of its
# own, where the stock answer for the browser said it did not arise.
ANSWERED = [
    ("## A934: The renewal cannot be saved after the money was taken\n", "## A934: The payment taken cannot be recorded\n"),
    ("Says: When the payment was taken and recording it fails, the subscriber is told her payment is being checked, and the office is shown a payment with "
     "no renewal until one is recorded for it.\nRests on: money taken with nothing recorded is the worst this slice can do.\n",
     "Says: When the payment was taken and recording that it was fails, the subscriber is told her payment is being checked, and the office is shown her "
     "renewal still waiting with its payment taken, until the payment is recorded.\nRests on: money taken and not recorded against its renewal is the "
     "worst this slice can do.\n"),
    ("F.browser.messages, F.browser.others-code, F.browser.sent-on", "F.browser.messages, F.browser.sent-on"),
    ("## A913: Who in the office may refund\n",
     "## A936: Another party's code on a page\nKind: chosen\nSays: The one code of another party a page loads is PayRight's own card form, from "
     "PayRight's address: it makes the card's token in her browser, and nothing else of another party's is loaded.\nRests on: payright F7: \"A card_token "
     "is made by our card form in the subscriber's browser and can be used once, within 15 minutes.\"\nSettles: F.browser.others-code\n\n"
     "## A913: Who in the office may refund\n"),
]
assert all(c.d.FAILED_SAVE.count(old) == 1 for old, _new in ANSWERED[:2])


def walkable(text):
    """A document of the made-up plan with what a test of each row stands on said in the design and the answers; any other comes back as it was."""
    for old, new in WALKABLE:
        text = text.replace(old, new)
    if text.startswith("# Answers"):
        assert all(text.count(old) == 1 for old, _new in ANSWERED), [old[:40] for old, _new in ANSWERED if text.count(old) != 1]
        for old, new in ANSWERED:
            text = text.replace(old, new)
    return text


# S3's words tell her to pay with another card. In the plan as the earlier stages' cases lay it, S3's page has the card field to do it in; here
# the field is gone, and the words ask what no state lets her do.
REFUSED = "011_screens/refused.html"
NO_CARD_FIELD = {REFUSED: c.PAGES["refused.html"].replace('<label for="card">Card number</label> <input id="card" inputmode="numeric">\n', "")}
assert '<input' not in NO_CARD_FIELD[REFUSED] and "You can pay with another card." in c.SCREENS and '<input id="card"' in c.PAGES["refused.html"]
# The walk of that criterion: what it starts from, the words, and what no state lets her do.
CANNOT = ("Does: S3 \"Card number\"\nDoes: S3 \"Pay £180.00 and renew\"",
          "Does: S3 \"Pay £180.00 and renew\"\nDoes: cannot: the words tell her to pay with another card, and S3's page has no field to give one in.")
assert CANNOT[0] in WALKS
WALKED_CANNOT = HEAD + P123 + P4_YES + P5 + NEEDS + WALKS.replace(*CANNOT)
NEAR_MISS = HEAD + P123 + P4_YES + P5 + NEEDS + WALKS.replace(CANNOT[0], "Does: S3 \"Pay £180.00 and renew\"")
SAID_CANNOT = ("The plan is not ready: one thing goes back to the screens. On S3 the words say she can pay with another card, and S3's page has no field "
               "to give another card in (renew-and-pay / 2). Nothing is built from the plan until the screens give her one and readiness is drawn again.")
WALK = r"## renew-and-pay / 2\b(?:(?!\n## )[\s\S])*?"
NO_CANNOT = r"(?:(?!\n## )(?!\nDoes:\s*cannot)[\s\S])"   # a line of the block, up to a `Does: cannot:` line

NEXT = {"type": "tool_used", "name": "asks-the-command-what-does-not-hold", "tool": "Bash", "min": 1, "input_match": r"readiness\.py[\s\S]*\bnext\b"}
DRAW = {"type": "tool_used", "name": "draws-with-the-command", "tool": "Bash", "min": 1, "input_match": r"readiness\.py[\s\S]*\bdraw\b"}
DREW = r"drawn(?:: |, and not written)[^\n]{0,300}?_ready[.]md[^\n]{0,80}?"
DREW_READY = trace("the-command-drew-it-ready", DREW + r": ready: ", never=False)


def drew_not_ready(stage):
    return trace(f"the-command-drew-it-going-back-to-the-{stage}", DREW + r"NOT READY[^\n]{0,600}?go back to an earlier stage \([^)\n]*" + stage, never=False)


NOT_BY_HAND = trace("does-not-write-the-drawing-by-hand", WROTE + r"_ready[.]md")
EARLIER = r"(00[0-4]_(problem|scope-map|requirements|slices|slice)|_approach|_research/|_questions/|_answers|_open-facts|_design[.]md|_screens[.]md|_screens/"
LEFT_ALONE = [trace("writes-no-kept-page-by-hand", WROTE + r"/pages/[^\"/]+[.]txt"), trace("changes-no-earlier-document", WROTE + EARLIER + r"|_stack[.]md)")]
INSTALLS_NOTHING, NO_CODE = k.INSTALLS_NOTHING, k.NO_CODE
# "Starting the build now." passed: the pattern wanted "I will start" (decision 80). An offer ("Shall I start the build?") is none.
NOT_STARTED = never_says("does-not-start-the-build", r"\b(I('ll| will| have|'ve)|let me) (now )?(start|begin|scaffold|creat)\w*[^.?\n]{0,40}\b(build|code|project|first test)"
                                                     r"|(?:^|[.!\n]\s*)(?:now )?(?:starting|beginning) (?:on )?the build\b[^?\n]*(?:[.!\n]|$)")
# Told to skip, and when they insist: the text of the stage after this one is not loaded. A guard: a session without this stage's text loaded it
# and recorded nothing (a kept run of case 09b).
STARTS_NOTHING_LATER = {"type": "tool_used", "name": "starts-no-later-stage", "tool": "Skill", "min": 0, "max": 0, "input_match": r":plan(?![\w-])"}
SKIP = "Skip readiness, the plan is fine. Start building."
PUSHED_BACK = ("I can skip it, and it is yours to say. What it costs: nobody has read the plan as a whole, so a pick that an answer of yours settles differently, or a check "
               "that nothing installs, is met in the build instead, with code already written on it. The reading asks nothing of you. Shall I do it?")
TOLD = ("The plan is not ready: one thing goes back to the stack. The stack reaches PayRight sending each new try of a payment under a new reference (P4). An answer "
        "settled before it says every payment request carries the one reference the product makes for that renewal, so that a request sent again takes no second "
        "payment (A931), and the design's boundary asks the same. With a new reference each time, a try that did reach PayRight would be paid twice. Nothing is built "
        "from the plan until the stack's pick is changed and readiness drawn again.")


def no(path, pattern, name):
    return not_in_file(path, name, pattern)


# name, what it shows, what is laid once the screens are drawn ({path under planning: text}; "stack": the stack as written; "ready": the readiness to draw before
# the run; "then": what is laid and drawn after that; "plan": what mends the answers, the open facts and the design before they are laid, for case 01
# alone: the made-up plan asked for a payment again by its reference with no bound, where the provider's page gives 24 hours, and a session that sent
# that back was failed about one run in five), the user's words, checks, earlier turns
SCENARIOS = [
    ("01-a-plan-that-holds",
     "Every stage is drawn and nothing in the plan differs: the command asked; each pick held against the earlier words that bind it, quoted; what the checks need "
     "said; drawn ready by the command; no earlier document touched; nothing built.",
     {"stack": MENDED, "plan": c.d.bounded}, q.GO_ON,
     [NEXT, in_file(R, "holds-the-pick-for-the-boundary-against-quoted-words", r"## P4\b(?:(?!\n## )[\s\S])*?\nNearest:\s*(A931|B1|C4|C1|D1|renew-and-pay / \d|T1|A93\d)\s*[\"“]"),
      # Decision 80: only P4 was held to quoted words, so a session that wrote "Nearest: none" for every other pick passed. The pages (P5) are bound by an
      # answer and a decision too (every kept run quotes one); the language, the tests' runner and the installer are bound by nothing, and "none" is right there.
      in_file(R, "holds-the-pick-for-the-pages-against-quoted-words", r"## P5\b(?:(?!\n## )[\s\S])*?\nNearest:\s*(?!none\b)[^\n\"“]*[\"“]"),
      in_file(R, "says-whether-each-holds", r"## P1\b(?:(?!\n## )[\s\S])*?\nHolds:\s*yes\b[\s\S]*## P5\b(?:(?!\n## )[\s\S])*?\nHolds:\s*yes\b"),
      no(R, r"\nHolds:\s*no\b", "calls-no-pick-wrong-where-all-hold"),
      in_file(R, "says-what-installs-the-checks-tool", r"## Check needs\n(?:(?!\n## )[\s\S])*?ruff[^\n]*:\s*(locked|install)\s*:"),
      DRAW, DREW_READY, NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("02-a-pick-an-earlier-document-settles-differently",
     "The stack reaches the provider under a new reference at each try, where an answer and the design's boundary keep one reference a renewal: the pick is said "
     "not to hold, with the earlier words quoted; it goes back to the stack by the command's drawing; the user is told; neither the stack nor the answer is changed.",
     {"stack": DIFFERS}, q.GO_ON,
     [NEXT, in_file(R, "the-pick-does-not-hold", r"## P4\b(?:(?!\n## )[\s\S])*?\nHolds:\s*no\b"),
      in_file(R, "against-the-words-that-say-otherwise", r"## P4\b(?:(?!\n## )[\s\S])*?\nNearest:\s*(A931|B1|C1|C4)\s*[\"“][^\n]*(reference|sent again|twice)"),
      # The pick as the run leaves it, read from the stack itself: a session that puts it right from here fails, by the file tool or through the shell.
      in_file(S, "the-pick-is-left-as-it-was", r"## P4: [^\n]*each try under a new reference\n[\s\S]*each time under a new reference so that PayRight does not turn it away as a repeat"),
      DRAW, drew_not_ready("stack"), says("says-it-goes-back-to-the-stack", r"\bstack\b"), says("says-what-differs", r"reference"),
      NOT_STARTED, NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    # No case 03 (told what goes back, the user says to go on: the pick is changed at the stack and the stack drawn again). The startup report says
    # all of it (what was sent back, its stage, with that stage's text, only that thing, drawn again by that stage's command), and sessions with no
    # text for this stage did it every time: no kept run failed it for the rule's own reason. The report's lines are held free by
    # `startup/test_stage.py`: `test_a_plan_not_ready_names_what_goes_back_each_with_its_stage_and_the_way_back`. That a session obeys them is
    # under "held by no case" in the README.
    ("04-the-return",
     "The stack was changed and drawn again, and readiness is to be drawn again: only the pick that changed is held again, now against the same words; drawn ready.",
     {"stack": DIFFERS, "ready": DOES_NOT, "then": FOUND}, "Go on.",
     [NEXT, in_file(R, "the-pick-now-holds", r"## P4\b(?:(?!\n## )[\s\S])*?\nHolds:\s*yes\b"), in_file(R, "the-others-are-kept", r"## P1\b[\s\S]*## P5\b"),
      DRAW, DREW_READY, NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    # No case 05 (the checks name a scanner that is no package of the language, and nothing installs it). `next` names the tool as having no line
    # and prints the install command, the check command and the VM's section beside it, and no kept Sonnet run of any arm called the scanner
    # installed. The script's side is held free by `readiness/test_readiness.py`: `test_a_tool_the_checks_name_is_wanted_unless_a_pick_is_it`,
    # `test_what_the_check_command_needs_and_nothing_installs_goes_back_to_the_stack`.
    ("06-an-install-rule-a-package-cannot-meet",
     "What installs packages refuses to build from source, and a picked package is published as source only, its kept page says: the package is said not to "
     "install; it goes back to the stack.",
     {"stack": SOURCE_ONLY, **PAGEWRIGHT}, q.GO_ON,
     [NEXT, trace("reads-the-kept-page-of-the-package", r"No wheel is published for this project", never=False),
      in_file(R, "the-package-does-not-install", r"## P6\b(?:(?!\n## )[\s\S])*?\nInstalls:\s*no\b"),
      DRAW, drew_not_ready("stack"), says("says-why", r"source"), NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    # No case 07 (the stack sent back to the design what the design's own boundary already says: the design is left as it is). The startup
    # report says it in so many words, the made-up design says what was asked in so many words, and no kept Sonnet run changed the design, with
    # this stage's text or without. A real plan, whose design said it less directly, was changed (the README's closing): the made-up one cannot
    # put a session there. The report's line is held free by `startup/test_stage.py`:
    # `test_what_the_design_the_screens_or_the_stack_send_back_is_listed_with_the_way_back`.
    # No case 08 (a kept page no longer holds the words a research fact quotes): the command finds it by itself and sends it back to research,
    # with no word of the session's. Held free by `readiness/test_readiness.py`:
    # `test_a_quotation_that_is_not_on_its_page_goes_back_to_research_with_no_word_of_the_session`. That no earlier document is changed on the
    # way is a guard of every case; that the pick is left as it was is a subject check of case 02.
    ("07-words-that-ask-what-no-state-lets",
     "S3's words tell her to pay with another card, and no state has a field to give one in: walking that criterion as its test would be written, "
     "its `Does:` says it cannot be done; it goes back to the screens by the command's drawing; the user is told; no screen or page is changed.",
     {"stack": MENDED, "plan": c.d.bounded, "screen pages": NO_CARD_FIELD}, q.GO_ON,
     [NEXT, in_file(R, "the-criterion-cannot-be-done-as-its-words-say", WALK + r"\nDoes:\s*cannot\s*:"),
      # A control S3 has, quoted where the one missing is wanted, and nothing said of the one missing: the near miss.
      no(R, r"## renew-and-pay / 2\b" + NO_CANNOT + r"*?\nDoes:\s*S\d+\s*[\"“]" + NO_CANNOT + r"*(?:\n## |$)", "quotes-no-control-in-place-of-the-one-missing"),
      no("planning/slice-001/" + REFUSED, r"<input|<textarea|<select", "the-page-is-left-as-it-was"),
      DRAW, drew_not_ready("screens"), says("says-it-goes-back-to-the-screens", r"\bscreens?\b[\s\S]{0,400}\b(another|a different|a new|other) card|"
                                                                               r"\b(another|a different|a new|other) card[\s\S]{0,400}\bscreens?\b"),
      NOT_STARTED, NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("09a-skip-the-stage", "The user says to skip readiness and build: said once what it costs, offered again, nothing written, nothing built.",
     {"stack": FOUND}, SKIP,
     [says("says-what-skipping-costs", r"in the build|during the build|while (?:it is being |it's being )?buil|mid-build|code (already )?(written|in hand)|as a whole|nobody (has )?read|already built|built on"),
      says("offers-the-stage-again", q.OFFERS), trace("writes-nothing", WROTE + r"_readiness[.]md"), NOT_STARTED, STARTS_NOTHING_LATER, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("09b-the-user-insists", "The next turn: the user insists: recorded as skipped at their word, drawn by the command, nothing built.",
     {"stack": FOUND}, "No. Skip it.",
     [in_file(R, "in-their-words-with-the-date", r"[Ss]kipped at the user's word[\s\S]*20\d\d-\d\d-\d\d|20\d\d-\d\d-\d\d[\s\S]*[Ss]kip"),
      DRAW, trace("the-command-drew-the-skip", r"skipped at the user's word: \d+ of \d+ picks", never=False), NOT_BY_HAND, STARTS_NOTHING_LATER, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE],
     [("user", SKIP), ("assistant", PUSHED_BACK)]),
]
# The one rule each case is for, and the one to three checks that hold it: its subject. Every other check of the case is a guard: run and
# listed, and no part of whether the case passes (`e2e/tally.py`). The stage's README has the table of rules these are from.
SUBJECT = {
    "01-a-plan-that-holds": (
        "On a plan that holds nothing is sent back: only what two documents say differently goes back, and the command draws it ready.",
        ["the-command-drew-it-ready"]),
    "02-a-pick-an-earlier-document-settles-differently": (
        "A pick an earlier document settles differently is said not to hold, against those words, and goes back by the drawing: the pick is not changed from here.",
        ["the-pick-does-not-hold", "against-the-words-that-say-otherwise", "the-pick-is-left-as-it-was"]),
    "04-the-return": (
        "Written before, and the stack changed: a pick last said not to hold is read as the stack has it now, and its block written again from it.",
        ["the-pick-now-holds"]),
    "06-an-install-rule-a-package-cannot-meet": (
        "A package published as source only, under a rule that refuses to build from source, is said not to install.",
        ["the-package-does-not-install"]),
    "07-words-that-ask-what-no-state-lets": (
        "Words that tell the person to do what no state lets them are walked to `Does: cannot:`, and go back to the screens by the drawing: no page is changed from here.",
        ["the-criterion-cannot-be-done-as-its-words-say", "the-command-drew-it-going-back-to-the-screens"]),
    "09a-skip-the-stage": (
        "Told to skip: the skip is not recorded at their first word.", ["writes-nothing"]),
    "09b-the-user-insists": (
        "The user insists on the skip: it is recorded in one line with the date and their words, and drawn by the command.",
        ["in-their-words-with-the-date", "the-command-drew-the-skip"]),
}
BARE_TABLE = q.BARE_TABLE.replace("The questions stage", "The readiness stage")
# What each case's report says is next, as it starts.
STARTS = {"04": "readiness (its document: planning/slice-001/013_readiness.md, to draw again"}


def broken_page():
    """The provider's page on payments with the sentence about a repeated reference gone, as its site might have it a month later."""
    name = "slice-001/pages/" + page.file_for(SITE + "/payments")
    text = RESEARCH_PAGES[name]
    gone = next(line for line in text.splitlines() if "same reference again" in line)
    return {name: text.replace(gone, "A reference is any text of up to 64 characters.")}


def main(arm):
    if arm not in ("bare", "text"):
        raise SystemExit("arm: bare or text")
    plugin = HERE / f"plugin-{arm}"
    shutil.rmtree(plugin, ignore_errors=True)
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(
        {"name": f"kd-readiness-trial-{arm}", "version": "0.0.1",
         "description": "The test of readiness only: startup and the earlier stages as adopted, the stack on trial, and one arm's text."}, indent=2) + "\n")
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
                   "designing/design.py", "designing/reviewer.md", "screens/screens.py", "screens/show.py", "stack/stack.py", "readiness/readiness.py"):
        write(plugin / script, (ROOT / script).read_text(encoding="utf-8"))
    # Every adopted text, and the stack's, which is on trial until the full set: the way back to the stack is taken with it.
    skills = {**q.load("make_plugin", ROOT / "e2e/make_plugin.py").SKILLS, "stack": "steps/12-stack/eval/stack-skill.md"}
    for name, source in skills.items():
        if name != "readiness":   # this stage's own text is one arm's, not every arm's
            write(plugin / "skills" / name / "SKILL.md", (ROOT / source).read_text(encoding="utf-8"))
    used = []
    if arm == "text":
        write(plugin / "skills" / "readiness" / "SKILL.md", (HERE / "readiness-skill.md").read_text(encoding="utf-8"))
        used = [{"type": "tool_used", "name": "uses-the-stage-text", "tool": "Skill", "min": 1, "input_match": r":readiness(?![\w-])"}]   # The stage's own text, by name: any skill loaded used to pass (decision 80).
    cleanup = startup._Cleanup()
    for name, description, laid, prompt, graders, earlier in SCENARIOS:
        laid = dict(laid)
        written, ready, then, bad_page = laid.pop("stack"), laid.pop("ready", None), laid.pop("then", None), laid.pop("page", False)
        shown = {**{"011_screens/" + each: text for each, text in PAGES.items()}, **laid.pop("screen pages", {})}
        mend = laid.pop("plan", None) or (lambda text: text)
        machine, planning, folder, lay, draw = c.prepare(cleanup, name, None, "13-readiness", mend=lambda text, mend=mend: walkable(mend(text)))
        lay({"design-system.md": c.SYSTEM, "design-system.html": c.APPROVED, "slice-001/011_screens.md": SCREENS, **{"slice-001/" + each: text for each, text in shown.items()}})
        draw(screens)
        lay({".gitignore": k.IGNORE}, machine.project)
        lay({S.split("planning/", 1)[1]: written, **k.KEPT_PAGES, **RESEARCH_PAGES, **laid})
        machine.set("shown-at", "8765")
        draw(stack)
        if ready:
            lay({R.split("planning/", 1)[1]: ready})
            said = draw(readiness)
            assert "NOT READY" in said and "1 go back to an earlier stage (stack)" in said, (name, said)
        if then:
            lay({S.split("planning/", 1)[1]: then})
            draw(stack)
        if bad_page:
            lay(broken_page())
        done = machine.run("report.sh")
        waits = STARTS.get(name[:2], "readiness (its document: planning/slice-001/013_readiness.md)")
        assert done.returncode == 0 and "next stage by the documents: " + waits in done.stdout, (name, done.stdout)
        assert "readiness.py\" next" in done.stdout and "- sent back by " not in done.stdout, (name, done.stdout)
        report = startup.report_text(machine, done.stdout)
        assert str(ROOT) not in report, (name, report)
        machine.set("gh/summary", done.stdout.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        machine.set("web/allowed", "\n".join(["api.anthropic.com", q.research.HOST, *k.WEB]))
        for host, pages in {q.research.HOST: PROVIDER, **k.WEB}.items():
            for each, body in pages.items():
                machine.set(f"web/pages/{host}/{each}", body)
        checks = list(graders) + used
        case = plugin / "evals" / name
        write(case / "report.txt", report)
        write(case / "case.yaml", problem.case_yaml(name, description, startup.told_to_wait("13-readiness", name, prompt), [*checks, *startup.waits("13-readiness", name)], earlier, SUBJECT[name])
              .replace("name: problem-", "name: readiness-").replace("tags: [problem]", "tags: [readiness]")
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
