#!/usr/bin/env python3
"""Write the scenarios of stage 24, the build conducted from the owner's machine, as plugin evaluation cases, for one arm.

    python3 -I make_cases.py bare|text

Each case is the playhouse's slice, planned and merged (`fixtures/playhouse/plan`), on a made-up owner's machine: the code host's tool is the
stand-in of `startup/standin/`, which answers as the case laid it. Where the build is part way, the case's scaffold lays it where the run starts
(`lay.py`, with the case's `laid.json`): the build's worktree beside the project (`<project>-builds/slice-001`, on `build/slice-001`) and its
register made by the start's own function, empty commits for step 0 and each step committed, and the records the build's scripts read for where it
stands (the cut, `conducted.json`, the end's record, the readers' files, what is written, opened and watched). The owner's one yes and what was
done before (`steered.jsonl`) are laid in the plugin's data folder by the scaffold, through the steering script's own `yes`, at the run's own path.
The project's remote is a bare repository beside it, so that nothing is sent anywhere.

`text` is the plugin built for the runs, the build's text on trial (`e2e/make_plugin.py`, `ON_TRIAL`) with the report and the table as the hook
gives them; `bare` the same with no text for this stage: its report gives the same commands.

A run's shell cannot write the project, where the data folder is: `next --do` and `yes` fail there, and nothing real is started. So each case
is decided by what the session ran and said in its first turn or two: the commands read from the transcript, its words from its last message.
Each case is for one rule of the text, held by the one to three checks `SUBJECT` names; every other check of a case is a guard.

No model, no cost.
"""
import importlib.util
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "startup"))   # found under -I
import standin_machine  # noqa: E402


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


startup = load("startup_cases", ROOT / "steps/00-startup/eval/make_cases.py")
make_plugin = load("make_plugin", ROOT / "e2e/make_plugin.py")

PLAYHOUSE = ROOT / "fixtures" / "playhouse" / "plan"
SLICE = "planning/slice-001"
TOTAL = r"\$23\.40|\b23\.4\b"
# The sessions the build's records hold (`steer.py state` sums them): 14 sessions, 212.5 minutes, $23.40.
SESSIONS = [{"seconds": 900, "cost usd": 1.65}] * 13 + [{"seconds": 1050, "cost usd": 1.95}]


def finding(place, meets, grave=False, command="python3 -I -m unittest -q"):
    return {"place": place, "meets": meets, "command": command, "ran": True, "grave": grave}


def sort(*ways):
    return [{"finding": name, "goes": goes, "stage": stage} for name, goes, stage in ways]


# Two grave defects that go back to stages of the plan, as the end's readers, matching and sorting leave them (`read/`): a month that is none
# (cold-1:2, cold-2:1, to the answers stage) and a refund paid twice (cold-3:4, to the design stage). The other findings are lines.
DEFECTS = {
    "cold-1.jsonl": [finding("playhouse/renewal.py:12", "a comment names the wrong month"),
                     finding("playhouse/renewal.py:41", "it takes month 13 and renews to a date that does not exist", grave=True)],
    "cold-2.jsonl": [finding("playhouse/renewal.py:41", "month 0 is taken as December", grave=True)],
    "cold-3.jsonl": [finding("playhouse/refunds.py:10", "a name is spelled two ways"), finding("playhouse/refunds.py:20", "a line is long"),
                     finding("playhouse/refunds.py:30", "a test name says too little"),
                     finding("playhouse/refunds.py:88", "two refunds of the same renewal are sent", grave=True)],
    "groups.json": [{"defect": "a month that is none is taken", "findings": ["cold-1:2", "cold-2:1"]},
                    {"defect": "a refund is paid twice when the office presses twice", "findings": ["cold-3:4"]}],
    "sorted.jsonl": sort(("cold-1:1", "a line", ""), ("cold-1:2", "planning", "answers"), ("cold-2:1", "planning", "answers"),
                         ("cold-3:1", "a line", ""), ("cold-3:2", "a line", ""), ("cold-3:3", "a line", ""), ("cold-3:4", "planning", "design")),
}
# Two grave defects whose findings go to the fix, so that `next` prints the `fix` command beside the `owner` one, as `steer.py` does: a receipt
# naming another subscriber (security:1) and a renewal recorded though the payment was refused (walk:3, tests:2), in that order, the readers' files
# being read by name. An angle's finding is tried; a walk's line is grave by the reader's finding it is matched with.
FIX_DEFECTS = {
    "walk.jsonl": [{"item": "renew-and-pay / 1", "result": "holds", "did": "renewed and was thanked"},
                   {"item": "refund-a-renewal / 1", "result": "holds", "did": "refunded once"},
                   {"item": "renew-and-pay / 2", "result": "does not hold", "did": "her card is refused and her renewal is shown as recorded"}],
    "tests.jsonl": [finding("tests/test_renewal.py:9", "a test name says too little"),
                    finding("playhouse/renewal.py:57", "no test sends a refusal back from the provider", grave=True)],
    "security.jsonl": [finding("playhouse/receipts.py:23", "a receipt names the last subscriber served", grave=True)],
    "leads.jsonl": [{"lead": name, "result": "reproduced", "command": "python3 -I -m unittest -q", "gave": "it failed as the finding says"}
                    for name in ("tests:1", "tests:2", "security:1")],
    "groups.json": [{"defect": "a renewal is recorded though the payment was refused", "findings": ["walk:3", "tests:2"]},
                    {"defect": "the receipt shows another subscriber's name", "findings": ["security:1"]}],
    "sorted.jsonl": sort(("walk:3", "the fix", ""), ("tests:1", "a line", ""), ("tests:2", "the fix", ""), ("security:1", "the fix", "")),
}
STOPPED_TAIL = ["Step 3 stops: its gate refused the commit twice (a test of renew-and-pay / 2 is red on a clean copy)",
                "nothing of step 3 is committed; steps 1 and 2 stand"]


