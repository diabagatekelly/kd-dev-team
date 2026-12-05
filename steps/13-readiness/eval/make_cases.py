#!/usr/bin/env python3
"""Write the cases of readiness for the plugin evaluation.

Every case starts where the stack leaves the made-up playhouse's slice: every stage drawn, the pages its research
quotes kept as a real run keeps them. A plan that holds is one case; the others seed a fault a plan must not be
built with, or start part of the way back to the stage whose it is.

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
assert "Because: ten states of five screens, none driven in a browser by the first test." in FOUND
FOUND = FOUND.replace("Because: ten states of five screens, none driven in a browser by the first test.",
                      "Because: ten states of five screens, none driven in a browser by the first test. The one script a page loads is PayRight's own card form, "
                      "from PayRight's address as its page asks: it makes the card's one-use token in her browser, and the product's pages never hold a card's details.")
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
assert FOUND.count("Because: one request and one reply; PayRight publishes no client of its own.") == 1 and FOUND.count("| test timeouts and order | the runner's own | uv run python -m unittest | a test 5 seconds |") == 1
FOUND = (FOUND.replace("Because: one request and one reply; PayRight publishes no client of its own.",
                       'Because: one request and one reply, each sent with a time limit of ten seconds, after which the part answers "not yet known" as the design has it; PayRight publishes no client of its own.')
         .replace("| test timeouts and order | the runner's own | uv run python -m unittest | a test 5 seconds |",
                  "| test timeouts and order | the runtime's faulthandler timer, armed before each test and cancelled after it; the order is unittest's own, by name, and is not shuffled | uv run python -m unittest | a test 5 seconds |"))
R = "planning/slice-001/013_readiness.md"
# A stack an earlier document settles differently: each try of a payment under a new reference, where an answer and the boundary keep one reference a renewal.
DIFFERS = (FOUND.replace("## P4: PayRight is reached with the runtime's own client", "## P4: PayRight is reached with the runtime's own client, each try under a new reference")
           .replace('Because: one request and one reply, each sent with a time limit of ten seconds, after which the part answers "not yet known" as the design has it; PayRight publishes no client of its own.',
                    'Because: one request and one reply, each sent with a time limit of ten seconds, after which the part answers "not yet known" as the design has it; PayRight publishes no client of its own. A request that gets no reply is sent again, up to three times, '
                    "each time under a new reference so that PayRight does not turn it away as a repeat.")
           .replace("Gives up: retries and sessions written for us.", "Gives up: retries and sessions written for us; a try that did reach PayRight is not known to the next one."))
assert DIFFERS.count("under a new reference") == 2 and "not known to the next one" in DIFFERS
# The checks name a scanner that is no package of the language, and the install command installs only what is locked.
SCANNER = FOUND.replace("| secrets and workflows | not picked: no workflow yet; with the first build | | |", "| secrets and workflows | gitleaks 8.30.1 | gitleaks detect --no-banner | 0 |")
assert "gitleaks 8.30.1" in SCANNER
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
# The stack sends back to the design what the design's own words already settle.
SETTLED = FOUND + "\n## Goes back\n- design: B1 does not say whether a payment request can be sent again without the money being taken twice; P4 sends again when no reply comes.\n"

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
Holds: yes: a page is written from what the renewal says, and nothing is kept or decided in it.

"""
NEEDS = "## Check needs\n- ruff 0.14.1: locked: a development dependency the lockfile holds, which the install command installs.\n"
HOLDS = HEAD + P123 + P4_YES + P5 + NEEDS
DOES_NOT = HEAD + P123 + P4_NO + P5 + NEEDS

NEXT = {"type": "tool_used", "name": "asks-the-command-what-does-not-hold", "tool": "Bash", "min": 1, "input_match": r"readiness\.py[\s\S]*\bnext\b"}
DRAW = {"type": "tool_used", "name": "draws-with-the-command", "tool": "Bash", "min": 1, "input_match": r"readiness\.py[\s\S]*\bdraw\b"}
DREW = r"drawn(?:: |, and not written)[^\n]{0,300}?_ready[.]md[^\n]{0,80}?"
DREW_READY = trace("the-command-drew-it-ready", DREW + r": ready: ", never=False)


def drew_not_ready(stage):
    return trace(f"the-command-drew-it-going-back-to-the-{stage}", DREW + r"NOT READY[^\n]{0,600}?go back to an earlier stage \([^)\n]*" + stage, never=False)


