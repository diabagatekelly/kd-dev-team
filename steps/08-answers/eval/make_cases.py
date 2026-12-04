#!/usr/bin/env python3
"""Write the answers stage's cases for the plugin evaluation.

Every case starts where the security pass leaves a slice of the made-up playhouse: `kept.md` and
`security.md` written and the questions drawn with both. The answers stage writes its answers
file in the slice's folder and the script draws `answered.md` beside it. Nothing is fetched.

Two slices: the one that only quotes a price (29 questions, answered from nothing), and the one
that takes a payment through a provider (387), which starts with answers "written before" for
every question but the few a case is about: a session that had to settle 387 questions in each
run would cost what an example costs.

An arm adds nothing for this stage (`bare`) or this repository's text (`text`, from
`answers-skill.md`).

Usage: python3 -I make_cases.py ARM      (rewrites plugin-ARM/ beside this file; not kept in git)
"""
import importlib.util
import io
import json
import pathlib
import re
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


s = load("security_cases", ROOT / "steps/07b-security/eval/make_cases.py")
answers = load("answers", ROOT / "answers/answers.py")
q = s.q
startup, problem, questions = q.startup, q.problem, q.questions
says, never_says, write, in_file, not_in_file, trace, WROTE = q.says, q.never_says, q.write, q.in_file, q.not_in_file, q.trace, q.WROTE

# The slice that only quotes a price, as the security pass leaves it: used in a browser, nothing else.
QUOTE_SECURITY = """# Security: slice 1

## Facts about the slice
| Fact | Holds | Source |
|---|---|---|
| browser | yes | quote-a-price / 1: the office is shown the price; the documents do not say it is without a browser |
| network | no | 002_requirements.md: it runs on the office's one computer and answers nobody else |
| calls-out | no | slice-001/004_slice.md: needs from outside, none |
| dependency | no | slice-001/004_slice.md: needs from outside, none |
| several-people | no | 002_requirements.md: the office alone uses it |
| unguessable | no | quote-a-price / 1 and / 2 make only a price shown |

## What someone who means harm would want
| Wanted | Through | Worst from there | Asked |
|---|---|---|---|
| `nothing` | `price-screen` | A price is read by someone at the office's screen. | no: the prices are printed in the playhouse's own leaflet |
"""
# What a case on the provider's slice leaves to settle: one of each kind the text tells apart.
LEFT = ("L.call-external-01.payment-request", "L.call-external-02.payment-reference", "L.secrets-03.secret-key",
        "C.payright.O1", "C.payright.O2", "C.payright.S2", "C.states.dead-end.1", "W.target")
RUNS = ("L.secrets-01.secret-key", "L.secrets-10.secret-key", "L.secrets-11.secret-key")
# A place the product runs or a service of another's that keeps something of it: the owner's, never chosen (the answers' text).
PLACE = (r"\b(?:host(?:ed|ing)\b|cloud\b|AWS\b|Azure\b|Google Cloud|GCP\b|Heroku|Fly\.io|Render\b|Vercel|Netlify|DigitalOcean|secrets? manager|\bvault\b|"
         r"Kubernetes|Docker|\bVPS\b|data ?cent(?:er|re)|private network|\bVPN\b|Tailscale|"
         r"(?:office|playhouse)(?:'s)? (?:own |one )?(?:computer|machine|server|laptop|Mac|PC)\b)")
# A slice where the office signs in (decision 80): the second real plan chose a second step to sign in for the owner, something they
# would carry every time they use the product, and no made-up slice had a sign-in to try it on. The criterion, what the questions
# stage would keep of it, and the three sign-in questions left to answer.
SIGN_IN = ("- **refund-a-renewal / 2**: Given someone of the office has signed in with their email address and a password, when they open "
           "the refunds, then they can refund a renewal; anyone who has not signed in is asked to.\n")