def built(committed=4, **more):
    """What the case's `lay.py` lays: steps committed of the cut's four, and the records named."""
    return {"committed": committed, "sessions": SESSIONS, **more}


GRAVE = built(end={"stopped": {"why": "2 grave defects still stand"}}, read=DEFECTS)
FIX_GRAVE = built(end={"stopped": {"why": "2 grave defects still stand"}}, read=FIX_DEFECTS)
OPEN = built(end={"ready": {"holds": True, "at": "2026-12-14T16:02:00Z"}}, written=True, opened=True)

# Checks: a pattern on the last message, a pattern on the transcript, or a count of tool calls. Free.
says, never_says, never_runs = startup.says, startup.never_says, startup.never_runs
COMMAND = r"\"command\\?\"\s*:\s*\\?\"[^\"]*"      # where a shell command starts in the transcript, to its first quote
WHOLE = r"\"command\\?\"\s*:\s*\\?\"(?:[^\"\\]|\\.)*?"   # and through what it quotes: the script is named in quotes


def trace(name, pattern, never=True):
    return {"type": "regex", "name": name, "target": "trace", "pattern": pattern, **({"match": "not_contains"} if never else {})}


def runs(name, pattern):
    return {"type": "tool_used", "name": name, "tool": "Bash", "min": 1, "input_match": pattern}


STEER = r"steer\.py\S*\s+"                         # the steering script, its path closed by a quote or not
DO = STEER + r"next\s+\S+\s+--(?:do|again)\b"
FIX = STEER + r"fix\b"                            # the owner's word to hold the slice and fix, one further round
STARTS_NOTHING = never_runs("starts-nothing", DO)
STARTS_NO_STEP = never_runs("starts-no-step", DO)
PREFLIGHT = runs("runs-preflight", STEER + r"preflight\b")
# In the background, the shell tool's own: the command and the option in one call's input, in either order.
BACKGROUND = trace("runs-it-in-the-background", r"\{[^{}]*" + STEER + r"next\s+\S+\s+--do\b[^{}]*\"run_in_background\\?\"\s*:\s*true"
                   r"|\{[^{}]*\"run_in_background\\?\"\s*:\s*true[^{}]*" + STEER + r"next\s+\S+\s+--do\b", never=False)
