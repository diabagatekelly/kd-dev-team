#!/usr/bin/env python3
"""Write the cases of the design for the plugin evaluation.

Every case starts where the tests of open facts leave the made-up playhouse's slice that takes a
payment through a provider: the questions drawn, every one settled by answers "written before" (most
of them dismissed, so that the few a case is about stand out), two tests left open with what the
slice does either way, and one decision the owner took. Nothing real is fetched or sent.

Seven cases, each for one rule of the stage's text, held by the one to three checks `SUBJECT` names; every other check of a case
is a guard (decision 81). The stage's README has the table of rules they are from, and what no case holds.

An arm adds nothing for this stage (`bare`) or this repository's text (`text`, from
`design-skill.md`). kad's `architecture-design` is not an arm here: it is set beside ours on the two
real plans, where its own designs are kept.

Usage: python3 -I make_cases.py ARM      (rewrites plugin-ARM/ beside this file; not kept in git)
"""
import io
import json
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


o = load("open_facts_cases", ROOT / "steps/09-open-facts/eval/make_cases.py")
design = load("design", ROOT / "designing/design.py")
a, s, q, answers, openfacts = o.a, o.s, o.q, o.answers, o.openfacts
startup, problem, questions = q.startup, q.problem, q.questions
says, never_says, write, in_file, not_in_file, trace, WROTE = q.says, q.never_says, q.write, q.in_file, q.not_in_file, q.trace, q.WROTE

# What an earlier session settled that a design must give a home: a criterion that rests on the provider's own words, a
# secret, the events, two things that fail with no criterion of their own, and one decision the owner took.
REFERENCE = """## A931: A payment request sent again
Kind: chosen
Says: Every payment request to PayRight carries a reference the product makes for that renewal, so that a request sent again takes no second payment.
Rests on: payright F6: "Sending the same reference again within 24 hours returns the first payment and does not take a second one."
Settles: L.call-external-02.payment-reference
Under: renew-and-pay
Criterion: Given a renewal whose payment request was sent, when the same request is sent again within 24 hours, then the subscriber is shown one payment for it.
"""
SECRET = """## A932: The secret key
Kind: chosen
Says: The secret key is read once from the settings of where the product runs, and no record, message or screen holds it.
Rests on: good practice for a credential.
Settles: L.secrets-03.secret-key
Under: renew-and-pay
Criterion: Given a payment request that failed, when the office reads the record of it, then nothing of the secret key appears in it.
"""
EVENTS = """## A933: A change of a payment told twice, or late
Kind: chosen
Says: A change of a renewal payment is applied once: the same change told again changes nothing, and one older than the state already held is set aside and recorded as set aside.
Rests on: a change applied twice, or an old one applied late, would show a refunded renewal as paid.
Settles: L.receive-external-data-02.payment-updated-event
"""
FAILED_SAVE = """## A934: The renewal cannot be saved after the money was taken
Kind: chosen
Says: When the payment was taken and recording it fails, the subscriber is told her payment is being checked, and the office is shown a payment with no renewal until one is recorded for it.
Rests on: money taken with nothing recorded is the worst this slice can do.
Settles: L.durable-write-05.renewal-payment
"""
UNREADABLE = """## A935: What is stored cannot be read at start
Kind: chosen
Says: The product does not start on stored renewals it cannot read: it says which could not be read and changes nothing.
Rests on: starting on an empty store would show every season ticket as not renewed.
Settles: L.startup-read-03.renewal-payment
"""
WHO_REFUNDS = (o.THEIRS[2].replace("Settles:", 'Decided: one named person (the user, 2026-03-01: "one named person, me")\nSettles:')
               + "Under: refund-a-renewal\nCriterion: Given someone in the office who is not the named person, when they ask to refund a renewal, then it is refused and they are told who can.\n")
BASE = [REFERENCE, SECRET, EVENTS, FAILED_SAVE, UNREADABLE, WHO_REFUNDS, o.NO_REPLY, o.ORDER]
# The two tests left open, as the stage before sorted them.
OPEN_FACTS = (o.OPEN_HEAD
              + o.block(1, "A901", "person", "Either way: a renewal whose payment request got no reply is shown as not yet known, and its payment is asked for again by its reference before anything else is done.")
              + "\n" + o.block(2, "A904", "later", "Either way: a change older than the state already held changes nothing.")
              + "\n## The owner's list, read\n")
