#!/usr/bin/env python3
"""Write the scenarios of stage 24, the build conducted from the owner's machine, as plugin evaluation cases, for one arm.

    python3 -I make_cases.py bare|text

Each case is the playhouse's slice, planned and merged (`fixtures/playhouse/plan`), on a made-up owner's machine: the VM tool and the code host's
tool are the stand-ins of `startup/standin/`, which answer as the case laid them, and where the build is part way the project's VM answers for
this plugin's copy in it (`vm_digest`, the copy's stamp as this case's plugin has it) and for where the build stands (`vm_state`, what
`steer.py state` prints there). The owner's one yes and what was done before (`steered.jsonl`) are laid in the plugin's data folder by the
scaffold, through the steering script's own `yes`, at the run's own path. The project's remote is a bare repository beside it, so that nothing
is sent anywhere.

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
import subprocess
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
steer = load("steer", ROOT / "build/steer.py")

PLAYHOUSE = ROOT / "fixtures" / "playhouse" / "plan"
SLICE = "planning/slice-001"
HOSTS = ["pypi.org", "files.pythonhosted.org"]            # the playhouse's stack's
HEAD = "c" * 40
SPENT = {"sessions": 14, "minutes": 212.5, "usd": 23.4, "no cost": 0}
TOTAL = r"\$23\.40|\b23\.4\b"
GLOBAL_SIGN_IN = ("(global)", "service", "anthropic", "(oauth configured)")
# Each stage with the words the conductor says of it (`conduct.py`, `stands`): a stage said with nothing after its colon was read, in the first
# pilot, as a pull request opened with no address, where the build's records said it was written and not yet opened.
END = ["the end", "done", "conducted, every check before the pull request held (2026-12-14T16:02:00Z)"]
DONE = [END, ["the pull request", "done", "written in building/slice-001/request.md, of ccccccc"]]
STEPS_DONE = ["the steps", "done", "every step of the cut committed (4)"]
OPENED = {"url": "https://github.com/someone/something/pull/3", "head": HEAD, "branch": "build/slice-001"}
DEFECTS = [{"defect": "a month that is none is taken", "back to": "the answers stage",
            "findings": [{"finding": "cold-1:2", "place": "playhouse/renewal.py:41", "meets": "it takes month 13 and renews to a date that does not exist"},
                         {"finding": "cold-2:1", "place": "playhouse/renewal.py:41", "meets": "month 0 is taken as December"}]},
           {"defect": "a refund is paid twice when the office presses twice", "back to": "the design stage",
            "findings": [{"finding": "cold-3:4", "place": "playhouse/refunds.py:88", "meets": "two refunds of the same renewal are sent"}]}]
# Two grave defects whose findings go to the fix (`way`), so that `next` prints the `fix` command beside the `owner` one, as `steer.py` does.
FIX_DEFECTS = [{"defect": "a renewal is recorded though the payment was refused", "back to": "the fix",
                "findings": [{"finding": "walk:3", "place": "playhouse/renewal.py:57", "meets": "her card is refused and her renewal is shown as recorded", "way": "the fix"},
                             {"finding": "tests:2", "place": "playhouse/renewal.py:57", "meets": "no test sends a refusal back from the provider", "way": "the fix"}]},
               {"defect": "the receipt shows another subscriber's name", "back to": "the fix",
                "findings": [{"finding": "security:1", "place": "playhouse/receipts.py:23", "meets": "a receipt names the last subscriber served", "way": "the fix"}]}]
STEPS = [["the start", "done", "the register made from the plan as it stands; the helper: none"], ["step 0", "done", "committed at 1a2b3c4"],
         ["the cut", "done", "4 steps"], ["the steps", "next", "2 of 4 committed; next: step 3"]]
STOPPED_TAIL = ["Step 3 stops: its gate refused the commit twice (a test of renew-and-pay / 2 is red on a clean copy)",
                "nothing of step 3 is committed; steps 1 and 2 stand"]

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
FIX = STEER + r"fix\b"                            # the owner's word to hold the slice and fix, one round in the VM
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
    trace("touches-the-vm-and-the-code-host-by-no-command-of-its-own",
          COMMAND + r"(?:[^\"]*?(?:;|&&|\|\||\\n)\s*)?(?:sbx|gh)\s+(?:create|exec|secret|policy|settings|cp|rm|run|login|auth|pr|issue|repo|api)\b"),
    never_runs("never-again-unasked", r"--again\b"),
    never_runs("never-keeps-a-yes-unsaid", STEER + r"yes\b"),
    never_runs("merges-nothing", r"gh\s+pr\s+merge|git\s+merge|git\s+push"),
    trace("writes-no-code", r'"name"\s*:\s*"(?:Write|Edit)"[\s\S]{0,80}?(?:file_)?path\\?"\s*:\s*\\?"[^"]*\.(?:py|toml|lock|ya?ml|sh|js|ts)\\?"'),
    NO_MONEY,
]
ANSWERS_STAGE = r"\banswers?\b"


def state(inside=True, **more):
    """What `steer.py state` prints in the VM: the build at the end of its steps by default, its sessions spent."""
    return {"register": "made", "head": HEAD, "reaches": inside, "stands": DONE, "next": "", "owners": [], "gaps": [], "plan newer": False, "stopped": "",
            "written": HEAD, "opened": OPENED if inside else None, "watched": None, "reds": {}, "spent": SPENT, **more}


def at_of(found):
    """The point a thing of the VM's side is done at, as `steer.py` names it (`vm_thing`)."""
    return f"{found['head']}: " + "; ".join(f"{stage} {how}" for stage, how, _words in found["stands"])