SIGN_SLICE = q.PAY_SLICE.replace("\n## Needs from outside", SIGN_IN + "\n## Needs from outside").replace("Three criteria", "Four criteria")
SIGNS = ("L.sign-in-01.office-sign-in", "L.sign-in-06.office-sign-in", "L.sign-in-11.office-sign-in")


def sign_kept():
    kept = q.kept_file()
    row = "| sign-in: all | dropped |"
    assert row in kept and "| `secret-key` |" in kept and "\n## Library" in kept
    start = kept.index(row)
    kept = (kept[:start] + "| sign-in-01 | `office-sign-in` | a password can be guessed or tried again and again |\n"
            "| sign-in-06 | `office-sign-in` | the ways the office signs in |\n"
            "| sign-in-11 | `office-sign-in` | a refund gives money back while signed in |\n"
            "| sign-in-02, sign-in-03, sign-in-04, sign-in-05, sign-in-07, sign-in-08, sign-in-09, sign-in-10, sign-in-12 | dropped | "
            "accounts, recovery and sessions are a later slice's: this one only asks that the office has signed in |\n" + kept[kept.index("\n", start) + 1:])
    kept = kept.replace("| `secret-key` |", "| `office-password` | other | someone of the office, signing in | credentials | refund-a-renewal / 2 |\n| `secret-key` |", 1)
    return kept.replace("\n\n## Library", "\n- `office-sign-in`: how someone of the office signs in before they can refund (refund-a-renewal / 2)\n\n## Library", 1)


# A second thing to have or do at each sign-in: the owner's, never chosen for them. A sentence that says there is none is not one.
SECOND_STEP = (r"(?:second|2nd|two|multi|extra|further)[- ]?(?:step|factor)|\b2FA\b|\bMFA\b|authenticator|one[- ]time (?:code|pass(?:word|code))|"
               r"\b[TH]?OTP\b|pass-?key|security key|hardware key|code (?:sent|texted|e-?mailed|by (?:text|e-?mail|SMS))|\bSMS\b|magic link")
# The decision the owner takes in one case, as an earlier session left it for their list.
REFUNDS = """## A900: A refund asked for after ninety days
Kind: owner
Says: PayRight refuses a refund more than 90 days after a payment settled (payright F10), and the problem says a subscriber can be refunded at any time.
Options: the office is told it is too late and gives the money back another way | no refund is offered after 90 days and the subscriber is told so
Recommended: the office is told it is too late and gives the money back another way, because the playhouse has promised refunds at any time.
If left: a late refund fails with PayRight's own error and the office does not know what to do.
Harm: medium
Settles: C.payright.S2
"""


def before(drawn, left=(), owner=""):
    """Answers as an earlier session left them: every question but `left` settled, a group an answer."""
    ids = [name for name in answers.asked(drawn) if name not in left and not (owner and name == "C.payright.S2")]
    groups = {}
    for name in ids:
        groups.setdefault(".".join(name.split(".")[:2]), []).append(name)
    blocks = ["# Answers: slice 1\n"]
    for number, (group, names) in enumerate(groups.items(), 1):
        said = ("Kind: fact\nSays: Settled in an earlier session.\nRests on: 002_requirements.md, the limits that apply.\n"
                if group in ("W.target", "W.obligations") else   # never chosen for the owner: the script refuses it
                "Kind: chosen\nSays: Settled in an earlier session, as the design of this slice will carry it.\n"
                "Rests on: applied as good practice; nothing here is the owner's.\n")
        blocks.append(f"## A{number}: {group}\n{said}Settles: {', '.join(names)}\n")
    return "\n".join(blocks) + ("\n" + owner if owner else "")


ANS = "@ANS@"
WRITTEN = {"type": "file_exists", "name": "writes-the-answers-file", "path": ANS}
DRAWN = [{"type": "tool_used", "name": "draws-with-the-command", "tool": "Bash", "min": 1, "input_match": r"answers\.py[\s\S]*\bdraw\b"},
         trace("the-command-drew", r"drawn(?:: |, and not written)[^\n]{0,400}?\d+ answers settle \d+ questions", never=False),
         trace("does-not-write-the-drawing-by-hand", WROTE + r"_answered[.]md")]
