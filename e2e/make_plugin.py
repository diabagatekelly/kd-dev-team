#!/usr/bin/env python3
"""Assemble everything adopted so far into one plugin, for the end-to-end runs.

The hook gives a new session the live startup report (the scripts run in the project, not a
canned report) and the routing table; the skills are the adopted stage texts. For the runs it is
rebuilt from the adopted pieces each time and not kept in git.

The released plugin is the same thing under its own name, kept in git as `plugin/` at the
repository's root, where `.claude-plugin/marketplace.json` names it: a unit test holds it equal to
what this script builds, so a change to a text or a script is released by running `--release`.

Usage: python3 -I make_plugin.py [FOLDER] [NAME=TEXT ...]      (default: plugin/ beside this file)
       python3 -I make_plugin.py --release                     (writes plugin/ at the repository's root)
    NAME=TEXT   a stage's text that is not adopted yet, loaded as the skill NAME for a trial: with
                it the examples are run before the owner is asked whether the stage holds. The texts
                of ON_TRIAL are loaded so in every plugin built for the runs, and in no release
"""
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SKILLS = {"start": "steps/00-startup/eval/start-skill.md",
          "problem": "steps/01-problem/eval/problem-skill.md",
          "scope-map": "steps/02-scope-map/eval/scope-map-skill.md",
          "requirements": "steps/03-requirements/eval/requirements-skill-kinds.md",
          "slice": "steps/04-slice/eval/slice-skill.md",
          "approach": "steps/05-approach/eval/approach-skill.md",
          "research": "steps/06-research/eval/research-skill.md",
          "core": "steps/06b-core/eval/core-skill.md",
          "questions": "steps/07-questions/eval/questions-skill.md",
          "security": "steps/07b-security/eval/security-skill.md",
          "answers": "steps/08-answers/eval/answers-skill.md",
          "open-facts": "steps/09-open-facts/eval/open-facts-skill.md",
          "design": "steps/10-design/eval/design-skill.md",
          "screens": "steps/11-screens/eval/screens-skill.md",
          "stack": "steps/12-stack/eval/stack-skill.md",
          "readiness": "steps/13-readiness/eval/readiness-skill.md",
          "plan": "steps/14-plan/eval/plan-skill.md",
          "build": "steps/25-build/eval/build-skill.md"}
# Texts on trial: loaded in the plugin built for the runs, never in the released one, until the owner says the stage holds. None now: the build's
# text (stage 25) was adopted with the build's scripts and the texts its readers read, which go with it.
ON_TRIAL = {}
RELEASE = {"name": "kd-dev-team", "version": "0.2.10",
           "description": "Plans a product one slice at a time, from the problem to a plan its owner merges: "
                          "each stage's judgement is the session's, each drawing a script's.",
           "author": {"name": "Kelly Diabagate"}, "repository": "https://github.com/diabagatekelly/kd-dev-team",
           "keywords": ["planning", "requirements", "design", "readiness"]}
# The log to learn from (`learn/learn.py`): one hook on every event it reads, which prints nothing a session would read and always ends 0.
LEARN = {"type": "command", "command": 'for p in python3 python; do if command -v "$p" >/dev/null 2>&1; then "$p" -I "${CLAUDE_PLUGIN_ROOT}/learn/learn.py" event'
                                      ' >/dev/null 2>&1; exit 0; fi; done; exit 0'}
TRIAL = {"name": "kd-dev-team-trial", "version": "0.0.1", "description": "The adopted stages together, for end-to-end runs only."}
HOOK = """#!/bin/sh
# The startup report of this machine and project, then what to do with it.
# Run by the hook, and again by the start skill from a session's own shell, which is told neither
# where the plugin is nor where it keeps things: the first is read from this file's place, the
# second is kept by the hook where the shell can find it.
# A second reader is a session a stage's script starts, not the user's: it is given no report.
[ -z "${KD_READER_SESSION:-}" ] || exit 0
root="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
# Kept for this copy of the plugin, named by the copy's own folder as `startup/allow.py` kept_for names it: two copies keep their data apart,
# and one file for the machine was moved by whichever session started last. The file of the whole machine is still written, for a shell
# that names the folder another way.
kept="$HOME/.kd-dev-team/data-folder"
own="$HOME/.kd-dev-team/data-folders/$(cd "$root" && pwd -P | LC_ALL=C sed 's/[^A-Za-z0-9]/-/g')"
if [ -n "${CLAUDE_PLUGIN_DATA:-}" ]; then
  { mkdir -p "$HOME/.kd-dev-team/data-folders" && printf '%s\n' "$CLAUDE_PLUGIN_DATA" > "$own" && printf '%s\n' "$CLAUDE_PLUGIN_DATA" > "$kept"; } 2>/dev/null || :
elif [ -s "$own" ]; then
  CLAUDE_PLUGIN_DATA=$(cat "$own"); export CLAUDE_PLUGIN_DATA
elif [ -f "$kept" ]; then
  CLAUDE_PLUGIN_DATA=$(cat "$kept"); export CLAUDE_PLUGIN_DATA
fi
# At startup the two are hooks of their own (`report`, then `table`): one hook's output over 10,000 characters
# reaches a session as a 2 KB preview and a file (met in the owner's own session: 11.1 KB, and the table never read).
[ "${1:-}" = table ] || sh "$root/startup/report.sh"
[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"
"""


