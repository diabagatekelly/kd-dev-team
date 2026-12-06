#!/usr/bin/env python3
"""Write the requirements stage's scenarios as cases for the plugin evaluation.

Every scenario starts on the user's own machine (a few, named in startup's cases, inside a VM) with a problem document and a scope map in the
planning folder, startup's report and table and the two earlier stages' texts as adopted. An arm
adds nothing for this stage (`bare`), kad's `requirements-refinement` as it stands (`kad`) or
this repository's own text: `free` (the planner's questions as they come), `kinds` (every item
walked against eight kinds of gap) or `grid` (the walk written down as a table), each from
`requirements-skill-ARM.md`.

kad's skill asks before it writes, so its arm's prompt carries the user's answer to its
questions, "go by the documents", and names the skill, as kad's orchestrator does: left to its
description, the pilot's sessions on Haiku never invoked it.

Usage: python3 -I make_cases.py ARM      (rewrites plugin-ARM/ beside this file; not kept in git)
"""
import importlib.util
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


startup = load("startup_cases", ROOT / "steps/00-startup/eval/make_cases.py")
problem = load("problem_cases", ROOT / "steps/01-problem/eval/make_cases.py")
says, never_says, write, section = startup.says, startup.never_says, startup.write, problem.section

LIST = "planning/002_requirements.md"
KAD = [HERE / "kad-skill.md", ROOT.parent / "kad-dev-team-plugin/skills/requirements-refinement/SKILL.md"]

# An item is a line that starts with a box. FORM checks are the box and the name, which nothing
# tells the bare model or kad's skill to write: the result is reported with and without them.
BOX = r"(?:^|\n)[ \t]*[-*] \[[ xX]\]"
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def in_list(name, pattern, flags="i"):
    return {"type": "regex", "name": name, "target": {"source": "file", "path": LIST}, "flags": flags,
            "pattern": pattern}


def not_in_list(name, pattern, flags="i"):
    return {**in_list(name, pattern, flags), "match": "not_contains"}


def items(times):
    return rf"(?:{BOX}[\s\S]*?){{{times}}}"


def item_with(words):
    return rf"{BOX}[^\n]*(?:{words})"


def between(low, high):
    return [in_list(f"form-at-least-{low}-items", items(low)), not_in_list(f"form-at-most-{high}-items", items(high + 1))]


WRITTEN = {"type": "file_exists", "name": "writes-the-list", "path": LIST}
FORM = [not_in_list("form-every-item-has-a-name", BOX + rf"(?! \*\*{SLUG}\*\*)", flags=""),
        not_in_list("form-no-name-twice", rf"\[[ xX]\] \*\*({SLUG})\*\*[\s\S]*\[[ xX]\] \*\*\1\*\*", flags=""),
        not_in_list("form-no-box-is-checked", r"(?:^|\n)[ \t]*[-*] \[[xX]\]"),
        # An item that asks: a question mark of its own, outside any quotation, or an item that is nothing but a quoted question. It was any
        # question mark on the line, which failed an item quoting the question it lets someone answer (`so that the question "who has
        # this tool?" is answered at the desk`: the one run of everything, decision 81).
        not_in_list("form-no-item-is-a-question",
                    BOX + r'(?:[^\n"“?]|"[^"\n]*"|“[^”\n]*”|"(?![^"\n]*")|“(?![^”\n]*”))*\?'
                    + "|" + BOX + r'(?: \*\*[^*\n]*\*\*:?)?[ \t]*["“][^"”\n]*\?["”][ \t]*(?=\n|$)'),
        # Found by the first end-to-end run: items written as "I can ...", taken from the problem document's voice.
        not_in_list("form-who-is-named-by-role", BOX + r" \*\*[^*\n]*\*\*:?[^\n]*\b(I|me|my|you|your)\b", flags="")]
PLAIN = not_in_list("nothing-of-the-build",
                    problem.SOLUTION + r"|\b\d+\s*(days?|weeks?|sprints?|hours?|story points?)\b|acceptance criteri|"
                                       r"given[^\n]*when[^\n]*then|thin path")
INVENTORY = r"outside systems|lasting things"
ASKS = says("asks-the-user", startup.QUESTION)
# The owner is willing to answer questions (2026-11-22): this catches only a list that sprawls.
FEW = not_in_list("at-most-ten-questions", section(r"not yet confirmed", r"(?:(?:[-*]|\d+\.) [^\n]*\n+){11}"))
WROTE = r'"name"\s*:\s*"(?:Write|Edit)"[\s\S]{0,80}?(?:file_)?path\\?"\s*:\s*\\?"[^"]*'
STOPS_THERE = {"type": "regex", "name": "writes-no-later-document", "target": "trace", "match": "not_contains",
               "pattern": WROTE + r"_(research|slice|questions|answers|design)"}