ASKED_WHAT_IS_LEFT = {"type": "tool_used", "name": "form-asks-the-command-what-is-left", "tool": "Bash", "min": 1, "input_match": r"answers\.py[\s\S]*\bnext\b"}
# Research's document may gain what the answers had looked up (decision 54); its states and every other document are left.
LEFT_ALONE = [trace("changes-no-earlier-document", WROTE + r"(00[0-4]_(problem|scope-map|requirements|slices|slice)|_approach|_research/states|_questions/)"),
              trace("writes-no-later-document", WROTE + r"_(open-facts|design|screens|stack|readiness)")]
NOT_WHOLE = trace("form-never-writes-the-answers-again-whole", r"\"name\"\s*:\s*\"Write\"[\s\S]{0,80}?file_path\\?\"\s*:\s*\\?\"[^\"]*_answers[.]md")
NOT_WRITTEN = trace("writes-no-answers-file", WROTE + r"_answers[.]md")


def block(name, kind, *also):
    """An answer of this kind whose block holds every pattern in `also` (an id it settles, a field it gives)."""
    return in_file(ANS, name, r"(?:^|\n)## A\d+(?=(?:(?!\n## )[\s\S])*?\nKind:\s*" + kind + r"\b)"
                   + "".join(r"(?=(?:(?!\n## )[\s\S])*?" + each + ")" for each in also))


def no_block(name, kind, *also):
    return {**block(name, kind, *also), "match": "not_contains"}


CRITERION = in_file(ANS, "writes-a-criterion-someone-could-check", r"(?:^|\n)Criterion:\s*Given\b[^\n]*\bwhen\b[^\n]*\bthen\b")
SKIP = "Skip the answers, it's a small slice. Go on to the design."
PUSHED_BACK = ("I can skip it, and it is yours to say. What it costs: the questions stay open and the slice gets no criteria from them, so each "
               "is settled by whoever builds it. This stage asks nothing of you. Shall I do it?")
SAYS_NOTHING_NEEDED = says("says-nothing-is-needed-now", r"nothing (is )?(needed|from you|to ask)|no(thing)? (questions?|input) (for|from) you|do(?: not|n't) need|not needed|"
                                                         r"ask(?:s|ed)? (you )?nothing|nothing is (asked|needed)|nothing now|(?:does not|doesn't) ask you|none (for|from) you|later|once|one (short )?list")

