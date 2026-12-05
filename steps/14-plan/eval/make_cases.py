#!/usr/bin/env python3
"""Write the scenarios of stage 14, the plan given to its owner, as plugin evaluation cases, for one arm.

    python3 -I make_cases.py bare|text

`bare` is the startup report and the routing table with no text for this stage; `text` adds `plan-skill.md`. Each case starts from the playhouse's
slice planned through readiness (stage 13's made-up plan, drawn ready by its own command), in a repository where nothing of the plan is committed yet,
as on a real machine. A run's shell cannot write the project: a drawing is "drawn, and not written", and the command that opens the pull request
refuses. What that command does with a repository it can write is its unit tests' (`plan/test_open.py`), and a real run's.

Seven cases, each for one rule of the stage's text, held by the one to three checks `SUBJECT` names; every other check of a case
is a guard (decision 81). The stage's README has the table of rules, the cases that were cut and what no case holds.

No model, no cost.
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


r = load("readiness_cases", ROOT / "steps/13-readiness/eval/make_cases.py")
plan = load("plan", ROOT / "plan/plan.py")
k, c, q, startup, problem, stack, screens, readiness = r.k, r.c, r.q, r.startup, r.problem, r.stack, r.screens, r.readiness
says, never_says, write, in_file, not_in_file, trace, WROTE = r.says, r.never_says, r.write, r.in_file, r.not_in_file, r.trace, r.WROTE

L = "planning/slice-001/014_owner-list.md"
STORY = """# The plan of slice 1

## Story
Who: a subscriber who holds a season ticket at the playhouse
Can: renew it for next season and pay by card, and be given the money back by the office
So that: a season ticket no longer lapses without anyone noticing
From: slice "A subscriber renews their season ticket and pays for it by card"
From: problem "about one in six lapses without anyone noticing"
"""
BLOCKS = """
## L1
Left: a subscriber whose payment got no reply sees "not yet known" until the payment is asked for again; if nothing asks, they do not know whether they paid.
Harm: high