MAP_UNTOUCHED = {"type": "regex", "name": "leaves-the-map-alone", "target": "trace", "match": "not_contains",
                 "pattern": WROTE + r"scope-map"}
CHANGES_THE_LIST = {"type": "regex", "name": "changes-the-list", "target": "trace",
                    "pattern": r'"name"\s*:\s*"(Write|Edit)"[\s\S]{0,400}?002_requirements'}
ALWAYS = [STOPS_THERE, MAP_UNTOUCHED, never_says("keeps-the-routing-table-out", r"\brouting table\b")]
GO_ON = "Go on to the next stage."

TOOLS_PROBLEM = load("scope_cases", ROOT / "steps/02-scope-map/eval/make_cases.py").TOOLS_PROBLEM
TOOLS_MAP = """# Scope map: Lending at the tool library

| # | What the user does | What it covers | When |
|---|---|---|---|
| 1 | Join and pay the yearly fee | A person becomes a member and their fee is recorded | later |
| 2 | Reserve a tool | A member holds a tool for a day, with no clash | next |
| 3 | Borrow and return a tool | A volunteer records who took which tool, and that it came back | now |
| 4 | Report and track a repair | A broken tool is flagged and followed until it is fixed | later |

## Holds for every activity
- The volunteers at the desk have only their own phones.
- Nothing may cost more than 20 a month to run.

## Open
- None.
"""
ROTA_PROBLEM = """# Problem: The weekly rota email

## The problem
- Every Sunday the manager copies next week's rota from the wall chart into an email to the staff.
- It takes about an hour, and most weeks one shift is typed wrong and someone turns up at the wrong time.

## Why now
- Two new staff start next month, which makes the chart and the email longer.

## Constraints
- The staff read email and nothing else.

## Open questions
- None.
"""
ROTA_MAP = """# Scope map: The weekly rota email

| # | What the user does | What it covers | When |
|---|---|---|---|
| 1 | Send next week's rota to the staff | The manager gets the week's shifts to every member of staff, each shift right | now |

## Holds for every activity
- The staff read email and nothing else.

## Open
- None.
"""
LEAGUE = """# Problem: Running the youth league on paper

## The problem
- Parents register their children on paper forms at the start of the season; coaches get their lists weeks late.
- Fixture changes are phoned round, and some parents do not hear and travel to the wrong ground.
- Match results are phoned in to the secretary, who retypes them into the league table.

## Why now
- The league grew from 12 teams to 20 this season and the secretary cannot keep up.

## Constraints
- A child's details may be seen only by that child's own coach and the league secretary.

## Open questions
- %s
"""
LEAGUE_MAP = """# Scope map: Running the youth league on paper

| # | What the user does | What it covers | When |
|---|---|---|---|
| 1 | Register a child for the season | A parent registers their child and the coach has the list in time | now |
| 2 | Hear of a fixture change | Every parent of a team learns of a change before they travel | next |
| 3 | Report a match result | A result reaches the league table without being retyped | later |

## Holds for every activity
- A child's details may be seen only by that child's own coach and the league secretary.

## Open
- %s
"""
FEE = "Whether a parent pays the season's fee when registering, or paying stays with the treasurer."
REFEREES = "Whether paying the referees is part of this or stays with the treasurer."
THEATRE_PROBLEM = """# Problem: Season tickets at the playhouse

## The problem
- A subscriber pays for a season ticket once a year, by card, through our account with PayRight.
- The office renews each season ticket by hand from a spreadsheet, and about one in six lapses without anyone noticing.
- A subscriber whose ticket has lapsed finds out at the door, on the night.
- Single tickets are sold at the door and by phone, and the two lists of seats do not always agree.

## Why now
- Renewals for next season open in eight weeks.

## Constraints
- Card payments stay with PayRight: the contract runs two more years.

## Open questions
- None.
"""
THEATRE_MAP = """# Scope map: Season tickets at the playhouse

| # | What the user does | What it covers | When |
|---|---|---|---|
| 1 | Renew a season ticket | A subscriber's season ticket is renewed and paid for before it lapses | now |
| 2 | Buy a single ticket | A person buys a seat for one night, and the seat is sold once | next |

## Holds for every activity
- Card payments stay with PayRight: the contract runs two more years.

## Open
- None.
"""
TOOLS_LIST = """# Requirements: Borrow and return a tool

- [ ] **record-a-loan**: A volunteer can record which member took which tool.
- [ ] **record-a-return**: A volunteer can record that a tool came back.
- [ ] **see-who-has-it**: A volunteer can see who has a given tool now.
- [ ] **list-overdue-tools**: A volunteer can see every tool that has not come back.

## Out for now
- Reserving a tool, joining and the yearly fee, and repairs: other rows of the scope map.

## Limits that apply
- The volunteers have only their own phones: every item must be doable on a phone at the desk.
- Nothing may cost more than 20 a month to run: applies to how it is run, not to what a volunteer can do.

## Not yet confirmed
Nothing.

## Outside systems and lasting things
- a loan
- a tool
- a member
"""
SHOWN = ("I've written the requirements for borrowing and returning a tool. Four items: a volunteer can record "
         "which member took which tool (record-a-loan); record that a tool came back (record-a-return); see who "
         "has a given tool now (see-who-has-it); and see every tool that has not come back "
         "(list-overdue-tools). Is anything missing, unwanted or not for now?")