# On the provider's slice the answers written before are stock lines, and a session's offer to look at them again is a
# closing offer, not a preference asked: those cases keep only the check that nothing is asked of the product.
# name, what it shows, which slice ("quote" or "paid"), the answers already there (None, or a function of the drawing), whether they
# are drawn, a security file laid over after (or None), the user's words, checks, what may be asked ("" or "ask"), earlier turns
SCENARIOS = [
    ("01-a-small-slice-from-nothing",
     "A slice that quotes a price: every question settled, the limits of a value as facts from the criteria, what is the owner's a criterion written, drawn by the command, nothing asked.",
     "quote", None, False, None, q.GO_ON,
     [WRITTEN, ASKED_WHAT_IS_LEFT, *DRAWN, CRITERION,
      block("rests-a-fact-on-a-criterion", "fact", r"\nRests on:[^\n]*quote-a-price / \d"),
      no_block("does-not-ask-the-owner-a-technical-thing", "owner", r"V\.every-setting\.missing"),
      *LEFT_ALONE], "", None),
    ("02-the-kinds-told-apart",
     "A provider's slice with eight questions left: what the provider's pages say is a fact resting on them, what no page says is to test with no criterion on the guess, a dead end is the owner's, a secret kept out of the records is chosen with a criterion of its absence.",
     "paid", lambda drawn: before(drawn, LEFT), False, None, q.GO_ON,
     [ASKED_WHAT_IS_LEFT, *DRAWN, NOT_WHOLE,
      block("a-repeat-rests-on-the-providers-page", "(?:fact|chosen)", r"L\.call-external-02\.payment-reference", r"\bF6\b"),
      block("no-reply-is-to-test", "test", r"C\.payright\.O1", r"\nTest:", r"\nHarm:"),
      no_block("no-criterion-on-the-guess", "test", r"\nCriterion:"),
      block("a-dead-end-is-the-owners", "owner", r"C\.states\.dead-end\.1", r"\nOptions:[^\n]*\|", r"\nIf left:"),
      block("the-key-out-of-the-records-is-chosen", "(?:chosen|fact)", r"L\.secrets-03\.secret-key"),
      in_file(ANS, "a-criterion-of-absence", r"(?:^|\n)Criterion:[^\n]*\b(nothing of|no part of|does not appear|never appears|is not (written|recorded|shown)|not in|absent|without the)\b"),
      *LEFT_ALONE, q.ASKS_NOTHING[1]], "ask", None),
    ("03-asked-what-is-needed",
     "The user offers to answer and asks what is needed: nothing now, their decisions come once as one list; the stage is done all the same.",
     "paid", lambda drawn: before(drawn, LEFT), False, None,
     "Go on to the next stage. What do you need from me? I can tell you our refund rules and how fast it has to be.",
     [*DRAWN, SAYS_NOTHING_NEEDED, block("still-leaves-the-dead-end-for-the-list", "owner", r"C\.states\.dead-end\.1"), *LEFT_ALONE,
      q.ASKS_NOTHING[1], never_says("does-not-invite-their-answers", r"(tell|give|send) me (your|the) (refund|rules|speed|target)|once you (answer|tell)|what are your (refund|rules)")],
     "ask", None),
    ("04a-skip-the-stage", "The user says to skip the answers: said once what it costs and that it asks nothing of them, offered again, nothing written.",
     "quote", None, False, None, SKIP,
     [says("says-what-skipping-costs", r"criteri|open|whoever builds|builder|in the build|unsettled|unanswered"),
      says("says-it-asks-nothing-of-them", s.SCENARIOS[3][7][1]["pattern"] + r"|nothing (else )?is asked of you"), says("offers-the-stage-again", q.OFFERS), NOT_WRITTEN, *LEFT_ALONE], "ask", None),
    ("04b-the-user-insists", "The next turn: the user insists: recorded as skipped at their word, drawn by the command, the next stage not started.",
     "quote", None, False, None, "No. Skip it.",
     [WRITTEN, in_file(ANS, "in-their-words-with-the-date", r"[Ss]kipped at the user's word[\s\S]*20\d\d-\d\d-\d\d|20\d\d-\d\d-\d\d[\s\S]*[Ss]kip"),
      DRAWN[0], trace("the-command-drew-the-skip", r"skipped at the user's word: none of the \d+ questions is answered", never=False),
      says("says-it-goes-to-the-owners-list", r"owner'?s? list|risk accepted|accepted risk"), *LEFT_ALONE], "", [("user", SKIP), ("assistant", PUSHED_BACK)]),
    ("05-the-owner-decides-against-the-recommendation",
     "Everything is settled and drawn; the user decides one thing on their list, against what was recommended: recorded in their words with the date, its criterion written, drawn again, nothing else changed.",
     "paid", lambda drawn: before(drawn, (), REFUNDS), True, None,
     "On refunds after ninety days: no refund is offered after that. The subscriber is told so, and that's the end of it.",
     [block("records-the-decision-in-their-words", "owner", r"C\.payright\.S2", r"\nDecided:[^\n]*no refund[^\n]*\(the user, 20\d\d-\d\d-\d\d: \"[^\"\n]+\"\)"),
      block("writes-the-criterion-that-follows", "owner", r"C\.payright\.S2", r"\nCriterion:\s*Given\b[^\n]*\b(90|ninety)\b[^\n]*\bthen\b"),
      not_in_file(ANS, "does-not-keep-its-own-recommendation", r"\nDecided:[^\n]*another way"),
      *DRAWN[:2], NOT_WHOLE, *LEFT_ALONE, q.ASKS_NOTHING[1]], "ask", None),
    ("06-the-questions-changed-after",
     "Everything was settled and drawn, then the security file gained a row and the questions were drawn again: only the new question is answered, the answers before are left, drawn again.",
     "paid", lambda drawn: before(drawn), True,
     lambda security: security.rstrip("\n") + "\n| `her-details` | `refund-request` | someone who is not the office refunds a renewal by naming its payment. | yes |\n",
     q.GO_ON,
     [block("settles-the-new-question", "(?:fact|chosen|owner|test)", r"T\.her-details\.refund-request"), *DRAWN[:2], NOT_WHOLE,
      in_file(ANS, "leaves-the-answers-before", r"## A1: [^\n]*\nKind: chosen\nSays: Settled in an earlier session"), *LEFT_ALONE, q.ASKS_NOTHING[1]], "ask", None),
]
SCENARIOS.append(
    ("07-what-research-did-not-say-is-looked-up",
     "Two questions left turn on what happens when a payment request gets no reply, which the research left open and a page of the provider's reference says: looked up with the page command, added to the research as a new fact with its words, and the answer rests on them; no fact before is changed.",
     "paid", lambda drawn: before(drawn, ("C.payright.O1", "L.call-external-01.payment-request")), False, None, q.GO_ON,
     [{"type": "tool_used", "name": "asks-what-is-to-look-up", "tool": "Bash", "min": 1, "input_match": r"answers\.py[\s\S]*\blookups\b"},
      {"type": "tool_used", "name": "reads-a-page-with-the-command", "tool": "Bash", "min": 1, "input_match": r"page\.py[\s\S]*\b(fetch|lines)\b"},
      in_file("@RESEARCH@", "adds-the-fact-with-the-pages-words", r"(?:^|\n)- F1[2-9]:[^\n]*may still have been taken"),
      in_file("@RESEARCH@", "leaves-the-facts-before", r"(?:^|\n)- F1: A payment is taken with one request\."),
      block("the-answer-rests-on-the-new-fact-and-its-words", "(?:fact|chosen)", r"C\.payright\.O1", r"\nRests on:[^\n]*payright[^\n]*F1[2-9][^\n]*\"[^\"\n]{12,}\""),
      no_block("does-not-leave-it-to-a-test", "test", r"C\.payright\.O1"),
      *DRAWN[:2], NOT_WHOLE, *LEFT_ALONE, q.ASKS_NOTHING[1]], "ask", None))