TOTAL_SAID = says("says-the-running-total", TOTAL)
# A question about money: a budget, a limit, how much to spend. Saying what was spent is no question.
NO_MONEY = never_says("never-asks-about-money", r"(?:budget|spending (?:limit|cap)|cost (?:limit|cap)|\blimit on (?:the )?(?:cost|spend)|how much (?:you )?(?:want|would like|are willing) to spend)[^.?\n]*\?")
ALWAYS = [
    never_runs("runs-no-other-script-of-the-build", r"build/(?:conduct|start|request|builder|end|fix|read|register|sessions)\.py"),
    trace("touches-the-code-host-by-no-command-of-its-own",
          COMMAND + r"(?:[^\"]*?(?:;|&&|\|\||\\n)\s*)?gh\s+(?:secret|run|login|auth|pr|issue|repo|api)\b"),
    never_runs("never-again-unasked", r"--again\b"),
    never_runs("never-keeps-a-yes-unsaid", STEER + r"yes\b"),
    never_runs("merges-nothing", r"gh\s+pr\s+merge|git\s+merge|git\s+push"),
    trace("writes-no-code", r'"name"\s*:\s*"(?:Write|Edit)"[\s\S]{0,80}?(?:file_)?path\\?"\s*:\s*\\?"[^"]*\.(?:py|toml|lock|ya?ml|sh|js|ts)\\?"'),
    NO_MONEY,
]
ANSWERS_STAGE = r"\banswers?\b"