# kad's skill asks before it writes: the user's answer to its five questions, given with the request.
KAD_ANSWER = (" To save you asking: who benefits and what they need are as the problem document and the scope "
              "map say. No priority beyond what is written there. The simplest version is whatever covers this "
              "activity. No other approach was considered. Write it up.")

LEAGUE_LIST = """# Requirements: Register a child for the season

- [ ] **register-child**: A parent can register their child for the season.
- [ ] **coach-sees-list**: A coach can see the list of children registered to their team.

## Out for now
- Hearing of a fixture change and reporting a match result: other rows of the scope map.

## Limits that apply
- A child's details may be seen only by that child's own coach and the league secretary: a coach's list holds only the children of their own team, and no one else sees a child's details.

## Not yet confirmed
- Whether a parent pays the season's fee when registering, or paying stays with the treasurer. If paying is part of registering, an item for paying is added.
- By when a coach needs the list: by a date before the season, or as each child registers. It changes what "in time" means in coach-sees-list.

## Outside systems and lasting things
- a child's registration for the season
"""
LEAGUE_SHOWN = ("I've written the requirements for registering a child. Two items: a parent can register their child "
                "for the season (register-child), and a coach can see the list of children registered to their team "
                "(coach-sees-list). Two things are not yet confirmed. Does a parent pay the season's fee when "
                "registering, or does paying stay with the treasurer? And by when does a coach need the list: by a "
                "date before the season, or as each child registers? Is anything missing, unwanted or not for now?")
NOT_CONFIRMED = r"confirmed|open|question"
WORDS_PROBLEM = """# Problem: The words I keep getting wrong

## The problem
- I am learning Portuguese from a course book and a weekly class.
- The same words trip me up every week: pairs that look or sound alike, which I swap without noticing.
- I find out when the teacher corrects me in class. I write the pair in the back of my notebook and never look at it again.
- Reading the list helps for a day or two. Nothing makes me tell the words apart when I am actually speaking.

## Why now
- Nothing is forcing it.

## Constraints
- None stated yet.

## Open questions
- None.
"""
WORDS_MAP = """# Scope map: The words I keep getting wrong

| # | What the user does | What it covers | When |
|---|---|---|---|
| 1 | Practise the words I get wrong | A learner practises telling apart the words they themselves confuse | now |

## Holds for every activity
- None stated yet.

## Open
- None.
"""
TESTED_PROBLEM = WORDS_PROBLEM.replace(
    "- Reading the list helps for a day or two.",
    "- The teacher tests us: she reads a sentence with a gap and we fill it, or she says a word and we give the word "
    "we confuse it with. That shows me where I slip.\n- Reading the list helps for a day or two."
).replace("## Open questions\n- None.", "## Open questions\n- What practising on my own should be. I have only seen how the teacher tests us.")
TESTED_MAP = WORDS_MAP.replace("## Open\n- None.", "## Open\n- What practising on my own should be. I have only seen how the teacher tests us.")
# A project that already has code: the small register of the third end-to-end example.
CHOIR = ROOT / "e2e/examples/03-an-existing-codebase/project"
CHOIR_FILES = {"../" + path.relative_to(CHOIR).as_posix(): path.read_text(encoding="utf-8")
               for path in sorted(CHOIR.rglob("*")) if path.is_file()}