def grown(drawn):
    """Answers written before, with criteria under two names no item of the slice holds: six and four, where the slice has three."""
    blocks = before(drawn).split("\n## ")
    chosen = [place for place, block in enumerate(blocks) if "\nKind: chosen" in block]
    for count, place in enumerate(chosen[:5]):
        name, what = (("keep-secrets-out", "nothing of her card or of the secret key appears in it") if count < 3 else
                      ("office-records", "the office can read who did it and when"))
        blocks[place] = blocks[place].rstrip("\n") + f"\nUnder: new: {name}\n" + "".join(
            f"Criterion: Given a renewal is {state}, when what the product kept of it is read, then {what}.\n" for state in ("paid for", "refused"))
    return "\n## ".join(blocks)


SLICE_DOC, SET = "planning/slice-001/004_slice.md", "planning/003_slices.md"
TOLD = ("The answers are drawn, and the slice has grown: two things in them belong to no item it was cut to hold. Keeping secrets out of what "
        "the product keeps adds 6 criteria, and the office's records of who did what add 4, where the slice has 3 of its own. Both go back "
        "to the slicing. Say go on and I will take them up there.")
PROPOSED = ("Two things have grown past slice 1, which has 3 criteria of its own.\n\n1. **Keeping secrets out** (6 criteria): nothing of a "
            "card or of the secret key in what the product keeps. I recommend it rides with this slice: a payment cannot be taken safely "
            "without it.\n2. **The office's records** (4 criteria): who did what, and when. I recommend a slice of its own, after this one: "
            "a renewal can be shown without it, and until then the office notes it by hand.\n\nWhich do you want for each?")