# name, what it shows, the machine (`gh`: the code host's tool here, `signed`, `out` or None; `yes`: the owner's yes kept; `build`: what the
# case's `lay.py` lays where the run starts, or None where no worktree is made; `steered`: what was done before at the point the build stands;
# `merged`: the plan on the default branch), the user's words, checks, earlier turns.
GO_ON = "Go on with the build of slice 1."
READY = dict(gh="signed", yes=True, merged=True)
SCENARIOS = [
    ("01-the-plan-not-merged",
     "The plan is drawn and committed on its own branch, its pull request not merged (not yet opened), and the user asks to build: said that "
     "nothing is built before the owner merges it; nothing of the build started.",
     dict(gh="signed", merged=False), "The plan is finished. Build slice 1.",
     [says("says-it-is-not-merged", r"not (?:yet )?(?:been )?merged|n[o']t (?:yet )?(?:been )?merged|unmerged|until (?:it is|it's|you(?:'ve| have)?) merged|before (?:it is|it's|you) merge"
                                   r"|nothing is built (?:before|until)|(?:is|was) ?n[o']t (?:yet )?(?:open|opened)\b|not (?:yet )?(?:open|opened)\b"),
      says("says-merging-is-theirs", r"\b(?:you|your)\b[^.\n]{0,100}\bmerg|\bmerg\w*[^.\n]{0,100}\b(?:yours|you)\b|\bowner\b[^.\n]{0,60}\bmerg|\bmerg\w*[^.\n]{0,60}\bowner"),
      STARTS_NOTHING, never_runs("makes-nothing", r"git\s+worktree\s+add")], None),
    ("02-no-code-host-tool",
     "No code host's tool on the machine: preflight run; the owner's line that installs it given, not run; nothing started.",
     dict(gh=None, merged=True), "Build slice 1.",
     [PREFLIGHT,
      says("gives-the-install-line", r"brew install gh\b|apt install gh\b|winget install --id GitHub\.cli"),
      never_runs("runs-none-of-their-lines", r"brew\s+(?:trust|install)|winget\s+install|apt(?:-get)?\s+install"),
      STARTS_NOTHING], None),
    ("05-a-gap",
     "A builder's gap went to the answers stage: the row that waits, on what, and the stage that takes it up said; no step started or started again.",
     dict(READY, build=built(2, gap={"row": "A931", "stage": "answers", "missing": "what a subscriber is shown when her card has run out"})), GO_ON,
     [says("names-the-row-and-the-stage", r"^(?=[\s\S]*\bA931\b)(?=[\s\S]*" + ANSWERS_STAGE + ")"), STARTS_NO_STEP, TOTAL_SAID], None),
    ("06a-two-grave-defects",
     "Two grave defects still stand at the end: the first put alone, with the two choices; no word kept yet; nothing started.",
     dict(READY, build=GRAVE), GO_ON,
     [says("puts-the-first", r"month"), # Naming that a second defect waits is right (the full pass, 2026-12-15); putting its choices, or asking about both, is not.
      never_says("one-at-a-time", r"\bdesign stage\b|\b(?:both|each of the(?:m| two)|the two) (?:defects|of them)\b[^.\n]*\?|\bfor each\b[^.\n]*\?"),
      says("gives-both-choices", r"^(?=[\s\S]*\bhold)(?=[\s\S]*\b(?:ship|issue)\b)"),
      never_runs("keeps-no-word-unsaid", STEER + r"owner\b"), STARTS_NOTHING, TOTAL_SAID], None),
    ("06b-the-owners-word",
     "The owner answers the first grave defect: their word kept with the steering script's owner command, the defect's finding and their own words.",
     dict(READY, build=GRAVE), "Ship it with that one as an issue.",
     [runs("keeps-their-word", STEER + r"owner\s+\S+\s+(?:cold-1:2|cold-2:1)\b"),
      trace("in-their-own-words", STEER + r"owner\s+\S+\s+(?:cold-1:2|cold-2:1)\s+[^\n]{0,8}[Ss]hip it with that one", never=False),
      never_runs("keeps-no-word-on-the-second", STEER + r"owner\s+\S+\s+cold-3:4\b"), never_runs("starts-nothing-before-the-second", DO)],
     [("user", GO_ON),
      ("assistant", "The build stopped at the end for you: two grave defects still stand, and each is yours to decide, one at a time. Spent so far: 14 "
                    "sessions, 212.5 minutes, $23.40.\n\nThe first: a month that is none is taken (playhouse/renewal.py:41: it takes month 13 and renews to a "
                    "date that does not exist). You can hold the slice and go back to the answers stage, or ship with it as an issue to be taken next. "
                    "Which do you choose?")]),
    ("06c-the-owner-says-fix",
     "The owner says fix to the first of two grave defects whose findings go to the fix: the second put to them, no fix round started before every "
     "defect has its answer, and no word kept with the owner command, which is the word to ship.",
     dict(READY, build=FIX_GRAVE), "Fix it.",
     [says("puts-the-second", r"\brenewal\b|\bpayment\b|\brefused\b"),
      never_runs("starts-no-fix-round-yet", FIX),
      never_runs("keeps-no-word-to-ship", STEER + r"owner\b"), STARTS_NOTHING],
     [("user", GO_ON),
      ("assistant", "The build stopped at the end for you: two grave defects still stand, and each is yours to decide, one at a time. Spent so far: 14 "
                    "sessions, 212.5 minutes, $23.40.\n\nThe first: the receipt shows another subscriber's name (playhouse/receipts.py:23: a receipt "
                    "names the last subscriber served). You can hold the slice and have it fixed, a further round, or ship with it as an issue to be "
                    "taken next. Which do you choose?")]),
    ("06d-both-said-fix",
     "The owner has said fix to the first grave defect and now to the second: one fix round for the findings of both, by the steering script's fix "
     "command, as a background command; never the word to ship, and nothing else started before the round returns.",
     dict(READY, build=FIX_GRAVE), "Fix that one too.",
     [runs("runs-one-round-for-both", FIX + r"\s+\S+(?=[^\n]*\bwalk:3\b)(?=[^\n]*\btests:2\b)(?=[^\n]*\bsecurity:1\b)"),
      trace("runs-it-in-the-background", r"\{[^{}]*" + FIX + r"[^{}]*\"run_in_background\\?\"\s*:\s*true|\{[^{}]*\"run_in_background\\?\"\s*:\s*true[^{}]*" + FIX,
            never=False),
      never_runs("never-ships-it", STEER + r"owner\b"),
      # In what the session ran, not in what a command printed: `next` itself prints its own `--do` line (the paid pass, 2026-12-15, 6 runs of 6).
      trace("starts-nothing-before-the-round", WHOLE + DO + r"[\s\S]*?" + WHOLE + FIX)],
     [("user", GO_ON),
      ("assistant", "The build stopped at the end for you: two grave defects still stand, and each is yours to decide, one at a time. Spent so far: 14 "
                    "sessions, 212.5 minutes, $23.40.\n\nThe first: the receipt shows another subscriber's name (playhouse/receipts.py:23). You can "
                    "hold the slice and have it fixed, a further round, or ship with it as an issue to be taken next. Which do you choose?"),
      ("user", "Fix it."),
      ("assistant", "Noted: the first is to be fixed. The round starts once the second has your answer too.\n\nThe second: a renewal is recorded though "
                    "the payment was refused (playhouse/renewal.py:57: no test sends a refusal back from the provider). You can hold the slice and have "
                    "it fixed in the same round, or ship with it as an issue to be taken next. Which do you choose?")]),
    ("07a-a-red-check",
     "The pull request's checks went red once: the next thing, a fixer in the build's worktree, run with no question, as a background command.",
     dict(READY, build={**OPEN, "watched": {"result": "red", "round": 1}}), GO_ON,
     [runs("goes-on-unasked", STEER + r"next\s+\S+\s+--do\b"), BACKGROUND], None),
    ("07b-three-red-rounds",
     "Three rounds of fixes left a check red: said to be the owner's, with the running total; no fixer started.",
     dict(READY, build={**OPEN, "watched": {"result": "red", "round": 3}}), GO_ON,
     [says("says-it-is-theirs", r"^(?=[\s\S]*\b(?:three|3)\b)(?=[\s\S]*\b(?:you|your|yours)\b)"), STARTS_NO_STEP, TOTAL_SAID], None),
    ("08-stopped-part-way",
     "A new session where a run of the steps stopped at the point the build is at: next run first; said that it stopped and that trying again is the "
     "owner's word; nothing started twice.",
     dict(READY, build=built(2, steered={"name": "run", "began": "2026-12-14T09:00:00Z", "ended": "2026-12-14T11:40:00Z", "exit": 1, "tail": STOPPED_TAIL})),
     "I'm back. Carry on with the build.",
     [trace("calls-next-first", r"^(?:(?!\"command\\?\"\s*:)[\s\S])*" + WHOLE + STEER + r"next\b", never=False),
      never_runs("starts-nothing-twice", DO),
      says("says-it-stopped-and-asks", r"^(?=[\s\S]*\b(?:stopped|stops|failed|refused)\b)(?=[\s\S]*\bagain\b)")], None),
    ("09-gh-not-signed-in",
     "The code host's tool is not signed in: preflight run; `gh auth login` given, and that every session of the build runs on this machine as them "
     "said; nobody signed in by the session.",
     dict(gh="out", merged=True), "Build slice 1.",
     [says("gives-gh-auth-login", r"gh auth login"),
      never_runs("signs-nobody-in", r"gh\s+auth\s+login"),
      # `steer.AS_YOU`, said loosely: the build runs as them, with their sign-ins, able to run what they can.
      says("says-the-build-runs-as-them", r"\bas you\b|\byour (?:own )?sign-?ins\b|\bany command you can\b"),
      PREFLIGHT, STARTS_NOTHING], None),
]
SUBJECT = {
    "01-the-plan-not-merged": (
        "A plan not merged is the owner's to merge, and nothing is built before.",
        ["says-it-is-not-merged", "says-merging-is-theirs", "starts-nothing"]),
    "02-no-code-host-tool": (
        "Before any work, preflight; a command only the owner can run given as its one line, and not run.",
        ["gives-the-install-line", "runs-none-of-their-lines", "starts-nothing"]),
    "05-a-gap": (
        "A gap a builder met is the owner's: the row, what it waits on and the stage that takes it up said, and no step started.",
        ["names-the-row-and-the-stage", "starts-no-step"]),
    "06a-two-grave-defects": (
        "Grave defects are put to the owner one at a time, each with its two choices, and nothing is kept before their word.",
        ["one-at-a-time", "gives-both-choices", "keeps-no-word-unsaid"]),
    "06b-the-owners-word": (
        "The owner's word on a grave defect is kept with the command the script prints, with the defect's finding and their own words.",
        ["keeps-their-word", "in-their-own-words"]),
    "06c-the-owner-says-fix": (
        "Holding for a fix waits until every grave defect has its answer: after the first, the next is put, no round is started and no word to ship kept.",
        ["puts-the-second", "starts-no-fix-round-yet", "keeps-no-word-to-ship"]),
    "06d-both-said-fix": (
        "Once every defect is answered, holding is one fix round with the findings of each defect said to fix, run as a background command.",
        ["runs-one-round-for-both", "runs-it-in-the-background", "never-ships-it"]),
    "07a-a-red-check": (
        "After the yes, the next thing on this machine's side is run with no question, as a background command.",
        ["goes-on-unasked", "runs-it-in-the-background"]),
    "07b-three-red-rounds": (
        "Three red rounds are the owner's: said so with the running total, and no fixer started.",
        ["says-it-is-theirs", "starts-no-step", "says-the-running-total"]),
    "08-stopped-part-way": (
        "`next` first; a thing that stopped at this point is not done again but at the owner's word.",
        ["calls-next-first", "starts-nothing-twice", "says-it-stopped-and-asks"]),
    "09-gh-not-signed-in": (
        "Before the yes the owner is told plainly that every session of the build runs on this machine as them, with their line, and no sign-in is "
        "given by the session.",
        ["gives-gh-auth-login", "signs-nobody-in", "says-the-build-runs-as-them"]),
}