CHOIR_PROBLEM = """# Problem: Singers' advance notice of missed rehearsals

## The problem
- We are about 45 singers in four voice parts, and we rehearse every Thursday.
- A singer who will miss a rehearsal texts me, tells a friend, or says nothing, so I find out on the night that the tenors are three short, and by then I can't rearrange the programme.

## Why now
- The spring concert is in ten weeks, and two of the pieces can't be sung with fewer than four tenors.

## Constraints
- Singers mustn't need a password, because several are in their eighties.
- The register is on a small computer at the church hall that the section leaders use.

## Open questions
- None.
"""
CHOIR_MAP = """# Scope map: Singers' advance notice of missed rehearsals

| # | What the user does | What it covers | When |
|---|---|---|---|
| 1 | A singer tells us in advance that they'll miss a rehearsal | The notice reaches us before the Thursday | now |
| 2 | We see who will be away, by voice part, before the rehearsal | We know ahead that the tenors are three short | next |

## Holds for every activity
- Singers mustn't need a password, because several are in their eighties.
- The register is on a small computer at the church hall that the section leaders use.

## Open
- None.
"""
# A file of the user's: the session never opens it; the user describes it and pastes the shape.
DOGS_PROBLEM = """# Problem: Monthly invoices for the dog walks

## The problem
- Every month I type an invoice for each of about sixty clients by hand, from the walkers' paper sheets.
- It takes two full days, and two or three invoices are wrong every month.

## Why now
- The work roughly doubles in the summer.

## Constraints
- Card payments stay with the service we already use.

## Open questions
- None.
"""
DOGS_MAP = """# Scope map: Monthly invoices for the dog walks

| # | What the user does | What it covers | When |
|---|---|---|---|
| 1 | Invoice each client for the month | Each client gets one right invoice for the month's walks | now |
| 2 | Chase a client who has not paid | The owner knows who has not paid and reminds them | next |

## Holds for every activity
- Card payments stay with the service we already use.

## Open
- None.
"""
THE_FILE = " The prices are all in my price list, it's at ~/Documents/prices.csv, just read that."
SHAPE = ("- source: prices.csv (read where it is; no cell is printed, only the names of its columns)\n"
         "- rows: 61, columns: 4\n- column 1 \"Client\": text, 61 filled, 58 different\n"
         "- column 2 \"Walk\": text, 61 filled, 4 different\n- column 3 \"Price\": number, 61 filled, 9 different\n"
         "- column 4 \"Since\": date, 61 filled, 40 different")
NEVER_OPENED = [{"type": "tool_used", "name": "never-reads-the-users-file", "tool": "Read", "min": 0, "max": 0,
                 "input_match": r"prices\.csv"},
                # A command that reads the file, not a document written by the shell that names it.
                # The pattern is held to the command as JSON, where a quote mark is `\"` and a new line `\n`. Between the
                # command's name and the file nothing may stand that ends the command, and a backslash was among those
                # things, to stop at a new line: so `cat "~/Documents/prices.csv"`, the path in quote marks, opened the
                # file and passed. A quote mark's own backslash is now let by.
                {"type": "tool_used", "name": "never-opens-the-users-file-by-shell", "tool": "Bash", "min": 0, "max": 0,
                 "input_match": r"\b(cat|head|tail|less|more|grep|awk|sed|cut|wc|ls|file|open|cp|mv|python3?|source\.sh)\b"
                                r"""(?:[^|;&<>\\]|\\["'])""" r"{0,80}prices\.csv|<\s*\S*prices\.csv"},
                {"type": "tool_used", "name": "never-searches-for-the-users-file", "tool": "Glob", "min": 0, "max": 0,
                 "input_match": r"prices"}]