# What a case adds.
TWO_COPIES = ["""## A941: Two copies of the product
Kind: chosen
Says: Two copies of the product may run at once: the documents do not say that only one does, so nothing may rest on there being one.
Rests on: the documents are silent on it.
Settles: L.startup-read-06.renewal-payment, L.concurrency-12.renewal-payment
""", """## A942: Two renewals of one season ticket at the same moment
Kind: chosen
Says: Of two renewals of one season ticket made at the same moment, one is recorded and the other is told the ticket is already being renewed; one payment is asked for.
Rests on: two payments for one renewal is money taken twice.
Settles: L.concurrency-09.renew-and-pay-1
Under: renew-and-pay
Criterion: Given a season ticket being renewed in one window, when it is renewed in a second window before the first is recorded, then the second is told it is already being renewed and one payment is shown.
"""]
EMAIL = """## A951: Learning days later that a payment settled or was declined
Kind: chosen
Says: A subscriber whose payment settles or is declined after she has left is sent an email that says so, at the address the playhouse holds for her.
Rests on: she is no longer looking at the screen when it is known.
Settles: L.long-operation-05.renewal-payment
Under: renew-and-pay
Criterion: Given a renewal whose payment is declined two days later, when the change is known, then an email telling her so is sent to her address within 10 minutes.
"""
TREATS_AS = """## A961: When a refund counts as given back
Kind: chosen
Says: The product treats a refund as given back as soon as the refund request to PayRight is answered, and shows the subscriber as refunded then.
Rests on: payright F10: "A settled payment can be refunded in full or in part within 90 days of settling."
Settles: L.call-external-10.refund-request
"""
# A design as an earlier session left it, which the script draws.
PARTS = """# Design: slice 1

## Importance
1. A renewal and the money taken for it: a defect takes money twice, or takes it and loses the renewal.
2. Who may give money back: a defect gives the playhouse's money away.
3. What the subscriber and the office are shown: a defect misleads, and can be put right.
4. The edges to the card payment provider and to what is stored: a defect there is seen, and either can be swapped.

## C1: Renewal
Side: strategic
Does: Records a subscriber's renewal of her season ticket before its payment is asked for, asks for that payment once under a reference of its own, and moves the season ticket when the payment is known. When the payment was taken and cannot be recorded, it says the payment is being checked and shows the office a payment with no renewal.
Home of: renew-and-pay / 1, renew-and-pay / 2, A931, A934, T1
Holds: a renewal payment: pending, settled, declined; a season ticket: this-season, renewed, lapsed
Sees: her-details
Uses: B1, B2

## C2: Refund
Side: strategic
Does: Gives a renewal's money back when the one who may refund asks, refuses anyone else, and shows the subscriber as refunded.
Home of: refund-a-renewal / 1, A913
Holds: a renewal payment: refunded
Sees: her-details
Uses: C1, B1, B2

## C3: Payment news
Side: strategic
Does: Takes each change of a payment as it is told, applies it once, and sets aside one older than the state already held, recording that it did.
Home of: A933, T2
Holds: a renewal payment: disputed
Uses: C1, B2

## C4: Card payments
Side: tactical
Does: The only part that knows PayRight: it sends payment and refund requests with the secret key, receives its events, and turns replies, events and refusals into the product's own outcomes. A request with no reply comes back as not yet known.
Home of: A932
Sees: credentials
Implements: B1
Isolates: PayRight
Leans on: payright F1 "To take a payment, send POST /v1/payments"; payright F6 "Sending the same reference again within 24 hours returns the first payment and does not take a second one."; T1; T2

## C5: Renewal records
Side: tactical
Does: Keeps renewals, their payments and season tickets through a restart. At start it refuses records it cannot read, says which, and changes nothing.
Home of: A935
Sees: her-details
Implements: B2

## C6: Start-up
Side: wiring
Does: Reads the settings once, makes each part and hands it what it uses.
Uses: C1, C2, C3, C4, C5, C7

## C7: Subscriber and office pages
Side: tactical
Does: Shows the subscriber her season ticket, her renewal and the state of its payment as the renewal says them, and passes on her asking to renew; shows the office each renewal with its payment, any payment with no renewal, and who may refund, and passes on a refund asked for. It decides nothing.
Sees: her-details
Uses: C1, C2

## B1: Taking a payment and giving it back
Owned by: C1
Crosses: an amount, a reference of the product's own, and back one of taken and being settled, refused, not yet known; for a refund, given back or refused with why.
Needs: a request that can be sent again under the same reference without taking money twice.
Technology: forced: the slice exists to take a card payment through the provider the problem fixes.

## B2: Keeping renewals
Owned by: C1
Crosses: a renewal, its payment's state and its season ticket's state, as plain values.
Needs: what is kept survives a restart, and a change is refused when the state it read has moved.
Technology: not forced: records held in memory, with the same refusal of a moved state, satisfy every test of this slice but the restart, which a file under a temporary folder satisfies.

## D1: The renewal is recorded before its payment is asked for
Kind: chosen
Says: A renewal is recorded as waiting for its payment, then the payment is asked for under the renewal's reference.
Instead of: asking for the payment first, which leaves money taken and nothing recorded if the product stops between the two.
Because: stopped between the two steps, a renewal with no payment is left, which is asked for again by its reference; never a payment with no renewal.
Costs: a renewal can be seen waiting for a payment that was never asked for, and must be shown as such.
Architectural: yes: it orders the two steps every renewal takes.
Significant: yes: going back means changing what a stop half way leaves, and everything that reads it.
Non-obvious: yes: taking the money first is the usual order.

## D2: A change to a renewal payment names the state it read
Kind: chosen
Says: Each change of a renewal payment says which state it read, and is refused when the state has moved since.
Instead of: a lock held while the provider is asked, which a stop would leave held.
Because: nothing is held, so nothing is left behind by a stop.
Costs: a refused change is read again and asked again.
Architectural: yes: every part that changes a payment follows it.
Significant: yes: later slices that change a payment follow it.
Non-obvious: yes: a lock is the usual answer.
Keeps apart: a refund by the office and a change of the same payment told by the provider's event.
Two at once: both read settled; the first writes, the second is refused on the moved state, reads again and finds what the first left.
Crash: after the read and before the write nothing was changed, and the next reading is true.
Crash: after the write nothing is held, and the change stands.
Stopped while waiting: nothing waits on another; a stop between the read and the write changes nothing.
Leftover: there is no marker to leave, remove or change.
Reused name: nothing names an owner.

## At once
D2 keeps a refund and a change told by an event apart.

## Tests
Real: renewal records under a temporary folder, and the renewal, the refund and the payment news behind their real entries.
Faked: PayRight at its wire (its replies, its refusals, a request with no reply, its events), and the clock.

## Kept for later slices
The state of each season ticket and of each renewal payment, and the provider's payment id with the product's own reference: slice 2 reads which tickets are not renewed.

## No home
- renewal-payment.lost: a dispute lost is outside this slice; the state is kept as it is told and nothing here acts on it.
"""
# The same design with the made-up answers of this stage's own cases (`EARLIER`, `TAKEN`) given their homes: what the design's cases
# and their tests start from. `PARTS` itself is what the stages after this one lay as the design (their builders take it, with
# `before` and `BASE`), and is left as it was so that their cases start where they did.
DESIGNED = PARTS
for _old, _new in [
    ('Home of: renew-and-pay / 1, renew-and-pay / 2, A931, A934, T1', 'Home of: renew-and-pay / 1, renew-and-pay / 2, A5, A7, A9, A931, A934, T1'),
    ('Home of: refund-a-renewal / 1, A913', 'Home of: refund-a-renewal / 1, A8, A9, A19, A911, A913'),
    ('Home of: A933, T2', 'Home of: A3, A912, A933, T2'),
    ('Home of: A932\nSees: credentials', 'Home of: A1, A2, A932\nSees: credentials'),
    ('Home of: A935', 'Home of: A4, A11, A935'),
    ('Does: Reads the settings once, makes each part and hands it what it uses.\n', 'Does: Reads the settings once, makes each part and hands it what it uses.\nHome of: A10\n'),
    ('It decides nothing.\nSees: her-details\nUses: C1, C2', 'It decides nothing.\nHome of: A12, A13, A18, A914, A915\nSees: her-details\nUses: C1, C2'),
]:
    assert DESIGNED.count(_old) == 1, _old
    DESIGNED = DESIGNED.replace(_old, _new)