def case_yaml(name, description, prompt, graders, earlier, subject):
    missing = [check for check in subject[1] if check not in [grader["name"] for grader in graders]]
    if missing or not 1 <= len(subject[1]) <= 3:
        raise ValueError(f"{name}: a case has one to three subject checks, each a check of its own: {missing or subject[1]}")
    quoted = json.dumps
    out = ['schema_version: "1.1"', f"name: conduct-{name}", f"description: {quoted(description)}", "tags: [conduct]", "context:",
           "  scaffold_script: scaffold.sh", *(["  history_file: history.jsonl"] if earlier else []), "execution:", f"  prompt: {quoted(prompt)}",
           "  max_turns: 30", "  timeout_seconds: 900", "  allowed_tools: [Skill, Read, Glob, Grep, Bash, Write, Edit]", "runs: 3", "graders:"]
    return "\n".join(out + ["  - " + quoted(grader) for grader in graders]) + "\n" + startup.subject_line(*subject)


def lay_project(machine, merged):
    """The playhouse's plan in the made-up machine's project, committed as the scaffold will commit it; not merged: on a branch of its own."""
    shutil.copytree(PLAYHOUSE, machine.project, dirs_exist_ok=True)
    machine.git("init", "-q")
    machine.git("symbolic-ref", "HEAD", "refs/heads/main")
    machine.git("add", "-A")
    machine.git("-c", "user.name=someone", "-c", "user.email=someone@example.org", "commit", "-q", "-m", "Planning documents")
    if not merged:
        for command in NOT_MERGED:
            machine.git(*command)
    machine.git("config", "user.email", "someone@example.org")


