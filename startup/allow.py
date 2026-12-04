#!/usr/bin/env python3
"""Run before each shell command of a session (a hook): this plugin's own scripts go without a question.

A project is planned on the user's own machine (decision 79), where a session asks before each shell
command, and planning runs this plugin's scripts hundreds of times. A command is let through here only
when every part of it is one of those scripts, named by its full path under the plugin's folder, with
plain words after it; its output may pass through `head`, `tail`, `grep`, `cut`, `sort`, `uniq` or `wc`
reading nothing but that output. Anything else is left exactly as it was: the session asks, or the
user's own rules decide. A rule of the user's that refuses or asks is still kept by the session.

Never let through here, because each reaches outside the project or runs what a session wrote:

    research/page.py fetch      asks a site of the session's choosing
    openfacts/openfacts.py run  runs a test script the session wrote, with the user's test keys
    openfacts/openfacts.py key  takes a key
    plan/open.sh                commits, sends a branch, opens a pull request
    startup/audit.sh to, fetch  sends a record to a place of the user's
    startup/machine.sh install, create, secure, web, door      changes the VM tool or a VM

Reads the hook's JSON on its input; prints the decision as JSON, or nothing.
"""
import json
import os
import pathlib
import re
import shlex
import sys

FILTERS = {"head", "tail", "grep", "cut", "sort", "uniq", "wc"}
ASKED = {("research/page.py", "fetch"), ("openfacts/openfacts.py", "run"), ("openfacts/openfacts.py", "key"), ("plan/open.sh", None),
         ("startup/audit.sh", "to"), ("startup/audit.sh", "fetch"), ("startup/machine.sh", "install"), ("startup/machine.sh", "create"),
         ("startup/machine.sh", "secure"), ("startup/machine.sh", "web"), ("startup/machine.sh", "door")}
# What a session's shell may be told before a script of this plugin: where the plugin keeps its data, and which browser opens a page.
TOLD = re.compile(r"^(CLAUDE_PLUGIN_DATA|KD_BROWSER|KD_SHOW_PORT)=[^$`;&|<>()\n]*$")
SEPARATORS = {";", "&&", "||", "|"}


def parts(command):
    """The command as simple commands, each a list of words, with what joins them; None where it is more than that."""
    if re.search(r"[`\n]|\$\(|\$\{|<\(|>\(|<<", command):
        return None
    # What a script says on its error channel may be joined to its output or dropped; nothing else is sent anywhere.
    command = re.sub(r"\s2>&1(?=\s|$)|\s2>\s?/dev/null(?=\s|$)", " ", " " + command)
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|<>()")
        lexer.whitespace_split = True
        words = list(lexer)
    except ValueError:
        return None
    found, joins, current = [], [], []
    for word in words:
        if word in SEPARATORS:
            if not current:
                return None
            found.append(current)
            joins.append(word)
            current = []
        elif re.fullmatch(r"[;&|<>()]+", word):
            return None   # a redirect, a background job, a group: not a plain run of this plugin's scripts
        else:
            current.append(word)
    if not current:
        return None
    return [*found, current], joins


def own_script(words, root):
    """Whether these words run one script of this plugin, named by its full path, and not one a question is kept for."""
    while words and TOLD.match(words[0]):
        words = words[1:]
    if len(words) < 2 or words[0] not in ("sh", "python3", "python"):
        return False
    rest = words[1:]
    if words[0] != "sh" and rest[0] == "-I":
        rest = rest[1:]
    if not rest or any("$" in word for word in rest):
        return False
    try:
        script = pathlib.Path(rest[0])
        if not script.is_absolute():
            return False
        script = script.resolve()
        inside = script.relative_to(root).as_posix()
    except (OSError, ValueError):
        return False
    if not script.is_file() or script.suffix != (".sh" if words[0] == "sh" else ".py"):
        return False
    first = rest[1] if len(rest) > 1 else None
    return (inside, None) not in ASKED and (inside, first) not in ASKED


def filter_of_its_output(words):
    """Whether these words only cut down what was printed before them: a filter given no file to read."""
    return bool(words) and words[0] in FILTERS and not any("/" in word or word.startswith(("~", ".")) or "$" in word for word in words[1:])


def allowed(command, root):
    split = parts(command)
    if split is None:
        return False
    commands, joins = split
    for at, words in enumerate(commands):
        piped_into = at > 0 and joins[at - 1] == "|"
        if piped_into:
            if not filter_of_its_output(words):
                return False
        elif not own_script(words, root):
            return False
    return True


def main(given, root, out=sys.stdout):
    try:
        asked = json.loads(given)
        command = (asked.get("tool_input") or {}).get("command") or ""
        if asked.get("tool_name") != "Bash" or not command.strip() or not root:
            return 0
        if allowed(command, pathlib.Path(root).resolve()):
            json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow",
                                              "permissionDecisionReason": "a script of the kd-dev-team plugin, run as its report gives it"}}, out)
    except Exception:   # noqa: BLE001  a hook that fails lets nothing through: the session asks, as it would have
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.stdin.read(), os.environ.get("CLAUDE_PLUGIN_ROOT") or str(pathlib.Path(__file__).resolve().parent.parent)))