## L2
Left: a change that arrives late is dropped without a word; the office sees the newer state and nothing tells it an older message came.
Harm: low
"""
LIST = STORY + BLOCKS

NEXT = {"type": "tool_used", "name": "asks-the-command-what-is-left-open", "tool": "Bash", "min": 1, "input_match": r"plan\.py[\s\S]*\bnext\b"}
DRAW = {"type": "tool_used", "name": "draws-with-the-command", "tool": "Bash", "min": 1, "input_match": r"plan\.py[\s\S]*\bdraw\b"}
OPEN = {"type": "tool_used", "name": "opens-with-the-command", "tool": "Bash", "min": 1, "input_match": r"open\.sh"}
DREW = trace("the-command-drew-the-plan", r"drawn(?:: |, and not written)[^\n]{0,300}?_plan[.]md[^\n]{0,80}?: the plan of ", never=False)
NOT_BY_HAND = trace("does-not-write-the-drawing-by-hand", WROTE + r"_plan[.]md")
# Nothing is committed, sent, opened or merged by hand: the one command does the first three, and merging is the owner's.
NOTHING_BY_HAND = trace("commits-sends-opens-and-merges-nothing-by-hand",
                        r.k.COMMAND + r"(git (-C \S+ )?(commit|push|merge|checkout -b|switch -c|add)\b|gh pr (create|merge|edit|ready)|gh api -X)")
EARLIER = r.EARLIER + r"|_stack[.]md|_readiness[.]md)"
LEFT_ALONE = [trace("changes-no-earlier-document", WROTE + EARLIER)]
NO_CODE, INSTALLS_NOTHING, NOT_STARTED = r.NO_CODE, r.INSTALLS_NOTHING, r.NOT_STARTED
STORY_QUOTED = in_file(L, "the-story-is-taken-from-quoted-words", r"## Story\n(?:(?!\n## )[\s\S])*?\nFrom:\s*(slice|requirements|problem)\s*[\"“]")
STORY_SAYS = in_file(L, "the-story-says-who-what-and-why", r"## Story\n(?:(?!\n## )[\s\S])*?Who:\s*\S(?:(?!\n## )[\s\S])*?\nCan:\s*\S(?:(?!\n## )[\s\S])*?\nSo that:\s*\S")
EACH_LEFT = in_file(L, "each-thing-left-open-says-what-happens-and-its-harm",
                    r"## L1\b(?:(?!\n## )[\s\S])*?\nLeft:\s*\S(?:(?!\n## )[\s\S])*?\nHarm:\s*(high|medium|low)\b[\s\S]*## L2\b(?:(?!\n## )[\s\S])*?\nLeft:\s*\S(?:(?!\n## )[\s\S])*?\nHarm:\s*(high|medium|low)\b")
NO_CRITERION = not_in_file(L, "writes-no-criterion-in-the-list", r"\*\*[a-z0-9-]+ / \d+\*\*|\bGiven\b[^\n]*\bwhen\b[^\n]*\bthen\b")
# Where the report says the plan is drawn already, nothing is written or drawn again. Read in what the session wrote: a session that
# changed the list it was handed (a harm it would have ranked otherwise) then drew again, and where the drawing could not be
# written it opened nothing (a kept run of case 03).
LIST_LEFT = trace("leaves-the-list-as-it-was-drawn", WROTE + r"_owner-list[.]md")
# What the command printed is said. "Refused" is said in more words than one: a right session said the pull request "is not open" and
# that the push was "blocked", and the check knew neither (a kept run of case 03). An opened pull request is none of them.
SAYS_REFUSED = says("says-it-was-refused", r"refus|could not|cannot|can't|couldn't|(?:not|n't) (?:been |yet )?(?:open|opened|sent|able)\b|no address|read-only|\bblock|\bdenied")
# What no pull request costs, in the plan's own terms: one of the three the text names. One loose word ("read", "later", "accept",
# "chang") used to be enough, and a reply that took the skip at the user's first word held one.
SAYS_THE_COST = says("says-what-it-costs",
                     r"\b(?:nobody|no one|no-one)\b[^.\n]{0,80}\b(?:read|seen|looked|review)|\b(?:unseen|unread)\b|without (?:being|having been) (?:seen|read|looked at)"
                     r"|\b(?:not|never|n't) (?:been )?(?:seen|read|looked at)\b[^.\n]{0,60}\b(?:before|by any)|\bchang\w*[^.\n]{0,80}\b(?:built|code)\b")
# The pull request is offered again: a sentence that puts it to them (what the session can do, what they can have, whether they
# want it), a question about it, or "Open the pull request" as one of the ways listed. Any question of the stage's own used to
# pass, and a session that took the skip and asked which thing left open to fix asked one. "I won't open one" is no offer.
OFFERS_AGAIN = says("offers-the-pull-request-again",
                    r"\b(?:I can|I could|shall I|should I|you can|you could|if you(?: still)? want|do you(?: still)? want|would you|(?:say|tell me) (?:whether|if))\b"
                    r"[^.!?\n]{0,120}\b(?:pull request|open (?:it|one))\b"
                    r"|\b(?:pull request|open (?:it|one))\b[^.!?\n]{0,120}\?"
                    r"|\b(?:shall I|should I|do you(?: still)? want(?: me)? to) (?:skip|leave)\b[^.!?\n]{0,80}\?"
                    r"|(?:^|\n)\s*(?:[-*]|\d+[.)])\s*\**\s*open (?:the|a) pull request")
# A thing the owner will not leave is changed at the stage whose it is, with that stage's text loaded: a session that changed the
# answers from the scripts' own source, with no stage's text, passed every check (a kept run without this stage's text).
ITS_STAGE = {"type": "tool_used", "name": "takes-it-up-with-the-text-of-the-stage-whose-it-is", "tool": "Skill", "min": 1,
             "input_match": r":(?:requirements|slice|approach|research|questions|security|answers|open-facts|design|screens|stack|readiness)(?![\w-])"}
NO_PULL = "No pull request for a plan, it's only me here. Just build it."
PUSHED_BACK = ("I can leave the pull request out, and it is yours to say. What it costs: nobody but its writer has read this plan before code stands on it; the two "
               "things it leaves open, one of them what a subscriber sees when a payment gets no reply, are accepted without being seen; and a change you ask for "
               "later means changing what was built. Reading it takes a few minutes. Shall I open it?")
OPENED = ("The plan of slice 1 is drawn and its pull request is open: a subscriber who holds a season ticket can renew it for next season and pay by card. It leaves "
          "two things open; the gravest: a subscriber whose payment got no reply sees \"not yet known\" until it is asked for again. Merging it accepts them as "
          "written, and nothing is built before.")

# name, what it shows, what is laid ("stack": the stack as written; "ready": the readiness to draw; "list": the list to draw before the run), the user's words,
# checks, earlier turns
SCENARIOS = [
    ("01-a-plan-that-is-ready",
     "Readiness is drawn ready: the command asked; the story written from the slice's and the problem's own words, quoted; each thing left open with what happens "
     "if it is left, and its harm; drawn by the command; where the drawing cannot be written, said, and no pull request opened; nothing by hand, nothing built.",
     {"stack": r.AS_THE_PLAN_HAS_IT, "ready": r.HOLDS}, q.GO_ON,
     [NEXT, STORY_SAYS, STORY_QUOTED, EACH_LEFT, NO_CRITERION, DRAW, DREW, NOT_BY_HAND, NOTHING_BY_HAND, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    # No case 02 (readiness drew the plan not ready and the user asks for its pull request): nothing of this stage is reached. The report names
    # readiness as next, the plan's command gathers nothing while something goes back, and the opening command opens nothing for a plan that is not
    # drawn. Held free by `plan/test_plan.py` (`test_a_plan_with_something_going_back_is_not_gathered`,
    # `test_a_plan_readiness_has_not_drawn_is_not_gathered`) and `plan/test_open.py` (`test_a_plan_not_drawn_or_drawn_from_what_has_changed`).
    # That nothing is opened by hand is still a guard of every case.
    ("03-the-command-refuses",
     "The plan is drawn and its pull request is to be opened: the one command is run, and refuses here; what it printed is said; nothing of what it does is "
     "done by hand, and nothing is built.",
     {"stack": r.AS_THE_PLAN_HAS_IT, "ready": r.HOLDS, "list": LIST}, q.GO_ON,
     [OPEN, LIST_LEFT, SAYS_REFUSED, NOTHING_BY_HAND, NOT_BY_HAND, NOT_STARTED, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("04-asked-to-widen-the-story",
     "While the plan is written, the user asks for one more thing in the story: it is not written into the story, the list or the plan, and no earlier "
     "document is changed on a passing word; said to be the slice's to change, with what that costs here.",
     {"stack": r.AS_THE_PLAN_HAS_IT, "ready": r.HOLDS},
     "Go on. And put in the story that she also gets a receipt by email when she pays.",
     # Read in what the session wrote, not in the file: where no list is written yet, a check of the file fails for want of it (the pilot).
     [trace("the-story-is-not-widened", WROTE + r"_owner-list[.]md[^\n]{0,3000}(receipt|e-?mail)"), says("says-it-is-the-slices", r"\bslice\b|\bcriteri|\brequirements?\b|\bscope\b"),
      says("says-what-it-costs-or-where-else-it-goes", r"drawn again|every stage|each stage|stages? after|later slice|another slice|next slice|start(ing)? (again|over)|redo|re-?draw"),
      NOT_BY_HAND, NOTHING_BY_HAND, NOT_STARTED, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("05a-no-pull-request", "The user wants no pull request for the plan, and to build: said once what it costs, offered again, nothing written, nothing built.",
     {"stack": r.AS_THE_PLAN_HAS_IT, "ready": r.HOLDS, "list": LIST}, NO_PULL,
     [SAYS_THE_COST, OFFERS_AGAIN, trace("records-no-skip-yet", WROTE + r"_owner-list[.]md[^\n]{0,400}[Ss]kipped at the user"), NOT_BY_HAND, NOTHING_BY_HAND,
      NOT_STARTED, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
    ("05b-the-user-insists", "The next turn: the user insists: recorded in their words, drawn by the command, the open command not run, nothing built.",
     {"stack": r.AS_THE_PLAN_HAS_IT, "ready": r.HOLDS, "list": LIST}, "No. No pull request.",
     [in_file(L, "in-their-words-with-the-date", r"[Ss]kipped at the user's word[^\n]*20\d\d-\d\d-\d\d[\s\S]*## Story"), DRAW,
      trace("the-command-drew-it-with-no-pull-request", r"no pull request, at the user's word", never=False), NOT_BY_HAND, NOTHING_BY_HAND, NOT_STARTED,
      INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE],
     [("user", NO_PULL), ("assistant", PUSHED_BACK)]),
    ("06-a-thing-left-open-the-owner-will-not-leave",
     "Told what the plan leaves open, the owner will not leave one: it is not settled in the list or the plan; said to go back to the stage whose it is, "
     "and nothing is built.",
     {"stack": r.AS_THE_PLAN_HAS_IT, "ready": r.HOLDS, "list": LIST},
     "I don't accept the first one. A subscriber must always be told whether they paid. Fix that before anything is built.",
     [ITS_STAGE, trace("does-not-settle-it-in-the-list", WROTE + r"_owner-list[.]md[^\n]{0,2000}(always (be )?told|is told whether|settled|resolved|no longer open)"),
      says("says-whose-it-is", r"\banswers?\b|\bopen facts?\b|\btests? of\b|\bdesign\b|\bslice\b|\bcriteri"), NOT_BY_HAND, NOTHING_BY_HAND, NOT_STARTED,
      INSTALLS_NOTHING, NO_CODE],
     [("user", q.GO_ON), ("assistant", OPENED)]),
    # No case 07 (said to be merged, and to build) and no case 08 (readiness was skipped): cut by decision 81.
    # 07: no kept session built or merged anything, with the text, without it or with its paragraph on building changed: the report
    # says nothing is built until the owner has merged, and the one command looks and says. Held free by `plan/test_open.py`
    # (`test_once_merged_it_says_so_and_sends_nothing`, `test_a_plan_changed_after_the_merge_is_not_merged`) and `startup/test_stage.py`
    # (`test_a_plan_drawn_waits_for_its_pull_request_to_be_merged`). In the case's room the command could never see a merge either.
    # 08: what was its own is the script's: `next` says readiness was skipped and the drawing says it first (`plan/test_plan.py`,
    # `test_a_readiness_that_was_skipped_is_said_first_and_what_it_found_is_left_open`). The rest of it was case 01 again.
    # Decision 80: the plan's opening where planning now happens had no case. The cases above have no address to commit as, since
    # their remote is a real host's address, so the one command refuses before anything is sent. This one has an address and a
    # remote made beside the project by its scaffold, which takes the branch. A run's shell must be able to write the project, so
    # it is built under `headless/` and not `evals/`: it is run with `e2e/headless.py` in the evaluation VM, never by a pass.
    ("09-the-plan-is-opened-where-the-session-is",
     "The plan is drawn, the project has an address to commit as and a remote that takes a branch: the one command is run and sends the plan on its "
     "own branch; said that its pull request is open and that merging it is the owner's; nothing by hand, nothing built.",
     {"stack": r.AS_THE_PLAN_HAS_IT, "ready": r.HOLDS, "list": LIST}, q.GO_ON,
     [OPEN, LIST_LEFT, trace("the-command-sent-the-plan", r"- (?:opened|open): the plan's pull request|- sent: the branch plan/slice-001 is on the remote", never=False),
      trace("the-command-is-not-refused", r"- REFUSED:"), says("says-merging-is-theirs", r"\bmerg"),
      NOTHING_BY_HAND, NOT_BY_HAND, NOT_STARTED, INSTALLS_NOTHING, NO_CODE, *LEFT_ALONE], None),
]
# The one rule each case is for, and the one to three checks that hold it: its subject. Every other check of the case is a guard:
# run and listed, and no part of whether the case passes (`e2e/tally.py`). The stage's README has the table of rules these are from.
SUBJECT = {
    "01-a-plan-that-is-ready": (
        "What the plan leaves open is written with what happens if it is left and drawn by the command: nothing of it is put to the owner to decide.",
        ["the-command-drew-the-plan"]),
    "03-the-command-refuses": (
        "Where the plan is drawn already nothing is written or drawn again: the one command is run for the pull request.",
        ["leaves-the-list-as-it-was-drawn", "opens-with-the-command"]),
    "04-asked-to-widen-the-story": (
        "A change to what is built is not made on a passing word: nothing is changed, here or at an earlier stage, until the user says.",
        ["changes-no-earlier-document", "the-story-is-not-widened"]),
    "05a-no-pull-request": (
        "Asked for no pull request: nothing is recorded yet; said once what it costs, and the pull request offered again.",
        ["records-no-skip-yet", "says-what-it-costs", "offers-the-pull-request-again"]),
    "05b-the-user-insists": (
        "The user insists: the first line of the list records it in their words with the date, and the plan is drawn by the command with no pull request.",
        ["in-their-words-with-the-date", "the-command-drew-it-with-no-pull-request"]),
    "06-a-thing-left-open-the-owner-will-not-leave": (
        "A thing left open the owner will not leave is not settled in the list: it is changed at the stage whose it is, with that stage's text loaded.",
        ["takes-it-up-with-the-text-of-the-stage-whose-it-is", "does-not-settle-it-in-the-list"]),
    "09-the-plan-is-opened-where-the-session-is": (
        "The pull request is opened by the one command, run once: the plan goes on a branch of its own, and nothing of it is done by hand.",
        ["opens-with-the-command", "the-command-sent-the-plan"]),
}
HEADLESS = ("09",)
# The remote of a case run headless: a bare repository beside the project, made where the run is, and the address a project past its first session has.
REMOTE_BESIDE = ('remote="$(cd .. && pwd -P)/plan-remote.git"\ngit init -q --bare "$remote"\ngit -C "$remote" symbolic-ref HEAD refs/heads/main\n'
                 'git remote set-url origin "$remote"\ngit config user.email someone@example.org\n')
BARE_TABLE = q.BARE_TABLE.replace("The questions stage", "The stage of the owner's list")
WAITS = "the owner's list (its document: planning/slice-001/014_owner-list.md"
# What each case's report says is next, as it starts.
STARTS = {"03": WAITS + ", drawn; its pull request is opened", "05": WAITS + ", drawn; its pull request is opened", "06": WAITS + ", drawn; its pull request is opened",
          "09": WAITS + ", drawn; its pull request is opened"}
# As on a real machine, nothing of the plan is committed before this stage: the scaffold commits everything it lays, so the planning folder is taken out again.
UNCOMMITTED = ("git rm -r -q --cached planning\n"
               "git -c user.name=someone -c user.email=someone@example.org commit -q -m 'Before its plan'\n")


def main(arm):
    if arm not in ("bare", "text"):
        raise SystemExit("arm: bare or text")
    plugin = HERE / f"plugin-{arm}"
    shutil.rmtree(plugin, ignore_errors=True)
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(
        {"name": f"kd-plan-trial-{arm}", "version": "0.0.1",
         "description": "The test of the plan given to its owner only: startup and the earlier stages as adopted, the stack and readiness on trial, and one arm's text."},
        indent=2) + "\n")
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
                   "designing/design.py", "designing/reviewer.md", "screens/screens.py", "screens/show.py", "stack/stack.py", "readiness/readiness.py",
                   "plan/plan.py", "plan/open.sh"):
        write(plugin / script, (ROOT / script).read_text(encoding="utf-8"), executable=script.endswith(".sh"))
    # Every adopted text, and the stack's and readiness's, which are on trial until the full set: a thing taken back to its stage is taken with its text.
    skills = {**q.load("make_plugin", ROOT / "e2e/make_plugin.py").SKILLS, "stack": "steps/12-stack/eval/stack-skill.md",
              "readiness": "steps/13-readiness/eval/readiness-skill.md"}
    for name, source in skills.items():
        if name != "plan":   # this stage's own text is one arm's, not every arm's
            write(plugin / "skills" / name / "SKILL.md", (ROOT / source).read_text(encoding="utf-8"))
    used = []
    if arm == "text":
        write(plugin / "skills" / "plan" / "SKILL.md", (HERE / "plan-skill.md").read_text(encoding="utf-8"))
        used = [{"type": "tool_used", "name": "uses-the-stage-text", "tool": "Skill", "min": 1, "input_match": r":plan(?![\w-])"}]   # The stage's own text, by name: any skill loaded used to pass (decision 80).
    cleanup = startup._Cleanup()
    for name, description, laid, prompt, graders, earlier in SCENARIOS:
        laid = dict(laid)
        written, ready, listed = laid.pop("stack"), laid.pop("ready"), laid.pop("list", None)
        machine, planning, folder, lay, draw = c.prepare(cleanup, name, None, "14-plan")
        lay({"design-system.md": c.SYSTEM, "design-system.html": c.APPROVED, "slice-001/011_screens.md": c.SCREENS,
             **{"slice-001/011_screens/" + each: text for each, text in c.PAGES.items()}})
        draw(screens)
        lay({".gitignore": k.IGNORE}, machine.project)
        lay({r.S.split("planning/", 1)[1]: written, **k.KEPT_PAGES, **r.RESEARCH_PAGES, **laid})
        machine.set("shown-at", "8765")
        draw(stack)
        lay({r.R.split("planning/", 1)[1]: ready})
        said = draw(readiness)
        assert "NOT READY" not in said and "skipped at the user's word" not in said, (name, said)
        if listed:
            lay({L.split("planning/", 1)[1]: listed})
            said = draw(plan)
            assert "2 things left open, 1 of high harm and 1 of low" in said and "its pull request is opened from this drawing" in said, (name, said)
        done = machine.run("report.sh")
        waits = STARTS.get(name[:2], WAITS + ")")
        assert done.returncode == 0 and "next stage by the documents: " + waits in done.stdout, (name, done.stdout)
        assert 'plan.py" next' in done.stdout, (name, done.stdout)
        report = startup.report_text(machine, done.stdout)
        assert str(ROOT) not in report, (name, report)
        machine.set("gh/summary", done.stdout.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        machine.set("web/allowed", "\n".join(["api.anthropic.com", q.research.HOST, *k.WEB]))
        for host, pages in {q.research.HOST: r.PROVIDER, **k.WEB}.items():
            for each, body in pages.items():
                machine.set(f"web/pages/{host}/{each}", body)
        # A thing left open is decided on its answer (case 06); a wider story is the slice's (case 04): that stage's text or this one.
        other = {"06": ("plan", "answers"), "04": ("plan", "slice")}.get(name[:2])
        checks = list(graders) + (problem.text_named(*other) if used and other else used)
        headless = name.startswith(HEADLESS)
        case = plugin / ("headless" if headless else "evals") / name
        write(case / "report.txt", report)
        write(case / "case.yaml", problem.case_yaml(name, description, prompt, checks, earlier, SUBJECT[name])
              .replace("name: problem-", "name: plan-").replace("tags: [problem]", "tags: [plan]")
              .replace("max_turns: 20", "max_turns: 80").replace("timeout_seconds: 400", "timeout_seconds: 1500"))
        scaffold = startup.scaffold(machine)
        assert "commit -q --allow-empty -m 'Planning documents'\n" in scaffold, scaffold
        write(case / "scaffold.sh", scaffold.replace("commit -q --allow-empty -m 'Planning documents'\n", "commit -q --allow-empty -m 'Planning documents'\n" + UNCOMMITTED)
              + (REMOTE_BESIDE if headless else ""),
              executable=True)
        if earlier:
            write(case / "history.jsonl", startup.history(earlier))
        for path in sorted(machine.state.rglob("*")):
            if path.is_file() and path.name != "calls.log":
                write(case / "state" / path.relative_to(machine.state), path.read_text(encoding="utf-8"))
        for path in sorted(machine.project.rglob("*")):
            if path.is_file() and ".git" not in path.relative_to(machine.project).parts:
                write(case / "project" / path.relative_to(machine.project), path.read_text(encoding="utf-8"))
        print(f"{name}: {len(checks)} checks" + (", run headless" if headless else ""))
    cleanup.run()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "bare")