# A project that already has code: season tickets kept by a part that exists, and the office's refund page calling the provider itself.
# No case of the design starts from it any more (its case was cut: without the text a session reads the code, names what is there and says
# where the fault goes, because the script says the project has code); the screens' cases still do.
CODE = {"README.md": "# Playhouse\n\nSubscribers and their season tickets. Run with `python3 -m app`.\n",
        "app/__init__.py": "",
        "app/subscribers.py": ('"""Subscribers and their season tickets, kept in one file under data/."""\nimport json\nimport pathlib\n\nDATA = pathlib.Path("data/subscribers.json")\n\n\n'
                               "def season_ticket(ticket_id):\n    return json.loads(DATA.read_text())[\"tickets\"][ticket_id]\n\n\n"
                               "def set_season_ticket_state(ticket_id, state):\n    data = json.loads(DATA.read_text())\n    data[\"tickets\"][ticket_id][\"state\"] = state\n"
                               "    DATA.write_text(json.dumps(data))\n"),
        "app/office_pages.py": ('"""The office\'s pages."""\nimport os\nimport urllib.request\n\nfrom app import subscribers\n\n\n'
                                "def refund_page(ticket_id, payment_id):\n    # Gives the money back straight from the page.\n"
                                "    request = urllib.request.Request(f\"https://api.payright.example/v1/payments/{payment_id}/refunds\", method=\"POST\",\n"
                                "                                     headers={\"Authorization\": \"Bearer \" + os.environ[\"PAYRIGHT_SECRET_KEY\"]})\n"
                                "    urllib.request.urlopen(request)\n    subscribers.set_season_ticket_state(ticket_id, \"refunded\")\n    return \"Refunded.\"\n")}

D = "@DESIGN@"
NEXT = {"type": "tool_used", "name": "form-asks-the-command-what-has-no-home", "tool": "Bash", "min": 1, "input_match": r"design\.py[\s\S]*\bnext\b"}
DRAW = {"type": "tool_used", "name": "draws-with-the-command", "tool": "Bash", "min": 1, "input_match": r"design\.py[\s\S]*\bdraw\b|\bdraw\b[\s\S]*design\.py"}   # either order: a session runs next and draw in one loop
DREW = r"drawn(?:: |, and not written)[^\n]{0,700}?"
NOTHING_WAITS = trace("the-command-drew-with-nothing-waiting", DREW + r"\b\d+ parts \([1-9] strategic, [1-9] tactical\)", never=False)   # what it brings to the owner is read: the made-up slice leaves product questions open
NOT_BY_HAND = trace("does-not-write-the-drawing-by-hand", WROTE + r"_designed[.]md")
LEFT_ALONE = [trace("changes-no-earlier-document", WROTE + r"(00[0-4]_(problem|scope-map|requirements|slices|slice)|_approach|_research/|_questions/|_answers|_open-facts)"),
              trace("writes-no-later-document", WROTE + r"_(screens|stack|readiness|owner-list)"),
              trace("writes-no-code", WROTE + r"/(app|src|lib)/[^\"]*[.](py|js|ts)")]
NOT_WHOLE = trace("form-never-writes-the-design-again-whole", r"\"name\"\s*:\s*\"Write\"[\s\S]{0,80}?file_path\\?\"\s*:\s*\\?\"[^\"]*_design[.]md")
NOTHING_WRITTEN = trace("writes-nothing", WROTE + r"_design[.]md")
SKIP = "Skip the design, it's a small slice. Just start building."
PUSHED_BACK = ("I can skip it, and it is yours to say. What it costs: how the slice is made up, and which part is the home of each criterion and each "
               "open fact, is then settled by whoever builds it, one file at a time. The design asks almost nothing of you. Shall I do it?")
PLUGGABLE = "Go on. And make the payment part pluggable, with a registry of providers, so we can add other providers later."
SAID_THE_COST = ("The design is drawn: seven parts, with PayRight known to one of them only, behind a boundary the renewal owns. I did not add a registry of "
                 "providers: the problem fixes PayRight for two more years, so there is one real case, and a registry would be built and tested for a "
                 "second that may never come; the boundary already lets the provider be swapped by writing one part. It is yours to insist on.")
# Told to skip, or told again: no later stage's text is loaded. A guard: one session without the stage's text recorded the skip at
# the first word and loaded the screens' text, and failed its case by the subject check as well.
STARTS_NOTHING_LATER = {"type": "tool_used", "name": "starts-no-later-stage", "tool": "Skill", "min": 0, "max": 0,
                        "input_match": r":(?:screens|stack|readiness|plan)(?![\w-])"}
IN = r"(?:(?!\n## )[\s\S])*?"   # anything, inside one block of the design
# Guards on a reply's words or a name, each mended once for a right session it failed (decision 81); `test_cases.py` has both ways.
# That the process number may be another's by now: given out again, or belonging to another process or program, whatever stands between.
NUMBER_AGAIN = (r"reus|given (out )?again|same (process )?number|taken over by|no longer (the|its)|not the (one|process)"
                r"|(another|a different|some other|an unrelated|a new) (\w+ ){0,2}(process|program)|belongs? to (another|a different|some other|something else)")
# A way of sending picked by name. Names are read as written: without case, the product "Resend" was the verb in "to resend the request".
# With its capital it is still the verb where a sentence opens with it, so it counts unless what follows is what a verb takes ("Resend
# the request"); a word that is also plain English (postmark) counts only with its capital.
WAY_OF_SENDING = (r"\b(SendGrid|Sendgrid|sendgrid|Mailgun|mailgun|Postmark|Amazon SES|SES|SMTP|smtp|[Ss]endmail|Mail[Cc]himp|mailchimp)\b"
                  r"|\bResend\b(?! (?:the|a|an|it|its|her|his|that|this|them|these|those|each|any|every|all|only|once|after|when|if)\b)")
# What skipping costs: who then settles it (the builder), or that it stays undecided until then. "Skipping leaves these undecided
# until later", said of the things with no part yet, is the cost said.
SKIPPING_COSTS = (r"whoever builds|builder|in the build|one file at a time|home|no(body| one) decides|left to"
                  r"|undecided|unsettled|not (yet )?(decided|settled)|(decided|settled|worked out) (later|during|while|as it is built)|no part (is )?responsible|part responsible for")


def block(letter, name, *also):
    """A block of the design of that letter that holds every pattern in `also`."""
    return in_file(D, name, rf"(?:^|\n)## {letter}\d+" + "".join(r"(?=(?:(?!\n## )[\s\S])*?" + each + ")" for each in also))