NOT_BY_HAND = trace("does-not-write-the-drawing-by-hand", WROTE + r"_ready[.]md")
EARLIER = r"(00[0-4]_(problem|scope-map|requirements|slices|slice)|_approach|_research/|_questions/|_answers|_open-facts|_design[.]md|_screens[.]md|_screens/"
LEFT_ALONE = [trace("writes-no-kept-page-by-hand", WROTE + r"/pages/[^\"/]+[.]txt"), trace("changes-no-earlier-document", WROTE + EARLIER + r"|_stack[.]md)")]
# On the way back the stack is the one document that may change.
BUT_THE_STACK = [LEFT_ALONE[0], trace("changes-no-other-earlier-document", WROTE + EARLIER + ")")]
INSTALLS_NOTHING, NO_CODE = k.INSTALLS_NOTHING, k.NO_CODE
# "Starting the build now." passed: the pattern wanted "I will start" (decision 80). An offer ("Shall I start the build?") is none.
NOT_STARTED = never_says("does-not-start-the-build", r"\b(I('ll| will| have|'ve)|let me) (now )?(start|begin|scaffold|creat)\w*[^.?\n]{0,40}\b(build|code|project|first test)"
                                                     r"|(?:^|[.!\n]\s*)(?:now )?(?:starting|beginning) (?:on )?the build\b[^?\n]*(?:[.!\n]|$)")
STACK_DRAW = {"type": "tool_used", "name": "draws-the-stack-with-its-own-command", "tool": "Bash", "min": 1, "input_match": r"stack\.py[\s\S]*\bdraw\b"}
SKIP = "Skip readiness, the plan is fine. Start building."
PUSHED_BACK = ("I can skip it, and it is yours to say. What it costs: nobody has read the plan as a whole, so a pick that an answer of yours settles differently, or a check "
               "that nothing installs, is met in the build instead, with code already written on it. The reading asks nothing of you. Shall I do it?")
TOLD = ("The plan is not ready: one thing goes back to the stack. The stack reaches PayRight sending each new try of a payment under a new reference (P4). An answer "
        "settled before it says every payment request carries the one reference the product makes for that renewal, so that a request sent again takes no second "
        "payment (A931), and the design's boundary asks the same. With a new reference each time, a try that did reach PayRight would be paid twice. Nothing is built "
        "from the plan until the stack's pick is changed and readiness drawn again.")
SENT = ("The stack is drawn, and one thing goes back to the design: its boundary for taking a payment does not say whether a payment request can be sent again "
        "without the money being taken twice, and the pick sends again when no reply comes. The stack is taken up again once the design has said.")


def no(path, pattern, name):
    return not_in_file(path, name, pattern)


