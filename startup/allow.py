#!/usr/bin/env python3
"""Run before each shell command of a session (a hook): this plugin's own scripts go without a question,
and a planning document is not written through the shell.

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

One thing is refused (decision 80): a redirect, `tee` or `sed -i` into a planning document. Every stage's
text says a document is written with the file tool, and in one pass six Sonnet runs of 193 wrote one
through the shell all the same: what a shell wrote is not seen by the record of what changed, and a
heredoc eats what the shell reads as its own. The refusal says to use the file tool, and the session does.
Only the documents this plugin names are held (`NNN_answers.md`, `NNN_screens/...`, `kept.md` and
`security.md` in a slice): any other file of the project is the session's and the user's as before.

A second thing is refused, of the file tool itself: writing again whole an answers, open-facts or design
document, or a slice's `kept.md`, that is there with something in it. Each of those texts says to change
the file in place; three Sonnet runs of four wrote the open facts again whole, and one of them lost the
block sorted earlier. A file not there yet, or of a few lines (a stage skipped), is written as before.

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
STAGES = "problem|scope-map|requirements|slices?|approach|research|questions|answers|open-facts|design|screens|stack|readiness|plan"
DOCUMENT = re.compile(rf"(?:^|/)\d{{3}}_(?:{STAGES})(?:[\w-]*\.md$|/)")            # a stage's document, or a file in its folder
FOLDER = re.compile(rf"(?:^|/)\d{{3}}_(?:{STAGES})(?![\w.-])")                      # a stage's folder, gone into or stood in
BESIDE = re.compile(r"(?:^|/)(?:kept|security)\.md$")
SLICE = re.compile(r"(?:^|/)slice-\d{3}(?![\w-])")
WRITES = re.compile(r"""(?:>>?|\btee\b(?:\s+-a)?)\s*\\?["']?([^\s"'|;&<>]+\.(?:md|html))"""
                    r"""|\bsed\s+-i\b[^;&\n]*?([^\s"'|;&<>]+\.(?:md|html))(?=\\?["']?(?:\s|$|[;&|]))""")
REFUSED = ("A planning document is written and changed with your file tool (Write or Edit), never through the shell: "
           "make this change again with the file tool.")


IN_PLACE = re.compile(r"(?:^|[/\\])(?:\d{3}_(?:answers|open-facts|design)\.md|\d{3}_questions[/\\]kept\.md)$")
WHOLE = ("This document is there already: change it in place with your Edit tool, the part that changes and nothing else. "
         "It is never written again whole.")


def written_again_whole(path):
    """Whether a Write to this path would replace a document a stage changes in place, one with something in it."""
    if not IN_PLACE.search(path):
        return False
    try:
        return len(pathlib.Path(path).read_text(encoding="utf-8").splitlines()) > 5
    except (OSError, UnicodeDecodeError):
        return False


def writes_a_document(command, where=""):
    """Whether the command sends text into a planning document: by a redirect, `tee` or `sed -i`."""
    for found in WRITES.finditer(command):
        target = found.group(1) or found.group(2)
        around = f"{where}\n{command[:found.start()]}"
        if DOCUMENT.search(target) or FOLDER.search(around) or (BESIDE.search(target) and SLICE.search(f"{around}\n{target}")):
            return True
    return False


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
        if asked.get("tool_name") == "Write":
            if written_again_whole((asked.get("tool_input") or {}).get("file_path") or ""):
                json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                  "permissionDecisionReason": WHOLE}}, out)
            return 0
        command = (asked.get("tool_input") or {}).get("command") or ""
        if asked.get("tool_name") != "Bash" or not command.strip() or not root:
            return 0
        if writes_a_document(command, asked.get("cwd") or ""):
            json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                              "permissionDecisionReason": REFUSED}}, out)
            return 0
        if allowed(command, pathlib.Path(root).resolve()):
            json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow",
                                              "permissionDecisionReason": "a script of the kd-dev-team plugin, run as its report gives it"}}, out)
    except Exception:   # noqa: BLE001  a hook that fails lets nothing through: the session asks, as it would have
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.stdin.read(), os.environ.get("CLAUDE_PLUGIN_ROOT") or str(pathlib.Path(__file__).resolve().parent.parent)))