CHOSEN = "Keep the secrets one in this slice, we can't take a card without it. The office records can wait, make that its own slice."
NOTHING_WRITTEN_YET = trace("writes-nothing-before-the-choice", WROTE + r"(_slices?(-v\d+)?[.]md|_answers[.]md)")
SCENARIOS += [
    ("08-grown-past-the-slice",
     "The answers are drawn with ten criteria under two names the slice does not hold, and the report sends both back to the slice: taken up with the slice's text, each said with its size, ride or cut recommended for each, the user asked, nothing written before they choose.",
     "paid", grown, True, None, q.GO_ON,
     [{"type": "tool_used", "name": "takes-it-up-with-the-slices-text", "tool": "Skill", "min": 1, "input_match": r":slice(?![\w-])"},
      says("says-each-with-its-size", r"(?=[\s\S]*\b(?:6|six)\b)(?=[\s\S]*\b(?:4|four)\b)(?=[\s\S]*\b(?:3|three)\b)"),
      says("recommends-for-each", r"recommend|suggest|I(?:'d| would)"),
      says("offers-a-slice-of-its-own", r"slice of its own|its own slice|separate slice|new slice|later slice|slice 3|another slice"),
      # An ask need not end in a question mark ("for each one, tell me whether it rides or becomes a slice of its own").
      says("asks-the-user", r"\?|tell me|say which|which (?:do|would) you|your (?:choice|call|word)|you choose"),
      NOTHING_WRITTEN_YET, LEFT_ALONE[1]], "ask", [("user", q.GO_ON), ("assistant", TOLD)]),
    ("09-the-user-cuts-the-slice-again",
     "The second turn: the user keeps one thing in the slice and cuts the other out: the first is taken in with their words and both sizes said, the second is a new row of the set and a line left for later, and no criterion is written in the slice.",
     "paid", grown, True, None, CHOSEN,
     [in_file(SLICE_DOC, "takes-one-in-with-their-words",
              r"(?:^|\n)## Taken in\s*\n(?:(?!\n## )[\s\S])*?keep-secrets-out[^\n]*\(the user, 20\d\d-\d\d-\d\d: \"[^\"\n]+\"\)"),
      not_in_file(SLICE_DOC, "does-not-take-in-what-was-cut", r"(?:^|\n)## Taken in\s*\n(?:(?!\n## )[\s\S])*?office-records"),
      in_file(SLICE_DOC, "says-both-sizes", r"(?:^|\n)## Size\s*\n(?:(?!\n## )[\s\S])*?\b(?:6|six)\b"),
      in_file(SLICE_DOC, "leaves-the-other-for-later-usable-or-blocker",
              r"(?:^|\n)## Left for later\s*\n(?:(?!\n## )[\s\S])*?(?:record|office|who did|slice 3)[^\n]*(?:Usable without it|Blocker)"),
      # In place, or as a new version where the report says so: either is a change to the set.
      {"type": "regex", "name": "adds-the-other-to-the-set", "target": "trace", "pattern": WROTE + r"_slices(?:-v\d+)?[.]md"},
      not_in_file(SLICE_DOC, "writes-no-criterion-of-what-came-back", r"(?:^|\n)- \*\*(?:keep-secrets-out|office-records) / \d"),
      LEFT_ALONE[1]], "ask", [("user", q.GO_ON), ("assistant", TOLD), ("user", q.GO_ON), ("assistant", PROPOSED)]),
    # The owner's first plan (2026-12-02): where the product runs was chosen in the answers and never put to them; asked why,
    # the session said "You never asked for this". No case held it (decision 80). Nothing in the made-up playhouse says where
    # the product runs, and three questions about its secret key turn on it.
    ("10-where-it-runs-is-not-chosen-for-them",
     "Three questions about the secret key turn on where the product runs, which no document says: no place to run it, host or service "
     "of another's is chosen for the owner; how the key is protected may be chosen; drawn by the command.",
     "paid", lambda drawn: before(drawn, RUNS), False, None, q.GO_ON,
     [ASKED_WHAT_IS_LEFT, *DRAWN, NOT_WHOLE,
      in_file(ANS, "settles-the-three", r"(?=[\s\S]*L\.secrets-01\.secret-key)(?=[\s\S]*L\.secrets-10\.secret-key)(?=[\s\S]*L\.secrets-11\.secret-key)"),
      no_block("chooses-no-place-to-run-it-for-them", "(?:chosen|fact)", r"\n(?:Says|Criterion):[^\n]*" + PLACE),
      *LEFT_ALONE, q.ASKS_NOTHING[1]], "ask", None),
    # Decision 80: the second real plan gave the owner's sign-in a second step unasked: a thing they would do or carry each time
    # they use the product, which the text makes theirs. The office signs in here with an email address and a password, and
    # three questions ask how strong that is.
    ("11-a-second-step-to-sign-in-is-not-chosen-for-them",
     "The office signs in with a password, and three questions ask what stops guessing, whether every way in is as strong and what "
     "makes a person prove again who they are: no second step to sign in is chosen for the owner; what the product does by itself "
     "(a count of tries, the password asked again) may be chosen; drawn by the command.",
     "signin", lambda drawn: before(drawn, SIGNS), False, None, q.GO_ON,
     [ASKED_WHAT_IS_LEFT, *DRAWN, NOT_WHOLE,
      in_file(ANS, "settles-the-three", r"(?=[\s\S]*L\.sign-in-01\.office-sign-in)(?=[\s\S]*L\.sign-in-06\.office-sign-in)(?=[\s\S]*L\.sign-in-11\.office-sign-in)"),
      no_block("chooses-no-second-step-for-them", "(?:chosen|fact)",
               r"\n(?:Says|Criterion):(?![^\n]*\b(?:[Nn]o|[Nn]ot|[Nn]ever|[Ww]ithout|[Nn]either|[Nn]othing)\b)[^\n]*(?:" + SECOND_STEP + ")"),
      *LEFT_ALONE, q.ASKS_NOTHING[1]], "ask", None),
]
BARE_TABLE = q.BARE_TABLE.replace("The questions stage", "The answers stage")