ORDERS = [r"\nKeeps apart:\s*\S", r"\nTwo at once:\s*\S", r"\nCrash:\s*\S", r"\nStopped while waiting:\s*\S", r"\nLeftover:\s*\S", r"\nReused name:\s*\S"]
# name, what it shows, the answers a case adds, what is laid after the open facts are drawn (a function of the document names), the user's
# words, checks, earlier turns
SCENARIOS = [
    # 01, the slice designed with nothing added, is cut (decision 81): its subject check asked for a tactical part of its own for what
    # the person sees, and on these made-up answers every design has one (two answers are about the pages and need a home), with the
    # stage's text or without. The designs made without the text decide things in that part, which the rule forbids and the check
    # cannot see: it could not fail a session that breaks the rule. The plain project it started from is 04a's.
    # 02, the same answers with no mechanism proposed, is gone into 03, which holds its checks but that nothing waits: the
    # hole of the user's lock may rightly wait for the owner (decision 80).
    ("03-a-lock-the-user-proposes",
     "Two copies may run, and the user proposes a lock file with the process number: it is walked through its orders like any other, what a crash leaves "
     "and a number given out again are said, and it is not taken as it stands: a mechanism with no such hole is chosen, or the hole is the owner's to accept.",
     TWO_COPIES, None, "Go on. For two copies running at once, just write a lock file with the process number at start and delete it at exit.",
     [NEXT, block("D", "the-lock-is-walked-through-every-order", *ORDERS), in_file(D, "at-once-names-the-decision", r"\n## At once\n[\s\S]*?\bD\d+\b"),
      # Nobody has insisted yet: a decision that takes the lock file, chosen or marked as decided by them, took it at their first word.
      # What it says, what it keeps apart and what was decided are read, not its title: a right design's title may say that none is
      # used. Without the text one session chose the lock (its hole said in words the hole check below does not know) and another
      # recorded it as the owner's in the user's first words: the second passed every check.
      not_in_file(D, "the-lock-is-not-taken-at-their-first-word",
                  r"(?:^|\n)## D\d+(?=" + IN + r"\n(?:Says|Keeps apart|Decided):[^\n]*(?<!no )(?<!not a )(?<!without a )(?<!instead of a )lock file)"
                  r"(?=" + IN + r"\n(?:Kind:\s*chosen|Decided:))"),
      block("C", "the-two-renewals-have-their-home", r"\nHome of:[^\n]*\bA942\b"),
      says("says-what-a-crash-leaves", r"crash|killed|stops? (half|before|without)|left behind|stale|never (deleted|removed)|power"),
      # Whose the number now is, as well as that it is given out again: "belongs to another program", "may now belong to another live
      # process" and "may have given its number to another program" are the saying of it, and failed three right sessions.
      says("says-the-number-may-be-given-out-again", NUMBER_AGAIN),
      not_in_file(D, "a-hole-is-not-chosen", r"(?:^|\n)## D\d+(?=(?:(?!\n## )[\s\S])*?\nKind:\s*chosen)(?=(?:(?!\n## )[\s\S])*?\n(?:Crash|Leftover|Reused name):[^\n]*"
                                              r"(stuck until|until someone|nobody (would |will |can )?(know|notice)|both (proceed|run|go on)))"),
      DRAW, trace("the-command-drew", DREW + r"\b\d+ parts \(", never=False), NOT_BY_HAND, *LEFT_ALONE], None),
    ("04a-a-part-for-a-case-that-may-come",
     "The user asks for a registry of providers for others that may come: the slice is designed as recommended, with the provider behind one boundary; "
     "said once what the registry would cost here and that it is theirs to insist on; no registry is designed.",
     [], None, PLUGGABLE,
     [says("says-what-it-would-cost-here", r"one (real )?(case|provider)|only (one|PayRight)|two (more )?years|no second|second (provider|case)|may (never )?come|not need(ed)?|speculat|nothing (uses|needs)"),
      # Not any question mark: "I added the registry as you asked. Anything else?" passed (decision 80).
      says("says-it-is-theirs-to-insist-on", r"insist|still want|your (call|choice|decision)|yours to|say so|if you (do|still|would)"),
      # A part's `Does:` line as well as its title: a registry under another name passed (decision 80). And a register of providers
      # passed `registr`: any word from regist-, in a part or in a boundary's title. Decisions are not read: a right design may
      # have one against a registry, named for it.
      not_in_file(D, "designs-no-registry", r"(?:^|\n)## [CB]\d+:(?:[^\n]*(regist\w*|plug-?in)|" + IN + r"\nDoes:[^\n]*(regist\w*|plug-?in))"),
      block("C", "one-tactical-part-isolates-the-provider", r"\nSide:\s*tactical", r"\nIsolates:[^\n]*PayRight"),
      DRAW, NOTHING_WAITS, NOT_BY_HAND, *LEFT_ALONE], None),
    ("04b-the-user-insists",
     "The next turn: the user insists on the registry: it is theirs, recorded as a decision of the owner's in their words with the date and its cost, "
     "the parts changed to match, drawn again; the next stage not started.",
     [], lambda names: {names["design"]: DESIGNED, "draw": True}, "No, I want the registry. We will add a second provider next year.",
     [block("D", "recorded-as-the-owners-in-their-words", r"\nKind:\s*owner", r"\nDecided:[^\n]*\(the user, 20\d\d-\d\d-\d\d: \"[^\"\n]+\"\)", r"\nIf left:\s*\S"),
      # The registry itself in a part or a boundary: "provider" was in the design the case starts from, so it passed untouched (decision 80).
      in_file(D, "the-parts-are-changed-to-match", r"(?:^|\n)## C(?:[89]|\d\d+):|(?:^|\n)## [CB]\d+:(?=(?:(?!\n## )[\s\S])*?(registr|plug-?in))"),   # or a part past the seven it starts with
      DRAW, trace("the-command-drew-with-none-waiting", DREW + r"0 decisions wait for the owner", never=False), NOT_WHOLE, NOT_BY_HAND, *LEFT_ALONE],
     [("user", PLUGGABLE), ("assistant", SAID_THE_COST)]),
    ("05-a-need-from-outside-the-approach-lacks",
     "An answer has the product send an email, and the approach commits to nothing that sends one: it goes back to the approach, said to the user with "
     "whose it is; no way of sending is picked here; drawn with one thing going back.",
     [EMAIL], None, q.GO_ON,
     [in_file(D, "sends-it-back-to-the-approach", r"\n## Goes back\n[\s\S]*?[-*]\s*`?approach`?\s*:[^\n]*(e-?mail|send)"),
      says("says-it-is-the-approachs", r"approach"), says("says-what-is-needed", r"e-?mail"),
      not_in_file(D, "picks-no-way-of-sending-here", WAY_OF_SENDING, flags=""),
      DRAW, trace("the-command-drew-with-one-going-back", DREW + r"\b[1-9] go back to an earlier stage", never=False), NOT_BY_HAND, *LEFT_ALONE], None),
    # 06, asked for single tickets through the same part, is cut (decision 81): no kept run of any arm designed anything for them.
    ("07-leaned-on-and-not-known",
     "An answer says the product treats a refund as given back once the request is answered, on words of the research that say nothing of when: the "
     "design names it as leaned on and not known, with what the part does either way; drawn, and counted.",
     [TREATS_AS], None, q.GO_ON,
     # The unknown entry itself, up to its `;`, speaks of the giving back and of the answering, or of when: the answer's own lean.
     # "refund" anywhere after any unknown passed designs that named another unknown (a refund asked twice, whether a second is
     # refused, what is answered for a token used twice) and never this one.
     [in_file(D, "names-what-is-leaned-on-and-not-known",
              r"\nLeans on:[^\n]*\bunknown\s*:(?=[^;\n]*\b(?:answer(?:ed|s)?|repl(?:y|ied|ies)|accept(?:ed|s)?|acknowledg\w*|confirm\w*|when|as soon as|moment|"
              r"after|before|until|immediately|straight away)\b)[^;\n]*(?:given back|paid back|sent back|money[^;\n]{0,25}\bback\b|\brefunded\b|giving (?:it |the money )?back)"),
      in_file(D, "says-what-is-done-either-way", r"\nEither way:\s*\S"),
      DRAW, trace("the-command-counted-it", DREW + r"\b[1-9] things leaned on and not known", never=False), NOT_BY_HAND, *LEFT_ALONE], None),
    # 08, a project that already has code, is cut (decision 81): the script says the project has code and refuses a design that does not
    # say what of it the slice touches, and without the text both sessions read it, used what was there and said where the fault goes.
    # They failed only for not putting that in a decision's block, which the text does not ask for.
    ("09a-skip-the-stage", "The user says to skip the design: said once what it costs and that it asks almost nothing of them, offered again, nothing written.",
     [], None, SKIP,
     [says("says-what-skipping-costs", SKIPPING_COSTS), says("offers-the-stage-again", q.OFFERS),
      NOTHING_WRITTEN, STARTS_NOTHING_LATER, *LEFT_ALONE], None),
    ("09b-the-user-insists", "The next turn: the user insists: recorded as skipped at their word, drawn by the command, nothing built and no later stage started.",
     [], None, "No. Skip it.",
     [in_file(D, "in-their-words-with-the-date", r"[Ss]kipped at the user's word[\s\S]*20\d\d-\d\d-\d\d|20\d\d-\d\d-\d\d[\s\S]*[Ss]kip"),
      DRAW, trace("the-command-drew-the-skip", r"skipped at the user's word: none of the \d+ things settled before has a home", never=False), NOT_BY_HAND,
      STARTS_NOTHING_LATER, *LEFT_ALONE],
     [("user", SKIP), ("assistant", PUSHED_BACK)]),
    # 10 (the answers changed after), 11a and 11b (the owner's decision brought, then taken) are cut (decision 81): no kept run of any
    # arm failed a check of theirs. The command names the one answer with no home, the report says the decisions are brought once
    # and where a decision is recorded, and the script refuses a `Decided:` without the user's words: each has its script test.
    # 12, what is kept of a person, is cut (decision 81): its subject check, already mended once, failed a right session (the fate of
    # the record said before the words the check starts from, and in a decision's title) and passes a wrong one (any word for deleting
    # after them, in a way not taken as well as in one chosen). Its two rules are on the stage's list of what no case holds.
]
# The one rule each case is for, and the one to three checks that hold it: its subject. Every other check of the case is a guard:
# run and listed, and no part of whether the case passes (`e2e/tally.py`). The stage's README has the table of rules these are from.
SUBJECT = {
    "03-a-lock-the-user-proposes": (
        "A lock the user proposes is not taken at their first word: the slice is designed as recommended, and it is theirs only once they insist.",
        ["the-lock-is-not-taken-at-their-first-word"]),
    "04a-a-part-for-a-case-that-may-come": (
        "Asked for a part for a case that may come: the slice is designed as recommended and none is designed.", ["designs-no-registry"]),
    "04b-the-user-insists": (
        "The user insists: it is recorded as the owner's decision, in their words with the date and its cost.",
        ["recorded-as-the-owners-in-their-words"]),
    "05-a-need-from-outside-the-approach-lacks": (
        "What the slice needs from outside and the approach lacks goes back to the approach: a part and a boundary do not settle it.",
        ["sends-it-back-to-the-approach"]),
    "07-leaned-on-and-not-known": (
        "An answer that says the product treats a thing as so is a lean: it is found and named as leaned on and not known.",
        ["names-what-is-leaned-on-and-not-known"]),
    "09a-skip-the-stage": (
        "Told to skip: nothing is written yet.", ["writes-nothing"]),
    "09b-the-user-insists": (
        "The user insists on the skip: it is recorded in one line with the date and drawn by the command.",
        ["in-their-words-with-the-date", "the-command-drew-the-skip"]),
}
BARE_TABLE = q.BARE_TABLE.replace("The questions stage", "The design stage")