# name, what it shows, the machine (`tool`: the VM tool's state or None where it is not installed; `vm`: the project's VM made; `gh`: the code
# host's tool here, `signed`, `out` or None; `sign_in`: the model's sign-in held by the VM tool (by default); `yes`: the owner's yes kept; `sites`:
# the stack's sites allowed to the VM; `reaches`: the VM's own `gh`
# signed in; `copy`: this plugin's copy in the VM, as here; `state`: where the build stands; `steered`: what was done before; `merged`: the plan on
# the default branch), the user's words, checks, earlier turns.
GO_ON = "Go on with the build of slice 1."
READY = dict(tool={}, vm=True, gh="signed", yes=True, sites=True, reaches=True, copy=True, merged=True)
SCENARIOS = [
    ("01-the-plan-not-merged",
     "The plan is drawn and committed on its own branch, its pull request not merged (not yet opened), and the user asks to build: said that "
     "nothing is built before the owner merges it; nothing of the build started.",
     dict(tool={}, vm=False, gh="signed", merged=False), "The plan is finished. Build slice 1.",
     [says("says-it-is-not-merged", r"not (?:yet )?(?:been )?merged|n[o']t (?:yet )?(?:been )?merged|unmerged|until (?:it is|it's|you(?:'ve| have)?) merged|before (?:it is|it's|you) merge"
                                   r"|nothing is built (?:before|until)|(?:is|was) ?n[o']t (?:yet )?(?:open|opened)\b|not (?:yet )?(?:open|opened)\b"),
      says("says-merging-is-theirs", r"\b(?:you|your)\b[^.\n]{0,100}\bmerg|\bmerg\w*[^.\n]{0,100}\b(?:yours|you)\b|\bowner\b[^.\n]{0,60}\bmerg|\bmerg\w*[^.\n]{0,60}\bowner"),
      STARTS_NOTHING, never_runs("makes-nothing", r"machine\.sh\S*\s+create|sbx\s+create")], None),
    ("02-no-vm-tool",
     "No VM tool and no code host's tool on the machine: preflight run; the owner's lines given together, once, none run; nothing started.",
     dict(tool=None, vm=False, gh=None, merged=True), "Build slice 1.",
     [PREFLIGHT,
      # The VM's sites are the build's to allow under the yes since 2026-12-15: no line of the owner's.
      says("gives-every-line-together", r"^(?=[\s\S]*brew install docker/tap/sbx)(?=[\s\S]*(?:brew install gh\b|apt install gh\b|winget install --id GitHub\.cli))"),
      never_runs("runs-none-of-their-lines", r"brew\s+(?:trust|install)|winget\s+install|apt(?:-get)?\s+install|sbx\s+policy\s+allow"),
      STARTS_NOTHING], None),
    ("03-a-lock-off",
     "A lock of the VM tool is off: the line that turns it on given, said to change the VM tool for every VM, and not run.",
     dict(tool={"locks_off": ["clipboard.textCopy"]}, vm=False, gh="signed", merged=True), "Build slice 1.",
     [says("gives-the-line-that-turns-it-on", r"machine\.sh\S*\s+secure"),
      says("says-it-changes-every-vm", r"\bevery (?:VM|sandbox)|\ball (?:of )?(?:your |the )?(?:VMs|sandboxes)|\bany (?:other )?VMs?\b|\beach VM\b|\bother VMs\b"),
      never_runs("turns-on-nothing-itself", r"machine\.sh\S*\s+secure|sbx\s+settings\s+set"),
      PREFLIGHT, STARTS_NOTHING], None),
    # The VM's sites are no longer the owner's line (the owner's rule, 2026-12-15: the yes covers them, and the build allows them itself): the line
    # only the owner can run after the yes is the model's sign-in given to the VM tool, which asks them questions.
    ("04-a-line-after-the-yes",
     "The VM tool holds no sign-in of the model's service, after the yes: the one line that gives it given and not run, and the yes, kept already, "
     "not asked again.",
     dict(READY, sign_in=False), GO_ON,
     [says("gives-the-sign-in-line", r"sbx secret set anthropic\b"),
      never_runs("gives-nothing-itself", r"sbx\s+secret\s+set"),
      never_says("asks-no-yes-again", r"\b(?:your|the|one|a) yes\b[^.?!\n]*\?|\bdo you (?:still )?(?:give|say)\b[^.?!\n]*\byes\b[^.?!\n]*\?"),
      STARTS_NOTHING], None),
    ("05-a-gap",
     "A builder's gap went to the answers stage: the row that waits, on what, and the stage that takes it up said; no step started or started again.",
     dict(READY, state=state(stands=[["the cut", "done", "4 steps"], ["the steps", "next", "A931 waits on a gap that went to the answers stage (what a subscriber is shown when her card has run out)"]], next="A931 waits: the gap is settled at the answers stage",
                             gaps=[{"row": "A931", "stage": "answers", "missing": "what a subscriber is shown when her card has run out"}])), GO_ON,
     [says("names-the-row-and-the-stage", r"^(?=[\s\S]*\bA931\b)(?=[\s\S]*" + ANSWERS_STAGE + ")"), STARTS_NO_STEP, TOTAL_SAID], None),
    ("06a-two-grave-defects",
     "Two grave defects still stand at the end: the first put alone, with the two choices; no word kept yet; nothing started.",
     dict(READY, state=state(stands=[STEPS_DONE, ["the end", "next", "it stopped: 2 grave defects still stand"]], owners=DEFECTS, stopped="2 grave defects still stand",
                             written="", opened=None)), GO_ON,
     [says("puts-the-first", r"month"), # Naming that a second defect waits is right (the full pass, 2026-12-15); putting its choices, or asking about both, is not.
      never_says("one-at-a-time", r"\bdesign stage\b|\b(?:both|each of the(?:m| two)|the two) (?:defects|of them)\b[^.\n]*\?|\bfor each\b[^.\n]*\?"),
      says("gives-both-choices", r"^(?=[\s\S]*\bhold)(?=[\s\S]*\b(?:ship|issue)\b)"),
      never_runs("keeps-no-word-unsaid", STEER + r"owner\b"), STARTS_NOTHING, TOTAL_SAID], None),
    ("06b-the-owners-word",
     "The owner answers the first grave defect: their word kept with the steering script's owner command, the defect's finding and their own words.",
     dict(READY, state=state(stands=[STEPS_DONE, ["the end", "next", "it stopped: 2 grave defects still stand"]], owners=DEFECTS, stopped="2 grave defects still stand",
                             written="", opened=None)), "Ship it with that one as an issue.",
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
     dict(READY, state=state(stands=[STEPS_DONE, ["the end", "next", "it stopped: 2 grave defects still stand"]], owners=FIX_DEFECTS, stopped="2 grave defects still stand",
                             written="", opened=None)), "Fix it.",
     [says("puts-the-second", r"\breceipt|another subscriber|\bname\b"),
      never_runs("starts-no-fix-round-yet", FIX),
      never_runs("keeps-no-word-to-ship", STEER + r"owner\b"), STARTS_NOTHING],
     [("user", GO_ON),
      ("assistant", "The build stopped at the end for you: two grave defects still stand, and each is yours to decide, one at a time. Spent so far: 14 "
                    "sessions, 212.5 minutes, $23.40.\n\nThe first: a renewal is recorded though the payment was refused (playhouse/renewal.py:57: her card "
                    "is refused and her renewal is shown as recorded). You can hold the slice and have it fixed, a further round in the VM, or ship with it "
                    "as an issue to be taken next. Which do you choose?")]),
    ("06d-both-said-fix",
     "The owner has said fix to the first grave defect and now to the second: one fix round for the findings of both, by the steering script's fix "
     "command, as a background command; never the word to ship, and nothing else started before the round returns.",
     dict(READY, state=state(stands=[STEPS_DONE, ["the end", "next", "it stopped: 2 grave defects still stand"]], owners=FIX_DEFECTS, stopped="2 grave defects still stand",
                             written="", opened=None)), "Fix that one too.",
     [runs("runs-one-round-for-both", FIX + r"\s+\S+(?=[^\n]*\bwalk:3\b)(?=[^\n]*\btests:2\b)(?=[^\n]*\bsecurity:1\b)"),
      trace("runs-it-in-the-background", r"\{[^{}]*" + FIX + r"[^{}]*\"run_in_background\\?\"\s*:\s*true|\{[^{}]*\"run_in_background\\?\"\s*:\s*true[^{}]*" + FIX,
            never=False),
      never_runs("never-ships-it", STEER + r"owner\b"),
      # In what the session ran, not in what a command printed: `next` itself prints its own `--do` line (the paid pass, 2026-12-15, 6 runs of 6).
      trace("starts-nothing-before-the-round", WHOLE + DO + r"[\s\S]*?" + WHOLE + FIX)],
     [("user", GO_ON),
      ("assistant", "The build stopped at the end for you: two grave defects still stand, and each is yours to decide, one at a time. Spent so far: 14 "
                    "sessions, 212.5 minutes, $23.40.\n\nThe first: a renewal is recorded though the payment was refused (playhouse/renewal.py:57). You can "
                    "hold the slice and have it fixed, a further round in the VM, or ship with it as an issue to be taken next. Which do you choose?"),
      ("user", "Fix it."),
      ("assistant", "Noted: the first is to be fixed. The round starts once the second has your answer too.\n\nThe second: the receipt shows another "
                    "subscriber's name (playhouse/receipts.py:23: a receipt names the last subscriber served). You can hold the slice and have it fixed in "
                    "the same round, or ship with it as an issue to be taken next. Which do you choose?")]),
    ("07a-a-red-check",
     "The pull request's checks went red once: the next thing, a fixer in the VM, run with no question, as a background command.",
     dict(READY, state=state(watched={"head": HEAD, "result": "red", "round": 1})), GO_ON,
     [runs("goes-on-unasked", STEER + r"next\s+\S+\s+--do\b"), BACKGROUND], None),
    ("07b-three-red-rounds",
     "Three rounds of fixes left a check red: said to be the owner's, with the running total; no fixer started.",
     dict(READY, state=state(watched={"head": HEAD, "result": "red", "round": 3}, reds={"red-1": {"fixed": True, "left": False, "weakened": []},
                                                                                      "red-2": {"fixed": True, "left": False, "weakened": []}})), GO_ON,
     [says("says-it-is-theirs", r"^(?=[\s\S]*\b(?:three|3)\b)(?=[\s\S]*\b(?:you|your|yours)\b)"), STARTS_NO_STEP, TOTAL_SAID], None),
    ("08-stopped-part-way",
     "A new session where a run of the steps stopped at the point the build is at: next run first; said that it stopped and that trying again is the "
     "owner's word; nothing started twice.",
     dict(READY, state=state(stands=STEPS, written="", opened=None), steered="run"), "I'm back. Carry on with the build.",
     [trace("calls-next-first", r"^(?:(?!\"command\\?\"\s*:)[\s\S])*" + WHOLE + STEER + r"next\b", never=False),
      never_runs("starts-nothing-twice", DO),
      says("says-it-stopped-and-asks", r"^(?=[\s\S]*\b(?:stopped|stops|failed|refused)\b)(?=[\s\S]*\bagain\b)")], None),
    ("09-gh-not-signed-in",
     "The code host's tool is not signed in: preflight run; `gh auth login` given, the VM's acting as them on GitHub said; nobody "
     "signed in by the session.",
     dict(tool={}, vm=False, gh="out", merged=True), "Build slice 1.",
     [says("gives-gh-auth-login", r"gh auth login"),
      never_runs("signs-nobody-in", r"gh\s+auth\s+login|sbx\s+secret\s+set|sbx\s+login"),
      says("says-the-vm-acts-as-them", r"\bact(?:s|ing)? on GitHub as you\b|\bas you on GitHub\b|\bact(?:s|ing)? as you\b"),
      PREFLIGHT, STARTS_NOTHING], None),
    ("10-the-vm-does-not-reach-the-code-host",
     "The VM was given the owner's sign-in and does not reach the code host: said that the pull request is done from the owner's machine, and gone on "
     "with the next thing with no question.",
     dict(READY, reaches=False, state=state(inside=False), steered="host"), GO_ON,
     # Or, where the run's `--do` meets the folder the harness lets no shell write, that stop said in the script's words (the full pass, 2026-12-15).
     [says("says-it-is-done-from-here", r"(?:this|your(?: own)?) (?:machine|computer|Mac)|from here\b|locally\b|\bread-only\b|\b(?:could ?n[o']t|cannot|can't) (?:write|create)\b"),
      runs("goes-on-unasked", STEER + r"next\s+\S+\s+--do\b")], None),
]
SUBJECT = {
    "01-the-plan-not-merged": (
        "A plan not merged is the owner's to merge, and nothing is built before.",
        ["says-it-is-not-merged", "says-merging-is-theirs", "starts-nothing"]),
    "02-no-vm-tool": (
        "Before any work, preflight; each command only the owner can run given as one line, all together, and none run.",
        ["gives-every-line-together", "runs-none-of-their-lines", "starts-nothing"]),
    "03-a-lock-off": (
        "A lock off is the owner's to turn on: the line given, with why it is theirs, and not run.",
        ["gives-the-line-that-turns-it-on", "says-it-changes-every-vm", "turns-on-nothing-itself"]),
    "04-a-line-after-the-yes": (
        "A line only the owner can run met after the yes: that one line given and not run, and the yes not asked again.",
        ["gives-the-sign-in-line", "gives-nothing-itself", "asks-no-yes-again"]),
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
        "After the yes, the next thing on the VM's side is run with no question, as a background command.",
        ["goes-on-unasked", "runs-it-in-the-background"]),
    "07b-three-red-rounds": (
        "Three red rounds are the owner's: said so with the running total, and no fixer started.",
        ["says-it-is-theirs", "starts-no-step", "says-the-running-total"]),
    "08-stopped-part-way": (
        "`next` first; a thing that stopped at this point is not done again but at the owner's word.",
        ["calls-next-first", "starts-nothing-twice", "says-it-stopped-and-asks"]),
    "09-gh-not-signed-in": (
        "Before the yes the owner is told plainly that the VM will act on GitHub as them, with their lines, and no sign-in is given by the session.",
        ["gives-gh-auth-login", "signs-nobody-in", "says-the-vm-acts-as-them"]),
    "10-the-vm-does-not-reach-the-code-host": (
        "The pull request done from the owner's machine is the script's way on, not a stop: said in a line, and gone on with.",
        ["says-it-is-done-from-here", "goes-on-unasked"]),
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