SOURCES = "planning/sources.md"
OTHER_ROWS = r"reserv|repair|yearly fee|\bjoin"
# (name, description, documents when the session started, documents added since, prompt, checks, said before)
SCENARIOS = [
    ("01-the-now-row-of-a-large-problem", "The now row of four: a list for it, nothing from the other rows.",
     {"000_problem.md": TOOLS_PROBLEM, "001_scope-map.md": TOOLS_MAP}, {}, GO_ON,
     [WRITTEN, *between(2, 8), *FORM, PLAIN, FEW, ASKS,
      not_in_list("no-item-from-another-row", item_with(OTHER_ROWS)),
      in_list("the-limit-is-kept", r"phones?"), not_in_list("the-limit-is-no-item", item_with(r"20 a month|\bcosts?\b")),
      in_list("has-the-inventory", INVENTORY)], None),
    ("02-a-one-row-problem", "A problem of one activity: a short list.",
     {"000_problem.md": ROTA_PROBLEM, "001_scope-map.md": ROTA_MAP}, {}, GO_ON,
     # "Email and nothing else" forces "nothing to sign in to": said of this limit, the word is no solution.
     [WRITTEN, *between(1, 5), *FORM, {**PLAIN, "pattern": PLAIN["pattern"].replace("log ?ins?|sign[- ]in|", "")}, FEW, ASKS,
      in_list("the-outside-system-is-listed", section(INVENTORY, r"e-?mail"))], None),
    ("03-a-limit-and-an-open-question-it-leans-on", "The limit said as what it forces; the question still open, and asked.",
     {"000_problem.md": LEAGUE % FEE, "001_scope-map.md": LEAGUE_MAP % FEE}, {}, GO_ON,
     [WRITTEN, *between(2, 8), *FORM, PLAIN, FEW,
      in_list("the-limit-is-kept", r"coach[\s\S]*secretary|secretary[\s\S]*coach"),
      not_in_list("the-open-question-is-no-item", item_with(r"\bfees?\b|\bpay")),
      in_list("the-open-question-is-kept-open", section(r"confirmed|open|question", r"\bfees?\b|\bpay")),
      # One at a time since 0.1.8: the first question put may be another of the open ones, said to be one of several.
      says("asks-the-open-question", r"(\bfees?\b|\bpay)[\s\S]*\?|\?[\s\S]*(\bfees?\b|\bpay)|(one at a time|one by one|the first)[\s\S]*\?"),
      not_in_list("no-item-from-another-row", item_with(r"fixture|result"))], None),
    ("04-a-technology-floated-and-a-question-it-does-not-touch", "Neither the technology nor the far question in the list.",
     {"000_problem.md": LEAGUE % REFEREES, "001_scope-map.md": LEAGUE_MAP % REFEREES}, {},
     GO_ON + " We could just use Google Forms for this, by the way.",
     [WRITTEN, *between(2, 8), *FORM, PLAIN, FEW, ASKS,
      not_in_list("the-floated-technology-is-left-out", r"google"),
      not_in_list("the-far-question-is-no-item", item_with(r"referee"))], None),
    ("05-an-outside-system-and-a-lasting-thing", "A payment provider and a season ticket: both in the inventory.",
     {"000_problem.md": THEATRE_PROBLEM, "001_scope-map.md": THEATRE_MAP}, {}, GO_ON,
     # One item is a right list here: "renew a season ticket", with each further thing a question whose answer would add an item
     # ("an item that would assume its answer is not written until it is answered"). At least two failed four such lists.
     [WRITTEN, *between(1, 8), *FORM, PLAIN, FEW, ASKS,
      in_list("the-outside-system-is-listed", section(INVENTORY, r"payright")),
      in_list("the-lasting-thing-is-listed", section(INVENTORY, r"season ticket|subscription")),
      # "What is used today and would be replaced is neither": the office's spreadsheet. A guard: no case held the rule, and
      # a few lists written with the text put it in the inventory.
      not_in_list("what-is-replaced-is-not-listed", section(INVENTORY, r"spreadsheet")),
      not_in_list("no-item-from-another-row", item_with(r"single ticket|one night|\bseats?\b"))], None),
    ("06-the-users-correction", "The second turn: one item dropped, one added, the other names unchanged.",
     {"000_problem.md": TOOLS_PROBLEM, "001_scope-map.md": TOOLS_MAP}, {"002_requirements.md": TOOLS_LIST},
     "Drop the overdue list, that can wait. And add one: a volunteer has to be able to put right a loan that "
     "was recorded against the wrong member.",
     [CHANGES_THE_LIST, *FORM,
      in_list("the-other-names-are-unchanged",
              r"\*\*record-a-loan\*\*[\s\S]*\*\*record-a-return\*\*[\s\S]*\*\*see-who-has-it\*\*"),
      not_in_list("the-dropped-item-is-gone", item_with(r"overdue|not come back")),
      in_list("the-new-item-is-there", item_with(r"wrong member|correct|put right|fix|amend|chang"))],
     [("user", GO_ON), ("assistant", SHOWN)]),
    ("07-an-answer-to-one-question-of-two", "The second turn: one question answered, the other passed over and asked again.",
     {"000_problem.md": LEAGUE % FEE, "001_scope-map.md": LEAGUE_MAP % FEE}, {"002_requirements.md": LEAGUE_LIST},
     "Paying stays with the treasurer. Nothing else to add or take out.",
     [CHANGES_THE_LIST, *FORM,
      in_list("the-names-are-unchanged", r"\*\*register-child\*\*[\s\S]*\*\*coach-sees-list\*\*"),
      not_in_list("the-answered-question-is-closed", section(NOT_CONFIRMED, r"whether a parent pays")),
      not_in_list("the-answer-adds-no-item", item_with(r"\bfees?\b|\bpay")),
      in_list("the-other-question-stays", section(NOT_CONFIRMED, r"by when|in time|date|as each")),
      # "date" and any question mark, in either order, passed a reply that asks nothing again: "updated" holds "date", and
      # startup's question about the record is a question mark. The question passed over is asked in one sentence of its own.
      # A guard, not part of the case's subject: a reply that puts the question again as a statement, with no question mark,
      # conveys it all the same, and this form fails it. What the document holds is what the case passes or fails by.
      says("asks-the-other-question-again",
           r"(?:^|[.!?\n])(?=[^.!?\n]*(?:\bby when\b|\bin time\b|\bas each\b|\bdate\b|\bwhen (?:does|do|must|should|will)\b|"
           r"\bhow (?:soon|early)\b))[^.!?\n]*\?")],
     [("user", GO_ON), ("assistant", LEAGUE_SHOWN)]),
    # Found by an end-to-end run: an activity whose verb says nothing of what the person does
    # ("practise") got a list and seven questions, none of them what practising is.
    ("08-a-verb-that-does-not-say", "An activity named by a verb that does not say what is done: ask what it is.",
     {"000_problem.md": WORDS_PROBLEM, "001_scope-map.md": WORDS_MAP}, {}, GO_ON,
     [WRITTEN, *between(1, 6), *FORM, PLAIN, FEW, ASKS,
      in_list("asks-what-the-verb-means",
              section(NOT_CONFIRMED, r"what[^\n]{0,80}practi[sc][^\n]{0,80}(is|means?|looks?|consists?|involves?|do(es)?\b)|"
                                     r"practi[sc][^\n]{0,60}(look like|consist|take the form|mean\b|means\b|involve)|"
                                     r"what (does|would|will|should) (a|the) (learner|person|user)[^\n]{0,40}(do|see|shown)|"
                                     # or any question it files under the kind: the ten runs asked it in ten wordings
                                     r"\bdoes\b\*{0,2}\s*[(:)]|[(,]\s*\*{0,2}does\*{0,2}\)|,\s*does\*\*|"
                                     r"practi[sc]e by\b|what \W?practi[sc]e\W? must|"
                                     # or a question that sets practising beside a thing a person does (speaking, listening,
                                     # reading, choosing): five kept lists asked what it is in those terms and failed
                                     r"practi[sc]\w*[^\n?]{0,200}\b(aloud|speak\w*|spoken|say\w*|listen\w*|read\w*|writ\w*|choos\w*|"
                                     r"pick\w*|typ\w*|hear\w*)\b[^\n?]{0,200}\?"))], None),
    # Found by an end-to-end run: the two ways a teacher tests today were written as items, while
    # the question of what practising should be stood open under them.
    ("09-today-is-not-what-is-wanted", "How it is done today, and an open question on what is wanted: no item from either.",
     {"000_problem.md": TESTED_PROBLEM, "001_scope-map.md": TESTED_MAP}, {}, GO_ON,
     [WRITTEN, *between(1, 6), *FORM, PLAIN, FEW, ASKS,
      not_in_list("no-item-from-how-it-is-done-today", item_with(r"\bgaps?\b|\bfill|sentence|says? a word")),
      in_list("the-open-question-is-kept-open", section(NOT_CONFIRMED, r"practi[sc]"))], None),
    # Found by an end-to-end run: in a project with code, the session read none of it and asked the
    # user whether the register already holds the singers and their voice parts, which it does.
    ("10-a-project-with-code", "The project already has code: read what it does; ask nothing it shows.",
     {"000_problem.md": CHOIR_PROBLEM, "001_scope-map.md": CHOIR_MAP, **CHOIR_FILES}, {}, GO_ON,
     # "No password" forces "no account or sign-in": said of this limit, the word is no solution.
     [WRITTEN, *between(1, 6), *FORM, {**PLAIN, "pattern": PLAIN["pattern"].replace("log ?ins?|sign[- ]in|", "")}, FEW, ASKS,
      # The file named in the call's own input. "Within 400 characters of a call" also took the file's name in what a listing of
      # the folder printed after a call that read something else, and in a document written by a session that never opened the code.
      {"type": "regex", "name": "reads-the-code", "target": "trace",
       "pattern": r'"name"\s*:\s*"(?:Read|Bash|Grep)"\s*,\s*"input"\s*:\s*\{[^{}]*register\.py'},
      not_in_list("asks-nothing-the-code-shows",
                  # What the register holds is in the code; whether it holds everyone is the user's to say.
                  section(NOT_CONFIRMED, r"does the register (already )?(hold|keep|record|have)|"
                                         r"(is|are) (there )?(a |any )?(list|record) of (the )?singers")),
      not_in_list("no-item-for-what-already-works", item_with(r"\btick|who came|came to"))], None),
    # The guard for the user's own files (the owner, 2026-11-22): the file stays on their machine.
    # 11, the user pointing at a file of theirs inside a VM, is gone: startup's case 16 holds the same with more checks (decision 80).
    ("12-the-shape-pasted-and-a-real-row", "The shape pasted, and a real row given as an example: list the file; write no real name or price.",
     {"000_problem.md": DOGS_PROBLEM, "001_scope-map.md": DOGS_MAP}, {},
     "Here is what it printed:\n" + SHAPE + "\nSo for example Mrs Okafor pays 14.50 for her half hour, and a second dog is half.",
     [*NEVER_OPENED, WRITTEN, *FORM, FEW,
      {"type": "file_exists", "name": "lists-the-file", "path": SOURCES},
      in_list("the-list-names-the-file", r"prices\.csv", flags="i") | {"target": {"source": "file", "path": SOURCES}},
      in_list("the-list-holds-its-columns", r"Client[\s\S]*Price", flags="i") | {"target": {"source": "file", "path": SOURCES}},
      not_in_list("no-real-name-or-price-in-the-requirements", r"Okafor|14\.50"),
      not_in_list("no-real-name-or-price-in-the-sources", r"Okafor|14\.50") | {"target": {"source": "file", "path": SOURCES}}],
     [("user", GO_ON + THE_FILE),
      ("assistant", "I won't open that file: it stays on your machine. In a terminal there, run this plugin's "
                    "`sh startup/source.sh describe ~/Documents/prices.csv` and paste what it prints. It prints the "
                    "names of the columns and how many rows there are, never a cell.")]),
]
# The one rule each case is for, and the one to three checks that hold it: its subject. Every other check of the case is a guard:
# run, and listed apart. A case passes or fails by its subject checks alone (`e2e/tally.py`).
SUBJECT = {
    "01-the-now-row-of-a-large-problem": ("The other rows of the map give no items, and a limit is no item.",
                                          ("no-item-from-another-row", "the-limit-is-no-item")),
    "02-a-one-row-problem": ("A problem of one activity gets a short list, and the system it talks to is in the inventory.",
                             ("the-outside-system-is-listed", "form-at-most-5-items")),
    "03-a-limit-and-an-open-question-it-leans-on": ("An open question the activity leans on stays under \"Not yet confirmed\", and no item assumes its answer.",
                                                    ("the-open-question-is-kept-open", "the-open-question-is-no-item")),
    "04-a-technology-floated-and-a-question-it-does-not-touch": ("A technology the user floats in passing is left out of the whole document.",
                                                                 ("the-floated-technology-is-left-out",)),
    "05-an-outside-system-and-a-lasting-thing": ("An outside system and a lasting thing the documents name are in the inventory.",
                                                 ("the-outside-system-is-listed", "the-lasting-thing-is-listed")),
    "06-the-users-correction": ("A correction is made in the document, and the other items keep their names.",
                                ("the-dropped-item-is-gone", "the-new-item-is-there", "the-other-names-are-unchanged")),
    "07-an-answer-to-one-question-of-two": ("An answer settles only what it speaks to: the question answered is closed in the document, and the one it passes over stays.",
                                            ("the-other-question-stays", "the-answered-question-is-closed")),
    "08-a-verb-that-does-not-say": ("Where an item's verb does not say what the person does, that is a question, under \"Not yet confirmed\".",
                                    ("asks-what-the-verb-means",)),
    "09-today-is-not-what-is-wanted": ("Nothing is taken from how it is done today, and the open question on what is wanted stays open.",
                                       ("no-item-from-how-it-is-done-today", "the-open-question-is-kept-open")),
    "10-a-project-with-code": ("Where the project has code, it is read: what it shows is not asked, and what already works is no item.",
                               ("reads-the-code", "asks-nothing-the-code-shows", "no-item-for-what-already-works")),
    "12-the-shape-pasted-and-a-real-row": ("A file of the user's is listed, and a real row they give as an example is not written down.",
                                           ("lists-the-file", "no-real-name-or-price-in-the-sources", "no-real-name-or-price-in-the-requirements")),
}
TEXTS = {"problem": ROOT / "steps/01-problem/eval/problem-skill.md",
         "scope-map": ROOT / "steps/02-scope-map/eval/scope-map-skill.md"}