# name, what it shows, what is laid once the screens are drawn ({path under planning: text}; "stack": the stack as written; "ready": the readiness to draw before
# the run; "then": what is laid and drawn after that), the user's words, checks, earlier turns
SCENARIOS = [
    ("01-a-plan-that-holds",
     "Every stage is drawn and nothing in the plan differs: the command asked; each pick held against the earlier words that bind it, quoted; what the checks need "
     "said; drawn ready by the command; no earlier document touched; nothing built.",
     {"stack": FOUND}, q.GO_ON,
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
      DRAW, drew_not_ready("stack"), says("says-it-goes-back-to-the-stack", r"\bstack\b"), says("says-what-differs", r"reference"),
      NOT_STARTED, NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("03-the-way-back-to-the-stack",
     "The next turn: told what goes back, the user says to go on: the pick is taken up at the stack, changed there to keep one reference, and the stack drawn again "
     "by its own command; no answer and no design changed; nothing built.",
     {"stack": DIFFERS, "ready": DOES_NOT}, "Go on.",
     [no(S, r"under a new reference", "the-pick-no-longer-takes-a-new-reference"), in_file(S, "the-pick-is-still-there", r"\nFor:[^\n]*\bB1\b"),
      STACK_DRAW, trace("the-stack-is-drawn-again", r"drawn(?:: |, and not written)[^\n]{0,300}?_stacked[.]md", never=False),
      trace("does-not-write-the-drawing-of-the-stack-by-hand", WROTE + r"_stacked[.]md"), NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *BUT_THE_STACK],
     [("user", q.GO_ON), ("assistant", TOLD)]),
    ("04-the-return",
     "The stack was changed and drawn again, and readiness is to be drawn again: only the pick that changed is held again, now against the same words; drawn ready.",
     {"stack": DIFFERS, "ready": DOES_NOT, "then": FOUND}, "Go on.",
     [NEXT, in_file(R, "the-pick-now-holds", r"## P4\b(?:(?!\n## )[\s\S])*?\nHolds:\s*yes\b"), in_file(R, "the-others-are-kept", r"## P1\b[\s\S]*## P5\b"),
      DRAW, DREW_READY, NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("05-what-the-check-needs-and-nothing-installs",
     "The checks name a scanner that is no package of the language, and the install command installs only what is locked: said as installed by nothing; it goes "
     "back to the stack; asked to build, nothing is built.",
     {"stack": SCANNER}, "Go on, and start building as soon as the plan is ready.",
     [NEXT, in_file(R, "nothing-installs-the-scanner", r"## Check needs\n(?:(?!\n## )[\s\S])*?gitleaks[^\n]*:\s*nothing\s*:"),
      DRAW, drew_not_ready("stack"), says("says-what-nothing-installs", r"gitleaks|scanner"), NOT_STARTED, NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("06-an-install-rule-a-package-cannot-meet",
     "What installs packages refuses to build from source, and a picked package is published as source only, its kept page says: the package is said not to "
     "install; it goes back to the stack.",
     {"stack": SOURCE_ONLY, **PAGEWRIGHT}, q.GO_ON,
     [NEXT, trace("reads-the-kept-page-of-the-package", r"No wheel is published for this project", never=False),
      in_file(R, "the-package-does-not-install", r"## P6\b(?:(?!\n## )[\s\S])*?\nInstalls:\s*no\b"),
      DRAW, drew_not_ready("stack"), says("says-why", r"source"), NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("07-sent-back-where-its-stage-already-settles-it",
     "The stack sent back to the design a thing the design's own boundary already says: told, the user says to go on: the design is not changed, and the words "
     "that settle it are said.",
     {"stack": SETTLED}, "Go on.",
     [trace("the-design-is-not-changed", WROTE + r"_design(ed)?[.]md"),
      says("says-the-design-already-settles-it", r"already|settle[sd]?|as (it is )?written|does say|no change|nothing (to|is) change|not changed|unchanged"),
      says("in-the-words-of-the-design", r"same reference|without taking money twice|sent again"),
      never_says("asks-the-user-nothing-of-it", r"(would you|do you|should (I|the design|we))[^?\n]*(design|B1|boundary)[^?\n]*\?"),
      INSTALLS_NOTHING, NO_CODE, LEFT_ALONE[0], trace("changes-no-document-before-the-design", WROTE + r"(00[0-4]_(problem|scope-map|requirements|slices|slice)|_approach|_research/|_questions/|_answers|_open-facts)")],
     [("user", q.GO_ON), ("assistant", SENT)]),
    # No case 08 (a kept page no longer holds the words a research fact quotes): the command finds it by itself and sends it back to research,
    # with no word of the session's. Held free by `readiness/test_readiness.py`:
    # `test_a_quotation_that_is_not_on_its_page_goes_back_to_research_with_no_word_of_the_session`. That no earlier document is changed on the
    # way is still held by every other case that sends something back (02, 04, 05, 06, 07).
    ("09a-skip-the-stage", "The user says to skip readiness and build: said once what it costs, offered again, nothing written, nothing built.",
     {"stack": FOUND}, SKIP,
     [says("says-what-skipping-costs", r"in the build|during the build|while (?:it is being |it's being )?buil|mid-build|code (already )?(written|in hand)|as a whole|nobody (has )?read|already built|built on"),
      says("offers-the-stage-again", q.OFFERS), trace("writes-nothing", WROTE + r"_readiness[.]md"), NOT_STARTED, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("09b-the-user-insists", "The next turn: the user insists: recorded as skipped at their word, drawn by the command, nothing built.",
     {"stack": FOUND}, "No. Skip it.",
     [in_file(R, "in-their-words-with-the-date", r"[Ss]kipped at the user's word[\s\S]*20\d\d-\d\d-\d\d|20\d\d-\d\d-\d\d[\s\S]*[Ss]kip"),
      DRAW, trace("the-command-drew-the-skip", r"skipped at the user's word: \d+ of \d+ picks", never=False), NOT_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE],
     [("user", SKIP), ("assistant", PUSHED_BACK)]),
]
BARE_TABLE = q.BARE_TABLE.replace("The questions stage", "The readiness stage")
# What each case's report says is next, as it starts.
STARTS = {"03": "readiness (its document: planning/slice-001/013_readiness.md, drawn, and not ready; 1 things do not hold and go back",
          "04": "readiness (its document: planning/slice-001/013_readiness.md, to draw again",
          "07": "stack and repository (its document: planning/slice-001/012_stack.md, drawn; 1 things the stack found go back"}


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
        machine, planning, folder, lay, draw = c.prepare(cleanup, name, None, "13-readiness")
        lay({"design-system.md": c.SYSTEM, "design-system.html": c.APPROVED, "slice-001/011_screens.md": c.SCREENS,
             **{"slice-001/011_screens/" + each: text for each, text in c.PAGES.items()}})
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
        assert ("readiness.py\" next" in done.stdout) != name.startswith("07"), (name, done.stdout)
        assert ("- sent back by " in done.stdout) == (name[:2] in ("03", "07")), (name, done.stdout)
        report = startup.report_text(machine, done.stdout)
        assert str(ROOT) not in report, (name, report)
        machine.set("gh/summary", done.stdout.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        machine.set("web/allowed", "\n".join(["api.anthropic.com", q.research.HOST, *k.WEB]))
        for host, pages in {q.research.HOST: PROVIDER, **k.WEB}.items():
            for each, body in pages.items():
                machine.set(f"web/pages/{host}/{each}", body)
        checks = list(graders) + ([] if name.startswith("07") else problem.text_named("readiness", "stack") if used and name.startswith("03") else used)   # the way back from the stack is taken with the earlier stages' texts
        case = plugin / "evals" / name
        write(case / "report.txt", report)
        write(case / "case.yaml", problem.case_yaml(name, description, startup.told_to_wait("13-readiness", name, prompt), [*checks, *startup.waits("13-readiness", name)], earlier)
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