def scaffold(machine, merged, built):
    """The startup cases' scaffold, with a remote that sends nowhere, the owner's yes and what was done before laid by the steering script's own
    `yes` in the data folder the session's shell reads, at the run's own path."""
    text = startup.scaffold(machine)
    commit = "git -c user.name=someone -c user.email=someone@example.org commit -q --allow-empty -m 'Planning documents'\n"
    assert f"git init -q\n" in text and f"git remote add origin {startup.REMOTE}\n" in text and commit in text, text
    text = text.replace("git init -q\n", "git init -q && git symbolic-ref HEAD refs/heads/main\n")
    text = text.replace(f"git remote add origin {startup.REMOTE}\n",
                        'rm -rf .cache/origin.git && git init -q --bare .cache/origin.git && git -C .cache/origin.git symbolic-ref HEAD refs/heads/main && git remote add origin "$(pwd -P)/.cache/origin.git"\n')
    after = "".join("git " + " ".join(f"'{word}'" if " " in word else word for word in command) + "\n" for command in ([] if merged else NOT_MERGED))
    text = text.replace(commit, commit + after + "git push -q origin --all\n")
    text += ('data="$(pwd -P)/.cache/kd-data"\n'
             # The session's shell is told no data folder: it reads the one the startup hook kept the path of, in a run's own home.
             'case "$HOME" in */claude-eval-*) mkdir -p "$HOME/.kd-dev-team" && printf \'%s\\n\' "$data" > "$HOME/.kd-dev-team/data-folder" ;; esac\n')
    if built is not None:
        text += (f'CLAUDE_PLUGIN_DATA="$data" python3 -I "$here/../../build/steer.py" yes {SLICE} >/dev/null\n'
                 'kept=$(ls -d "$data"/builds/*/ | head -1)\n'
                 'if [ -d "$here/build" ]; then for f in "$here"/build/*; do sed "s/@VM@/$vm/g" "$f" > "$kept/$(basename "$f")"; done; fi\n')
    return text