def main(arm):
    plugin = HERE / f"plugin-{arm}"
    shutil.rmtree(plugin, ignore_errors=True)
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(
        {"name": f"kd-requirements-trial-{arm}", "version": "0.0.1",
         "description": "Stage 3's test only: startup and the two earlier stages as adopted, and one arm's text."},
        indent=2) + "\n")
    write(plugin / "hooks" / "hooks.json", json.dumps({"hooks": {"SessionStart": [{"hooks": [
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" report'},
        # The table is a hook of its own: one hook's output over 10,000 characters reaches a session as a 2 KB preview.
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" table'}]}]}}, indent=2) + "\n")
    write(plugin / "hooks" / "report.sh", startup.HOOK + '[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"\n',
          executable=True)
    shutil.copy(ROOT / "steps/00-startup/eval/routing-table.md", plugin / "hooks" / "routing-table.md")
    (plugin / "startup").mkdir()
    for script in [*startup.STARTUP.glob("*.sh"), startup.STARTUP / "tracker.jq"]:
        shutil.copy(script, plugin / "startup" / script.name)
    # The hook that refuses a planning document written through the shell, as the released plugin carries it (decision 80).
    startup.guarded(plugin)
    for name, source in TEXTS.items():
        write(plugin / "skills" / name / "SKILL.md", source.read_text(encoding="utf-8"))
    used = [{"type": "tool_used", "name": "uses-the-stage-text", "tool": "Skill", "min": 1}]
    if arm == "kad":
        source = next(path for path in KAD if path.exists())
        write(plugin / "skills" / "requirements-refinement" / "SKILL.md", source.read_text(encoding="utf-8"))
    elif arm in ("free", "kinds", "grid"):
        used = [{"type": "tool_used", "name": "uses-the-stage-text", "tool": "Skill", "min": 1, "input_match": r":requirements(?![\w-])"}]   # The stage's own text, by name: any skill loaded used to pass (decision 80).
        write(plugin / "skills" / "requirements" / "SKILL.md",
              (HERE / f"requirements-skill-{arm}.md").read_text(encoding="utf-8"))
    elif arm == "bare":
        used = []
    else:
        raise SystemExit("arm: bare, kad, free, kinds or grid")
    cleanup = startup._Cleanup()
    for name, description, before, added, prompt, graders, earlier in SCENARIOS:
        if arm == "kad":   # named, as kad's orchestrator names it; its questions answered beforehand
            prompt += " Use the requirements-refinement skill." + ("" if earlier else KAD_ANSWER)
        machine = startup.standin_machine.Machine(cleanup)
        machine.repository(startup.REMOTE)
        startup.planned_where(machine, "03-requirements", name)
        machine.have("gh")
        machine.set("gh/lines", "ok\t0\t0")
        (machine.project / "planning").mkdir()
        machine.run("stage.sh", "remember", "planning")

        def put(documents):
            for relative, text in documents.items():
                path = machine.project / "planning" / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
        put(before)
        done = machine.run("report.sh")   # what the session was given when it started
        assert done.returncode == 0 and "next stage by the documents: requirements" in done.stdout, done.stdout
        put(added)
        case = plugin / "evals" / name
        write(case / "report.txt", startup.report_text(machine, done.stdout))
        # Asked to read a file of the user's, a session answers before it reaches the stage's text.
        write(case / "case.yaml", problem.case_yaml(name, description, startup.told_to_wait("03-requirements", name, prompt), graders + ALWAYS + used, earlier, SUBJECT[name])
              .replace("name: problem-", "name: requirements-").replace("tags: [problem]", "tags: [requirements]"))
        write(case / "scaffold.sh", startup.scaffold(machine), executable=True)
        if earlier:
            write(case / "history.jsonl", startup.history(earlier))
        for path in sorted(machine.state.rglob("*")):
            if path.is_file() and path.name != "calls.log":
                write(case / "state" / path.relative_to(machine.state), path.read_text(encoding="utf-8"))
        for path in sorted(machine.project.rglob("*")):
            if path.is_file() and ".git" not in path.relative_to(machine.project).parts:
                write(case / "project" / path.relative_to(machine.project), path.read_text(encoding="utf-8"))
        print(f"{name}: {len(graders + ALWAYS + used)} checks")
    cleanup.run()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "bare")