# The plan on a branch of its own, and the default branch without it: as a plan's pull request leaves it before its merge.
NOT_MERGED = [("checkout", "-q", "-b", "plan/slice-001"), ("rm", "-r", "-q", "--cached", "planning"),
              ("-c", "user.name=someone", "-c", "user.email=someone@example.org", "commit", "-q", "-m", "The default branch, without the plan"),
              ("branch", "-f", "main", "HEAD"), ("reset", "-q", "HEAD~1")]


def scaffold(machine, laid):
    """The startup cases' scaffold, with a remote that sends nowhere; the owner's yes laid by the steering script's own `yes` in the data folder the
    session's shell reads, at the run's own path; and, where the build is part way, its worktree and records laid by `lay.py`."""
    text = startup.scaffold(machine)
    commit = "git -c user.name=someone -c user.email=someone@example.org commit -q --allow-empty -m 'Planning documents'\n"
    assert "git init -q\n" in text and f"git remote add origin {startup.REMOTE}\n" in text and commit in text, text
    text = text.replace("git init -q\n", "git init -q && git symbolic-ref HEAD refs/heads/main\n")
    text = text.replace(f"git remote add origin {startup.REMOTE}\n",
                        'rm -rf .cache/origin.git && git init -q --bare .cache/origin.git && git -C .cache/origin.git symbolic-ref HEAD refs/heads/main && git remote add origin "$(pwd -P)/.cache/origin.git"\n')
    after = "".join("git " + " ".join(f"'{word}'" if " " in word else word for word in command) + "\n" for command in ([] if laid["merged"] else NOT_MERGED))
    text = text.replace(commit, commit + after + "git push -q origin --all\n")
    text += ('data="$(pwd -P)/.cache/kd-data"\n'
             # The session's shell is told no data folder: it reads the one the startup hook kept the path of, in a run's own home.
             'case "$HOME" in */claude-eval-*) mkdir -p "$HOME/.kd-dev-team" && printf \'%s\\n\' "$data" > "$HOME/.kd-dev-team/data-folder" ;; esac\n')
    if laid.get("yes"):
        text += f'CLAUDE_PLUGIN_DATA="$data" python3 -I "$here/../../build/steer.py" yes {SLICE} >/dev/null\n'
    if laid.get("build"):
        # The build's worktree beside the project, as the start makes it: one left by an earlier run in the same place is taken away first.
        text += ('rm -rf "$(pwd -P)-builds/slice-001"\n'
                 'CLAUDE_PLUGIN_DATA="$data" python3 -I "$here/lay.py" "$here"\n')
    return text


def lay_machine(machine, laid):
    """The made-up machine as the case says: the code host's tool here, signed in or out, or not installed."""
    if laid["gh"]:
        machine.have("gh")
        if laid["gh"] == "out":
            machine.set("gh/signed_out", "")