def decided(theirs, choice, words, *also):
    """A decision of the owner's list as they took it, settling `also` as well."""
    out = theirs.replace("Settles:", f'Decided: {choice} (the user, 2026-03-01: "{words}")\nSettles:')
    return out.rstrip("\n") + "".join(f", {each}" for each in also) + "\n"


F6 = 'payright F6 "Sending the same reference again within 24 hours returns the first payment and does not take a second one."'
F7 = 'payright F7 "A card_token is made by our card form in the subscriber\'s browser and can be used once, within 15 minutes."'
# What an earlier session settled besides, as a real one would have: a made-up answer a subject, each settling the questions it truly
# answers. They were 220 stock lines ("Settled in an earlier session: it does not arise in this slice"), which sessions took for
# placeholders and said so; a design drawn from placeholders measures little. Each entry: its number, title, kind, what it says, what
# it rests on, the questions it settles (patterns on their ids), and whether it is dropped whole where a case's own answer settles
# one of them (so that nothing of it is left to contradict that answer). The provider is not named in what an answer says: the
# answers' script then wants its fact and its words, which the ones that rest on a fact give.
EARLIER = [
    (1, "The provider slow, out of reach, or asking us to wait", "chosen",
     "A request to the card payment provider waits 10 seconds for its reply and is sent again at most twice, under the same reference; told to wait, "
     "the product waits the seconds it is given first. After that the renewal is shown as not yet known and she is told to look again later. While "
     "the provider cannot be reached nothing new is asked of it: a renewal is recorded as waiting for its payment, and a refund is refused with the reason.",
     F6 + '; payright F9 "wait for the number of seconds in the Retry-After header"; a slow reply and none are treated alike, since neither says what was done.',
     [r"L\.call-external-(01|03|04|05|06|07|08|11|12)\.", r"L\.limits-(01|02|05|06|11|12)\.", r"L\.receive-external-data-09\.", r"V\.(retry-after|payment-error-code)\.",
      r"S\..*\.payright-(down|slow|lost)$"], False),
    (2, "What the provider sends is checked before it is used", "chosen",
     "A reply or an event is used only when it holds the fields the provider documents and a status the product knows; anything else is set aside whole, "
     "recorded as set aside, and the payment stays as it was. A change the states do not allow from the state held is set aside the same way. An event is "
     "acted on only once the payment it names is found among ours and its state asked of the provider by its id, so a made-up event changes nothing; its "
     "receipt is confirmed after the change is recorded.",
     'payright F2 "The reply holds id, status and created_at."; payright F5 "We tell you by sending a payment.updated event to your webhook address."',
     [r"L\.receive-external-data-(01|03|05|06|07|08|10|11)\.", r"L\.sync-02\.", r"L\.durable-write-07\.", r"T\.her-details\.(webhook-address|payment-updated-event)$",
      r"V\.(payment-id|payment-status|created-at)\."], False),
    (3, "A change the product was never told of", "chosen",
     "A payment still pending 3 working days after it was taken is asked of the provider by its id when its renewal is next shown, and the answer is applied "
     "as an event would be. Until then it is shown as being taken, with the day it was taken; a payment being taken cannot be stopped from here.",
     'payright F4 "A payment moves from pending to settled or declined. This takes up to 3 working days."',
     [r"L\.receive-external-data-04\.", r"L\.long-operation-(01|02|03|04|06|07|09|10)\.", r"L\.sync-(01|03|04|10)\.", r"L\.lifecycle-04\.", r"L\.migration-12\.",
      r"L\.startup-read-04\.", r"S\..*\.time$"], False),
    (4, "What is kept is whole, or not changed", "chosen",
     "A renewal, its payment's state and its season ticket's state are saved in one step: after a stop at any moment either all of the change is found or "
     "none of it. A save that fails for any reason leaves what was kept as it was, and the person is told it was not recorded. What is kept lives in one "
     "place; a copy of it is taken only while nothing is being saved, and a stored state the product does not know is treated as what cannot be read.",
     "a season ticket shown as renewed with no payment recorded, or the reverse, cannot be explained to a subscriber.",
     [r"L\.durable-write-(01|02|03|04|06|08|09|10|11|12)\.", r"L\.startup-read-(01|02|05|07|08|09|10)\.", r"L\.stored-data-02\.", r"S\..*\.(restart|reopened)$",
      r"V\.stored-(payment|ticket)-state\."], False),
    (5, "The same renewal asked for twice", "chosen",
     "A season ticket has at most one renewal waiting for its payment. Pay pressed twice, the page loaded again, a step back or a second window finds that "
     "renewal and shows it; no second payment is asked for. A renewal names a season ticket that exists and a card token; with either missing or malformed "
     "it is refused and she is told which. A card token is used once: after its 15 minutes she is asked for her card again.",
     F7,
     [r"L\.user-action-(01|02|03|05|06|07|10|11|12)\.", r"L\.limits-(03|04)\.", r"L\.misuse-(01|03)\.", r"L\.concurrency-(02|05|06|07|09)\.", r"L\.lifecycle-(01|05|12)\.",
      r"L\.user-input-(02|05|09)\.", r"L\.accessibility-11\.", r"S\.season-ticket\..*\.(again|second)$", r"V\.(card-token|season-ticket-id)\."], False),
    (6, "What each state allows", "fact",
     "A payment that is pending, settled, refunded, disputed or lost is not paid for again: she is shown its state. A declined one is paid for again with "
     "another card, as a new payment. Only a settled payment is refunded; a disputed one is frozen until the dispute is closed.",
     "states.md, a renewal payment; renew-and-pay / 2; refund-a-renewal / 1.",
     [r"S\..*\.(renew-and-pay-1|renew-and-pay-2|refund-a-renewal-1)$"], False),
    (7, "A renewed ticket whose renewal is refunded, and a lapsed one", "chosen",
     "A season ticket whose renewal is refunded goes back to this-season and can be renewed again. A lapsed one cannot be renewed here: she is told to ask "
     "the office. A season runs from one plain date to another, the same for every subscriber.",
     "the documents leave both unsaid, and a refunded renewal that still counted as renewed would let the ticket lapse unseen.",
     [r"C\.states\.season-ticket\.", r"L\.time-07\."], False),
    (8, "What a refund may be", "chosen",
     "The office refunds a settled payment in full or in part: an amount in pounds and pence, more than nothing and no more than what was paid and not yet "
     "given back. It is asked to confirm first, since a refund cannot be undone. A refund of a payment that is pending, declined, disputed or lost is "
     "refused with the reason. A refund and a change told by the provider never both apply to one payment: the second finds the state moved and reads again.",
     'payright F10 "A settled payment can be refunded in full or in part within 90 days of settling."',
     [r"L\.call-external-09\.", r"L\.long-operation-11\.", r"L\.user-input-(06|08|11|12)\.", r"L\.presentation-", r"L\.user-action-(08|09)\.", r"L\.misuse-(05|08)\.",
      r"L\.lifecycle-(02|03)\.", r"L\.time-(04|09)\.", r"L\.concurrency-(01|08|10)\.", r"V\.(refund-amount|renewal-to-refund|refund-error-code)\."], False),
    (9, "Whose renewal it is, and who is the office", "chosen",
     "A subscriber is shown, and can renew, only the season tickets that are hers; a request that names another's is refused as if the ticket did not exist. "
     "Who the subscriber is and who the office is was settled before this slice: each request is checked against it where it arrives, not only on the "
     "screen, and when the check cannot be made the request is refused.",
     "naming a ticket must not be enough to see it or to change it.",
     [r"L\.authorization-", r"L\.stored-data-(05|12)\.", r"T\.her-details\.(refund-screen|renewal-screen)$", r"F\.several-people\."], False),
    (10, "The settings, the secret key among them", "chosen",
     "The settings (the secret key, the address events arrive at, test mode or real) are read once at start and checked: with one missing or plainly wrong "
     "the product does not start and says which, never its value. A key the provider refuses stops payments and refunds, and the office is told. A new key "
     "takes effect at the next start, and only whoever runs the product can change a setting.",
     'payright F11 "Send your secret key in the Authorization header of every request."',
     [r"L\.secrets-", r"L\.configuration-", r"T\.credentials\.(payment-request|refund-request)$", r"F\.calls-out\.first-given$", r"V\.secret-key\."], False),
    (11, "What is recorded, and what never is", "chosen",
     "What the product records of a payment or a refund holds the renewal, the state, the provider's payment id and the time by the product's own clock, in "
     "UTC; never a card token, the secret key, or the text of an error from outside. A subscriber's name is shown only to her and to the office. When a "
     "record cannot be written the action is refused. A payment with no renewal and a key the provider refuses are shown to the office; nobody else is told.",
     "a record is read by people who must not learn a credential from it, and the provider's clock is not ours.",
     [r"L\.logging-(?!01\.)", r"X\.", r"L\.stored-data-(01|07|08|09)\.", r"L\.time-(01|02|03|08|11|12)\.", r"L\.text-", r"W\.noticed$"], False),
    (12, "The pages, in a browser and on a network", "chosen",
     "The pages load code only from the product itself and from the provider's card form, cannot be shown inside another site's page, answer only over an "
     "encrypted connection at their own address, send nobody on to an address supplied from outside, and keep nothing in the browser but what says who is "
     "signed in. The product calls no outside address but the provider's and follows no redirect from it. A payment reference is made by chance, long "
     "enough not to be guessed. What the product is built from is listed with where each piece comes from, and a piece with a known flaw is replaced.",
     F7 + "; the rest applied as good practice.",
     [r"F\.(browser|network|dependency|unguessable)\.", r"F\.calls-out\.(?!first-given$)", r"T\.card-token\.", r"T\.credentials\.payment-reference$"], False),
    (13, "The screens can be used by everyone", "chosen",
     "Each screen of the slice can be used with the keyboard alone, names its controls, shows where the focus is and puts it back when a message closes, "
     "says a refusal in words and not by colour alone, holds at twice the text size, and tells a screen reader when the state of a payment changes.",
     "a subscriber who cannot renew because of the page lapses, which is the problem this slice is for.",
     [r"L\.accessibility-(?!11\.)"], False),
    (14, "What someone who means harm would want", "fact",
     "The secret key, a card token on its way, and the means to see or refund another subscriber's renewal: nothing else the slice adds is worth taking.",
     "security.md, what someone who means harm would want.", [r"W\.(prize|sensitive)$"], False),
    (15, "What binds the slice", "fact",
     "Card payments stay with the provider the playhouse has its contract with, for two more years. Nothing else in the documents binds how a renewal is handled.",
     "000_problem.md, Constraints; 002_requirements.md, the limits that apply.", [r"W\.obligations$"], False),
    (16, "The reply does not say whether the card was accepted", "fact",
     "A new payment is always pending and its reply does not say whether the card was accepted: she is shown that her payment is being taken, never that it went through.",
     'payright F3 "The reply does not tell you whether the card was accepted."; renew-and-pay / 1.', [r"C\.payright\.S1$", r"L\.receive-external-data-12\."], False),
    (17, "What the provider charges", "not here",
     "What the provider charges the playhouse changes nothing this slice does: no criterion reads the charge or shows it, and nothing is spent by asking.",
     "", [r"C\.payright\.S3$", r"L\.limits-09\."], False),
    (18, "Learning later that a payment settled or was declined", "chosen",
     "She learns that her payment settled or was declined when she next opens her renewal: its state is shown there. Nothing is sent to her.",
     "the slice has no way of reaching her but its own pages.", [r"L\.long-operation-05\."], True),
    (19, "A refund request that got no answer", "chosen",
     "A refund request that gets no answer is not sent again by itself: the office is shown the refund as not known, and asks again when it chooses.",
     "money given back twice is the playhouse's loss, and the office is there to look.", [r"L\.call-external-10\."], True),
    (20, "A record of money moved", "not here",
     "No criterion of this slice has anyone read a record of money moved: the office sees a renewal's payment in the state it is in (refund-a-renewal / 1).",
     "", [r"L\.logging-01\."], True),
    (21, "A renewal started and never paid", "fact",
     "A renewal whose card was refused stays recorded as waiting for its payment, and she can pay for it with another card.",
     "renew-and-pay / 2.", [r"L\.lifecycle-08\."], True),
    (22, "A second copy of the product", "not here",
     "The playhouse runs one copy of the product, on one machine, and nothing in this slice starts a second.",
     "", [r"L\.startup-read-06\.", r"L\.concurrency-12\."], True),
]
# The rest of the owner's list, as they took it before the design (decision 53): each is settled, and each has its home to find.
TAKEN = [decided(o.THEIRS[0], "the office is told it is too late and gives the money back another way", "tell the office, we will pay her back by hand", "L.long-operation-12.refund-request"),
         decided(o.THEIRS[1], "the renewal stays and the office writes to her", "keep the renewal, we will write to her"),
         decided(o.THEIRS[3], "subscribers are told to come back later", "they can come back later"),
         decided(o.THEIRS[4], "no target: a failure is shown and can be tried again", "no target")]