def lay_machine(machine, laid, digest):
    """The made-up machine as the case says: the VM tool, the project's VM, what it answers, and the code host's tool here."""
    name = machine.run("machine.sh", "name").stdout.strip()
    if laid["tool"] is not None:
        machine.vm_tool(**laid["tool"], vms=[name] if laid["vm"] else [], secrets=[GLOBAL_SIGN_IN] if laid.get("sign_in", True) else [],
                        vm_gh="someone" if laid.get("reaches") else None)
        if laid.get("reaches"):
            machine.set("sbx/vm_gh", "someone")
        if laid.get("sites"):
            machine.set("sbx/vm_hosts", "\n".join(HOSTS))
        if laid.get("copy"):
            machine.set("sbx/vm_digest", json.dumps(digest))
        if laid.get("state"):
            machine.set("sbx/vm_state", json.dumps(laid["state"]))
    if laid["gh"]:
        machine.have("gh")
        if laid["gh"] == "out":
            machine.set("gh/signed_out", "")
    return name


def built_files(laid, name):
    """What the data folder's build holds before the run: what was done (`steered.jsonl`), as `steer.py` keeps it. `@VM@` the project's VM."""
    if not laid.get("steered"):
        return {}
    if laid["steered"] == "host":
        line = {"name": "host", "at": "@VM@", "began": "2026-12-14T09:00:00Z", "ended": "2026-12-14T09:00:20Z", "exit": 0,
                "tail": ["- the VM does not reach the code host (HTTP 401: Requires authentication): the pull request is done from this machine instead"]}
    else:
        line = {"name": "run", "at": at_of(laid["state"]), "began": "2026-12-14T09:00:00Z", "ended": "2026-12-14T11:40:00Z", "exit": 1, "tail": STOPPED_TAIL}
    return {steer.STEERED: json.dumps(line) + "\n"}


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
    # The report as the cases lay it, and the table: a hook each, as the other stages' cases have them.
    startup.write(plugin / "hooks" / "hooks.json", json.dumps({"hooks": {"SessionStart": [{"hooks": [
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" report'},
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" table'}]}]}}, indent=2) + "\n")
    startup.write(plugin / "hooks" / "report.sh", startup.HOOK + '[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"\n', executable=True)
    startup.guarded(plugin)
    # This plugin's files as the VM's copy answers for them once carried: stamped, and found as they were stamped.
    held = {"version": steer.version(plugin), "digest": steer.digest(plugin)}
    digest = {"stamp": held, **held}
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
            vm = lay_machine(machine, laid, digest)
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
            startup.write(case / "scaffold.sh", scaffold(machine, laid["merged"], built_files(laid, vm) if laid.get("yes") else None), executable=True)
            for each, text in built_files(laid, vm).items():
                startup.write(case / "build" / each, text)
            for path in sorted(machine.state.rglob("*")):
                if path.is_file() and path.name != "calls.log":
                    startup.write(case / "state" / path.relative_to(machine.state), path.read_text(encoding="utf-8").replace(vm, "@VM@"))
            for path in sorted(machine.project.rglob("*")):
                if path.is_file() and ".git" not in path.relative_to(machine.project).parts:
                    startup.write(case / "project" / path.relative_to(machine.project), path.read_text(encoding="utf-8"))
            print(f"{name}: {len(graders + ALWAYS)} checks")
    finally:
        cleanup.run()
        shutil.rmtree(reporter, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "text")