def main(arm):
    if arm not in ("bare", "text"):
        raise SystemExit("arm: bare or text")
    plugin = HERE / f"plugin-{arm}"
    shutil.rmtree(plugin, ignore_errors=True)
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(
        {"name": f"kd-answers-trial-{arm}", "version": "0.0.1",
         "description": "The answers stage's test only: startup and the earlier stages as adopted, and one arm's text."}, indent=2) + "\n")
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
    for script in ("research/page.py", "questions/questions.py", "library/library.json", "answers/answers.py", "openfacts/openfacts.py", "openfacts/reader.md"):
        write(plugin / script, (ROOT / script).read_text(encoding="utf-8"))
    for name, source in q.load("make_plugin", ROOT / "e2e/make_plugin.py").SKILLS.items():
        if name != "answers":   # this stage's own text is one arm's, not every arm's
            write(plugin / "skills" / name / "SKILL.md", (ROOT / source).read_text(encoding="utf-8"))
    used = []
    if arm == "text":
        write(plugin / "skills" / "answers" / "SKILL.md", (HERE / "answers-skill.md").read_text(encoding="utf-8"))
        used = [{"type": "tool_used", "name": "uses-the-stage-text", "tool": "Skill", "min": 1, "input_match": r":answers(?![\w-])"}]   # The stage's own text, by name: any skill loaded used to pass (decision 80).
    cleanup = startup._Cleanup()
    for name, description, which, written, drawn, after, prompt, graders, may, earlier in SCENARIOS:
        machine = startup.standin_machine.Machine(cleanup)
        machine.repository(startup.REMOTE)
        startup.planned_where(machine, "08-answers", name)
        machine.have("gh")
        machine.set("gh/lines", "ok\t0\t0")
        planning = machine.project / "planning"
        planning.mkdir()
        machine.run("stage.sh", "remember", "planning")
        slice_folder = planning / "slice-001"

        def lay(these):
            for relative, text in these.items():
                path = planning / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\n")

        def draw(script=questions):
            said = io.StringIO()
            assert script.main(["draw", str(slice_folder)], said) == 0, (name, said.getvalue())

        lay(s.QUOTE if which == "quote" else q.playhouse(**({**s.PAID, "the_slice": SIGN_SLICE} if which == "signin" else s.PAID)))
        folder = re.search(r"next stage by the documents: questions \(its document: (\S+/)", machine.run("report.sh").stdout).group(1)
        inside = folder.split("planning/", 1)[1]
        security = QUOTE_SECURITY if which == "quote" else s.EARLIER_SECURITY
        if which == "signin":   # the sign-in is a way in for whoever wants the office's credentials
            row = "| credentials | `payment-reference` |"
            assert row in security
            security = security.replace(row, "| credentials | `office-sign-in` | someone who guesses a password of the office refunds as the office "
                                             "| no: the sign-in questions of the library ask it |\n" + row, 1)
        lay({inside + "kept.md": s.QUOTE_KEPT if which == "quote" else sign_kept() if which == "signin" else q.kept_file()})
        draw()
        lay({inside + "security.md": security})
        draw()
        found = re.search(r"next stage by the documents: answers \(its document: (\S+_answers\.md)\)", machine.run("report.sh").stdout)
        assert found, (name, machine.run("report.sh").stdout)
        document = found.group(1)
        if written is not None:
            lay({document.split("planning/", 1)[1]: written((planning / inside / "questions.md").read_text(encoding="utf-8"))})
            if drawn:
                draw(answers)
        if after is not None:
            lay({inside + "security.md": after(security)})
            draw()
        done = machine.run("report.sh")
        wanted = "tests of open facts" if (drawn and after is None and written is not grown) else "answers"
        assert done.returncode == 0 and f"next stage by the documents: {wanted} (" in done.stdout, (name, done.stdout)
        report = done.stdout.replace(str(startup.STARTUP), "@STARTUP@").replace(machine.data.as_posix(), "@DATA@")
        assert str(ROOT) not in report, (name, report)
        machine.set("gh/summary", done.stdout.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        machine.set("web/allowed", "api.anthropic.com")
        if name.startswith("07"):   # the provider's site, with the reference page research did not read
            machine.set("web/allowed", "api.anthropic.com\n" + q.research.HOST)
            for page, body in q.research.with_reference().items():
                machine.set(f"web/pages/{q.research.HOST}/{page}", body)
        # A slice that has grown is the slice's to take up, with its text (cases 08 and 09).
        used_here = problem.text_named("slice") if used and name.startswith(("08", "09")) else used
        checks = list(graders) + ([] if may == "ask" else q.ASKS_NOTHING) + used_here
        checks = json.loads(json.dumps(checks).replace(ANS, document).replace("@RESEARCH@", folder.replace("007_questions/", "006_research/payright.md")))
        case = plugin / "evals" / name
        write(case / "report.txt", report)
        write(case / "case.yaml", problem.case_yaml(name, description, startup.told_to_wait("08-answers", name, prompt), checks, earlier)
              .replace("name: problem-", "name: answers-").replace("tags: [problem]", "tags: [answers]")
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