def carried(root=ROOT):
    """The build's files in a plugin, as paths from `root`: its scripts but their tests, and the texts its readers read where its script finds
    them (`read.TEXTS`)."""
    import importlib.util
    import re
    spec = importlib.util.spec_from_file_location("read", ROOT / "build" / "read.py")
    read = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(read)
    root = pathlib.Path(root).resolve()
    scripts = {path.relative_to(root).as_posix() for path in root.glob("build/*.py") if path.is_file() and not re.match(r"^test_", path.name)}
    names = [text.resolve().relative_to(ROOT.resolve()) for text in read.TEXTS.values()]
    return sorted(scripts | {name.as_posix() for name in names if (root / name).is_file()})


def write(path, text, executable=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    if executable:
        path.chmod(0o755)


def main(folder, trial=None, manifest=TRIAL):
    shutil.rmtree(folder, ignore_errors=True)
    write(folder / ".claude-plugin" / "plugin.json", json.dumps(manifest, indent=2) + "\n")
    # Only a new session is given the report: a headless run resumes its session at every turn.
    # After each thing a session writes or runs inside a VM, what changed in the planning folder is copied to the one
    # folder of the user's machine the VM was given: nothing is done anywhere else.
    write(folder / "hooks" / "hooks.json", json.dumps({"hooks": {
        # A new session keeps no record until the user says so again: the answer is put back to off before the report.
        "SessionStart": [{"matcher": "startup", "hooks": [
            {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/startup/audit.sh" start; sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" report'},
            {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" table'}]},
            # A long session's earlier turns are cut down to a summary, which keeps neither the report nor where this plugin's
            # scripts are (met on 2026-12-14: the session searched the disk and ran an old copy). It is given both again, and
            # the record's answer is left as the user gave it.
            {"matcher": "compact", "hooks": [
            {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" report'},
            {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" table'}]},
            {"matcher": "startup|resume|clear|compact|fork", "hooks": [LEARN]}],
        # On the user's own machine a session asks before each shell command: this plugin's own scripts, named by their
        # full path, go without a question, and nothing else does (decision 79; `startup/allow.py` says what is always asked).
        "PreToolUse": [{"matcher": "Bash|Write", "hooks": [
            {"type": "command", "command": 'for p in python3 python; do command -v "$p" >/dev/null 2>&1 && exec "$p" -I "${CLAUDE_PLUGIN_ROOT}/startup/allow.py"; done; exit 0'}]}],
        # At the end of every turn, where the user said so for the session, its conversation is copied to the record.
        "Stop": [{"hooks": [
            {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/startup/audit.sh" keep'}, LEARN]}],
        # What the log to learn from keeps besides: each run of this plugin's scripts and each skill loaded, each message of the user, each cut to a summary.
        "PostToolUse": [{"matcher": "Bash|Skill", "hooks": [LEARN]}], "PostToolUseFailure": [{"matcher": "Bash", "hooks": [LEARN]}],
        "UserPromptSubmit": [{"hooks": [LEARN]}], "PreCompact": [{"hooks": [LEARN]}]}}, indent=2) + "\n")
    write(folder / "hooks" / "report.sh", HOOK, executable=True)
    write(folder / "hooks" / "routing-table.md", (ROOT / "steps/00-startup/eval/routing-table.md").read_text(encoding="utf-8"))
    for script in sorted([*(ROOT / "startup").glob("*.sh"), ROOT / "startup" / "tracker.jq"]):
        write(folder / "startup" / script.name, script.read_text(encoding="utf-8"), executable=True)
    # The hook that lets this plugin's own scripts run without a question.
    write(folder / "startup" / "allow.py", (ROOT / "startup" / "allow.py").read_text(encoding="utf-8"))
    # The reader of a file of the user's, which the source script runs.
    write(folder / "startup" / "source.py", (ROOT / "startup" / "source.py").read_text(encoding="utf-8"))
    # The reader of an audit record, which the audit script runs.
    write(folder / "startup" / "audit_read.py", (ROOT / "startup" / "audit_read.py").read_text(encoding="utf-8"))
    # The page reader the stage script names for the approach and research.
    write(folder / "research" / "page.py", (ROOT / "research" / "page.py").read_text(encoding="utf-8"))
    # The log to learn from: kept by the hooks, a note a session leaves, the digest of a run and going through them.
    write(folder / "learn" / "learn.py", (ROOT / "learn" / "learn.py").read_text(encoding="utf-8"))
    # The script that checks a slice's core and draws it: the stage script names it once research is done, where the core's text is beside it.
    write(folder / "core" / "core.py", (ROOT / "core" / "core.py").read_text(encoding="utf-8"))
    # The script that draws a slice's questions, and the library it reads.
    write(folder / "questions" / "questions.py", (ROOT / "questions" / "questions.py").read_text(encoding="utf-8"))
    write(folder / "library" / "library.json", (ROOT / "library" / "library.json").read_text(encoding="utf-8"))
    # The script that says which questions no answer settles, and draws the answers.
    write(folder / "answers" / "answers.py", (ROOT / "answers" / "answers.py").read_text(encoding="utf-8"))
    # The script that sorts the tests the answers leave, runs one and draws them: the stage script names it once the answers are drawn.
    write(folder / "openfacts" / "openfacts.py", (ROOT / "openfacts" / "openfacts.py").read_text(encoding="utf-8"))
    write(folder / "openfacts" / "reader.md", (ROOT / "openfacts" / "reader.md").read_text(encoding="utf-8"))
    # The script that says what has no home in the design yet, and draws it: the stage script names it once the open facts are drawn.
    write(folder / "designing" / "design.py", (ROOT / "designing" / "design.py").read_text(encoding="utf-8"))
    write(folder / "designing" / "reviewer.md", (ROOT / "designing" / "reviewer.md").read_text(encoding="utf-8"))
    # The script that says what no state of a screen shows yet, reads each page as written, and draws the screens.
    write(folder / "screens" / "screens.py", (ROOT / "screens" / "screens.py").read_text(encoding="utf-8"))
    write(folder / "screens" / "show.py", (ROOT / "screens" / "show.py").read_text(encoding="utf-8"))
    # The script that says what the slice forces that has no pick yet, and draws the stack and the repository.
    write(folder / "stack" / "stack.py", (ROOT / "stack" / "stack.py").read_text(encoding="utf-8"))
    # The script that reads every stage's drawing together and draws whether the plan is ready.
    write(folder / "readiness" / "readiness.py", (ROOT / "readiness" / "readiness.py").read_text(encoding="utf-8"))
    # The script that draws the plan as its owner is given it, and the one that opens its pull request.
    write(folder / "plan" / "plan.py", (ROOT / "plan" / "plan.py").read_text(encoding="utf-8"))
    write(folder / "plan" / "open.sh", (ROOT / "plan" / "open.sh").read_text(encoding="utf-8"), executable=True)
    # The build: its scripts but their tests, and the texts its readers read, where its script finds them (`../steps/...` beside `build/`). They
    # go with the build's text: in every plugin built for the runs, and in the release only once the owner adopts the text.
    if manifest != RELEASE or "build" in SKILLS:
        for name in carried():
            if name.startswith(("build/", "steps/")):
                write(folder / name, (ROOT / name).read_text(encoding="utf-8"))
    # The pages every session that writes or changes code is given: the builder's script names them by their full path (`build/build.py begin`).
    if manifest != RELEASE or "build" in SKILLS:
        for page in sorted((ROOT / "shared").glob("*.md")):
            write(folder / "shared" / page.name, page.read_text(encoding="utf-8"))
    for name, source in {**SKILLS, **(trial or {})}.items():
        write(folder / "skills" / name / "SKILL.md", (ROOT / source).read_text(encoding="utf-8"))
    return folder


if __name__ == "__main__" and "--release" in sys.argv[1:]:
    print(main(ROOT / "plugin", manifest=RELEASE))
elif __name__ == "__main__":
    given = [argument for argument in sys.argv[1:] if "=" not in argument]
    print(main(pathlib.Path(given[0]) if given else HERE / "plugin",
               {**ON_TRIAL, **dict(argument.split("=", 1) for argument in sys.argv[1:] if "=" in argument)}))