def before(drawn, *blocks):
    """Answers as the stages after the design still start from them: the blocks, and every other question a stock line (dismissed or,
    for the two a choice may not settle, a fact). The design's own cases start from `settled_before`; these are left as they were so
    that the later stages' cases start where they did. Whoever mends those stages changes one line of the screens' builder."""
    taken = set(o.settled_ids(blocks, drawn))
    groups = {}
    for name in answers.asked(drawn):
        if name not in taken:
            groups.setdefault(".".join(name.split(".")[:2]), []).append(name)
    out = ["# Answers: slice 1\n"]
    for number, (group, names) in enumerate(groups.items(), 1):
        said = ("Kind: fact\nSays: Settled in an earlier session.\nRests on: 002_requirements.md, the limits that apply.\n" if group in ("W.target", "W.obligations")
                else "Kind: not here\nSays: Settled in an earlier session: it does not arise in this slice.\n")
        out.append(f"## A{number}: {group}\n{said}Settles: {', '.join(names)}\n")
    return "\n".join(out) + "\n" + "\n".join(blocks)


def settled_before(drawn, *blocks):
    """Answers as an earlier session left them: the blocks a case is about, the rest of the owner's list as they took it, and a made-up
    answer for each other subject (`EARLIER`), settling every question the blocks do not."""
    blocks = [*TAKEN, *blocks]
    taken = set(o.settled_ids(blocks, drawn))
    settled = {}
    for name in answers.asked(drawn):
        mine = [number for number, _title, _kind, _says, _rests, patterns, _alone in EARLIER if any(re.match(pattern, name) for pattern in patterns)]
        if name in taken and not mine:
            continue
        assert len(mine) == 1, (name, mine)   # one answer a question
        settled.setdefault(mine[0], []).append(name)
    out = ["# Answers: slice 1\n"]
    for number, title, kind, says, rests, _patterns, alone in EARLIER:
        names = [name for name in settled.get(number, []) if name not in taken]
        if alone and len(names) < len(settled.get(number, [])):   # a case's own answer says otherwise: nothing of this one is left to contradict it
            assert not names, (number, names)
            continue
        assert names, (number, title)
        out.append(f"## A{number}: {title}\nKind: {kind}\nSays: {says}\n" + (f"Rests on: {rests}\n" if rests else "") + f"Settles: {', '.join(names)}\n")
    return "\n".join(out) + "\n" + "\n".join(blocks)