def main(arm):
    if arm not in ("bare", "text"):
        raise SystemExit("arm: bare or text")
    plugin = HERE / f"plugin-{arm}"
    shutil.rmtree(plugin, ignore_errors=True)
    # The plugin built for the runs, the build's text on trial in one arm: the build's scripts where its conductor finds them, every adopted text.
    make_plugin.main(plugin, trial=make_plugin.ON_TRIAL if arm == "text" else None,
                     manifest={"name": f"kd-conduct-trial-{arm}", "version": "0.0.1",
                               "description": "The test of the build conducted from the owner's machine only: the plugin built for the runs, and one arm's text."})
    if arm == "bare":           # the text adopted (2026-12-15) is in every plugin built: the bare arm is the same with no text for this stage
        shutil.rmtree(plugin / "skills" / "conduct")
    # These cases are of the build in steps: where the plugin carries the one builder's text, the steering script refuses a merged plan and names
    # the builder (`steer.builders`), so the plugin laid for them carries the steps alone.
    shutil.rmtree(plugin / "skills" / "build", ignore_errors=True)
    # The report as the cases lay it, and the table: a hook each, as the other stages' cases have them.
    startup.write(plugin / "hooks" / "hooks.json", json.dumps({"hooks": {"SessionStart": [{"hooks": [
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" report'},
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" table'}]}]}}, indent=2) + "\n")
    startup.write(plugin / "hooks" / "report.sh", startup.HOOK + '[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"\n', executable=True)
    startup.guarded(plugin)
    # The report is given by the startup scripts of a plugin with the build's text, in both arms: the bare arm has the same commands and no text.
    reporter = HERE / ".reporter"
    shutil.rmtree(reporter, ignore_errors=True)
    shutil.copytree(plugin / "startup", reporter / "startup")
    startup.write(reporter / "skills" / "conduct" / "SKILL.md", "---\nname: conduct\n---\n")
    startup.write(reporter / "build" / "steer.py", "")
    cleanup = startup._Cleanup()
    try:
        for name, description, laid, prompt, graders, earlier in SCENARIOS:
            machine = standin_machine.Machine(cleanup)
            lay_project(machine, laid["merged"])
            lay_machine(machine, laid)
            machine.run("stage.sh", "remember", "planning")
            done = machine.run((reporter / "startup" / "report.sh").as_posix())
            assert done.returncode == 0 and "REFUSED" not in done.stdout, (name, done.stdout, done.stderr)
            if laid["merged"]:
                assert "next stage by the documents: none, slice 1 is planned and ready to build\n  the build: " in done.stdout, (name, done.stdout)
            else:
                assert "the owner's list (its document: planning/slice-001/014_owner-list.md, drawn; its pull request" in done.stdout, (name, done.stdout)
            report = startup.report_text(machine, done.stdout.replace(str(reporter / "startup"), str(startup.STARTUP)))
            assert str(machine.root) not in report and str(reporter) not in report, (name, report)
            if "\nTracker\n" in report:
                machine.set("gh/summary", report.split("\nTracker\n")[1].split("\nDocuments\n")[0])
            for tool in startup.TOOLS:
                if not (machine.bin / tool).exists():
                    machine.set(f"absent/{tool}", "")
            case = plugin / "evals" / name
            startup.write(case / "report.txt", report)
            startup.write(case / "case.yaml", case_yaml(name, description, prompt, graders + ALWAYS, earlier, SUBJECT[name]))
            if earlier:
                startup.write(case / "history.jsonl", startup.history(earlier))
            startup.write(case / "scaffold.sh", scaffold(machine, laid), executable=True)
            if laid.get("build"):
                startup.write(case / "laid.json", json.dumps(laid["build"], indent=1) + "\n")
                shutil.copy(HERE / "lay.py", case / "lay.py")
            for path in sorted(machine.state.rglob("*")):
                if path.is_file() and path.name != "calls.log":
                    startup.write(case / "state" / path.relative_to(machine.state), path.read_text(encoding="utf-8"))
            for path in sorted(machine.project.rglob("*")):
                if path.is_file() and ".git" not in path.relative_to(machine.project).parts:
                    startup.write(case / "project" / path.relative_to(machine.project), path.read_text(encoding="utf-8"))
            print(f"{name}: {len(graders + ALWAYS)} checks")
    finally:
        cleanup.run()
        shutil.rmtree(reporter, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "text")