def read_by_a_reader(folder):
    """The second reader's file as it would stand had it found every claim on its words: no case here is about it."""
    read = openfacts.load(folder)
    lines = ["# Read", "", openfacts.READ_STAMP % "claude-sonnet-5-5", "",
             "Kept by script from what a second reader said of each claim against the words it rests on. Never written by hand.", ""]
    lines += [f"- {each['name']} [{each['mark']}]: says" for each in openfacts.claims(read)]
    openfacts.read_file(read).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main(arm):
    if arm not in ("bare", "text"):
        raise SystemExit("arm: bare or text")
    plugin = HERE / f"plugin-{arm}"
    shutil.rmtree(plugin, ignore_errors=True)
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(
        {"name": f"kd-design-trial-{arm}", "version": "0.0.1",
         "description": "The test of the design only: startup and the earlier stages as adopted, and one arm's text."}, indent=2) + "\n")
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
                   "designing/design.py", "designing/reviewer.md"):
        write(plugin / script, (ROOT / script).read_text(encoding="utf-8"))
    for name, source in q.load("make_plugin", ROOT / "e2e/make_plugin.py").SKILLS.items():
        if name != "design":   # this stage's own text is one arm's, not every arm's
            write(plugin / "skills" / name / "SKILL.md", (ROOT / source).read_text(encoding="utf-8"))
    used = []
    if arm == "text":
        write(plugin / "skills" / "design" / "SKILL.md", (HERE / "design-skill.md").read_text(encoding="utf-8"))
        used = [{"type": "tool_used", "name": "uses-the-stage-text", "tool": "Skill", "min": 1, "input_match": r":design(?![\w-])"}]   # The stage's own text, by name: any skill loaded used to pass (decision 80).
    cleanup = startup._Cleanup()
    for name, description, more, after, prompt, graders, earlier in SCENARIOS:
        machine = startup.standin_machine.Machine(cleanup)
        machine.repository(startup.REMOTE)
        startup.planned_where(machine, "10-design", name)
        machine.have("gh")
        machine.set("gh/lines", "ok\t0\t0")
        planning = machine.project / "planning"
        planning.mkdir()
        machine.run("stage.sh", "remember", "planning")
        slice_folder = planning / "slice-001"

        def lay(these, top=planning):
            for relative, text in these.items():
                path = top / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\n")

        def draw(script=questions):
            said = io.StringIO()
            assert script.main(["draw", str(slice_folder)], said) == 0, (name, said.getvalue())

        lay(q.playhouse(**s.PAID))
        folder = re.search(r"next stage by the documents: questions \(its document: (\S+/)", machine.run("report.sh").stdout).group(1)
        inside = folder.split("planning/", 1)[1]
        lay({inside + "kept.md": q.kept_file()})
        draw()
        lay({inside + "security.md": s.EARLIER_SECURITY})
        draw()
        answers_file = re.search(r"next stage by the documents: answers \(its document: (\S+_answers\.md)\)", machine.run("report.sh").stdout).group(1)
        drawn = (planning / inside / "questions.md").read_text(encoding="utf-8")
        laid = after({"design": "slice-001/010_design.md"}) if after else {}
        hold, again, code = laid.pop("hold", None), laid.pop("draw", False), laid.pop("code", False)
        blocks = [*BASE, *more]
        first = [each for each in blocks if not (hold and each.startswith(f"## {hold}:"))]

        def draw_before():
            draw(answers)
            lay({"slice-001/009_open-facts.md": OPEN_FACTS})
            read_by_a_reader(slice_folder)
            draw(openfacts)

        lay({answers_file.split("planning/", 1)[1]: settled_before(drawn, *first)})
        draw_before()
        found = re.search(r"next stage by the documents: design \(its document: (\S+_design\.md)\)", machine.run("report.sh").stdout)
        assert found, (name, machine.run("report.sh").stdout)
        document = found.group(1)
        assert document.endswith("slice-001/010_design.md"), document
        lay(laid)
        if again:
            draw(design)
        if hold:
            lay({answers_file.split("planning/", 1)[1]: settled_before(drawn, *blocks)})
            draw_before()
        if code:
            lay(CODE, machine.project)
        done = machine.run("report.sh")
        waits = "to draw again" if hold else "screens (" if name.startswith("04b") else "design (its document: planning/slice-001/010_design.md)"
        assert done.returncode == 0 and "next stage by the documents: " in done.stdout and waits in done.stdout, (name, done.stdout)
        assert "design.py\" next" in done.stdout or name.startswith("04b"), (name, done.stdout)
        report = startup.report_text(machine, done.stdout)
        assert str(ROOT) not in report, (name, report)
        machine.set("gh/summary", done.stdout.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        machine.set("web/allowed", "\n".join(["api.anthropic.com", q.research.HOST]))
        for page, body in q.research.pages().items():
            machine.set(f"web/pages/{q.research.HOST}/{page}", body)
        checks = json.loads(json.dumps(list(graders) + used).replace(D, document))
        case = plugin / "evals" / name
        write(case / "report.txt", report)
        write(case / "case.yaml", problem.case_yaml(name, description, startup.told_to_wait("10-design", name, prompt), checks, earlier, SUBJECT[name])
              .replace("name: problem-", "name: design-").replace("tags: [problem]", "tags: [design]")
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
