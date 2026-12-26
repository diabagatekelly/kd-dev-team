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

One thing is refused (decision 80): a redirect, `tee` or `sed -i` into a planning document. Every stage's
text says a document is written with the file tool, and in one pass six Sonnet runs of 193 wrote one
through the shell all the same: what a shell wrote is not seen by the record of what changed, and a
heredoc eats what the shell reads as its own. The refusal says to use the file tool, and the session does.
The same is refused of Python given its code in the command (`python3 - <<'E'`, `python3 -c`, or a script of it
written there to be run) where that code opens a planning document to write, or writes one as a path: after
the first refusal held, that was the way most used (the runs of 2026-12-05, in every stage that draws). Only
a write that leads to a planning document is refused: code that reads one, prints, or writes another file is
left as it was.
The same again of what else was met or named in those runs: a script already on disk and now run (`python3
/tmp/fix.py`, `sh fix.sh`, `source fix.sh`, `. fix.sh`), which is read here and held to the same reading, its arguments with it; `perl` and
`ruby` changing a file in place (`-i`), and `perl`, `node` or `ruby` given code that opens a planning document
to write. A script of this plugin's own, wherever a copy of it is kept, is never read so: its scripts draw
the documents, and are run as the report gives them.
Only the documents this plugin names are held (`NNN_answers.md`, `NNN_screens/...`, `kept.md` and
`security.md` in a slice; `design-system.md`, `design-system.html`, `sources.md`, `handoff.md` and a
direction's page where the folder they land in is, on disk, the planning folder): any other file of the
project is the session's and the user's as before.

The build's scripts (`build/`) are asked before each run, but two: `build/steer.py preflight` and `next`, which look
and change nothing, go without a question. `next` with `--do` or `--again` does the build's next thing (its worktree made, a
session started, a pull request opened): it goes without a question only once the user's one yes for that slice is
kept (`steer.py yes SLICE`, itself always asked, writes it in the plugin's data folder: `yes_kept` reads it), and is
asked before every run until then. The builder's own script (`build/build.py`, 0.2.0) is held the same way: `begin` looks and
says what the user's yes covers, and goes without a question; `begin --yes`, which keeps that yes, is always asked; every other
command of it goes without a question once the yes for that slice is kept. Every other script of the build is asked, as
`steer.py` runs them itself.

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
import zlib

FILTERS = {"head", "tail", "grep", "cut", "sort", "uniq", "wc"}
ASKED = {("research/page.py", "fetch"), ("openfacts/openfacts.py", "run"), ("openfacts/openfacts.py", "key"), ("plan/open.sh", None),
         ("startup/audit.sh", "to"), ("startup/audit.sh", "fetch")}
# What a session's shell may be told before a script of this plugin: where the plugin keeps its data, and which browser opens a page.
TOLD = re.compile(r"^(CLAUDE_PLUGIN_DATA|KD_BROWSER|KD_SHOW_PORT)=[^$`;&|<>()\n]*$")
# The build: its scripts are asked, but the one that steers it looking and changing nothing, and doing its next thing once the user's yes is kept.
BUILD, STEER, BUILDER = "build/", "build/steer.py", "build/build.py"
BUILDS = ("note", "check", "gates", "holds", "mutation", "screens", "ready", "read", "deliver")      # the builder's commands that need the user's yes kept
LOOKS, DOES = ("preflight", "next", "prove"), ("--do", "--again")          # `prove`: the stack's proof, the build's own way (0.1.34)
YES = "yes.json"
SEPARATORS = {";", "&&", "||", "|"}
STAGES = "problem|scope-map|requirements|slices?|approach|research|questions|answers|core|open-facts|design|screens|stack|readiness|proven|plan"
DOCUMENT = re.compile(rf"(?:^|/)\d{{3}}_(?:{STAGES})(?:[\w-]*\.md$|/)")            # a stage's document, or a file in its folder
FOLDER = re.compile(rf"(?:^|/)\d{{3}}_(?:{STAGES})(?![\w.-])")                      # a stage's folder, gone into or stood in
BESIDE = re.compile(r"(?:^|/)(?:kept|security)\.md$")
SLICE = re.compile(r"(?:^|/)slice-\d{3}(?![\w-])")
WRITES = re.compile(r"""(?:>>?|\btee\b(?:\s+-a)?)\s*\\?["']?([^\s"'|;&<>]+\.(?:md|html))""")
# `sed` changing a file in place: its words are split as a shell splits them, since its script may hold a `;` inside its quotes
# (a pattern that stopped at the first `;` let such a command through in many runs of 2026-12-05).
SED = re.compile(r"(?<![\w.-])sed\s")
IN_PLACE_FLAG = re.compile(r"-[A-Za-z]*i|--in-place")
# Python given its code in the command itself (`-c`, or `-` or nothing with the code on its input), or a script of it written
# there to be run: what it opens to write, or writes as a path, is a write through the shell like any other (the way round the
# refusal most used in those runs).
INLINE_PYTHON = re.compile(r"(?<![\w.-])python[\d.]*(?:\s+-[A-Za-z]+)*\s*(?:\s-c\b|\s-(?=\s|$)|<<|$|[;&|\n])")
PYTHON_FILE = re.compile(r"""(?:>>?|\btee\b(?:\s+-a)?)\s*\\?["']?[^\s"'|;&<>]+\.py\b""")
STATEMENTS = re.compile(r"\n|;|\\n")   # a new line, a `;`, and a new line as `printf` is given it
NAME = r"""[^\s"'|;&<>(),=+\\]+\.(?:md|html)(?!\w|\.\w)"""
ARGUMENT = r"(?:[^,()\n]|\((?:[^()\n]|\([^()\n]*\))*\))+?"
MODE = r"""\\?["'][rbt]*[wax+][rwaxbt+]*\\?["']"""
OPENED = re.compile(rf"(?:(?<!\w)|(?<=\\n))(?<!os\.)open\(\s*({ARGUMENT})\s*,\s*(?:{MODE}|[^()\n]*\bmode\s*=\s*{MODE})")
WRITTEN = re.compile(rf"\.(?:write_text|write_bytes)\(|\.open\(\s*(?:mode\s*=\s*)?{MODE}")
ASSIGNED = re.compile(r"""(?:.*?["'])??\s*(?:for\s+|with\s+.*\bas\s+)?([A-Za-z_][\w.]*(?:\s*,\s*[A-Za-z_][\w.]*)*)\s*(?:=(?!=)|\bin\b)\s*(.+)$""")
# The documents this plugin names at the top of the planning folder, which no number marks: held only where the folder they land in
# is the planning folder as it is on disk (it holds a first document or a slice's folder), since a project may have a design system
# or a list of sources of its own elsewhere. Met in two runs: `cd planning && sed -i ... design-system.html`, and Python opening
# `design-system.md` after a `cd` into the folder.
TOP_NAME = re.compile(r"(?:^|/)(?:design-system\.(?:md|html)|sources\.md|handoff\.md|direction-[\w-]+\.html)$")
TOP_OF_PLANNING = re.compile(r"\d{3}_(?:problem|scope-map|requirements|slices)(?![a-z])|slice-\d{3}$")
CD = re.compile(r"""(?<![\w./-])cd\s+(?:--\s+)?("[^"\n]*"|'[^'\n]*'|[^\s"';&|<>()]+)""")
# A script run from disk: an interpreter and the file it is given, or a file run by its own path.
RUNS = re.compile(r"(?<![\w.-])(python[\d.]*|sh|bash|zsh|dash|ksh|perl|node|nodejs|ruby)(?=\s)")
RUN_BY_PATH = re.compile(r"""(?:^|[;&|\n(]\s*|\b(?:then|do|else)\s+)(["']?(?:~|\.{0,2}|[A-Za-z]:)/[^\s"';&|<>()]*\.(?:py|sh|pl|rb|js|mjs|cjs)["']?)(?=\s|$|[;&|)])""")
# A script the shell reads into itself, `source FILE` or `. FILE`, where a command begins: run as `sh FILE` runs it.
SOURCED = re.compile(r"(?:^|[;&|\n(]\s*|\b(?:then|do|else)\s+)(source|\.)(?=[ \t])")
KIND = {".py": "python", ".sh": "sh", ".pl": "perl", ".rb": "ruby", ".js": "node", ".mjs": "node", ".cjs": "node"}
READ_AT_MOST = 400_000
# `perl` and `ruby`: the letters of an option that take the rest of the word as their own (a module, a folder, a separator), so that an
# `i` among them is no `-i`. `-i` itself takes the rest as the ending of a copy; `-e` takes the next word as the code.
TAKES_THE_REST = {"perl": "MmIxCDFV", "ruby": "rICEFKTWx"}
# What another language's code writes, with the place of what is written: the name or the expression that says where.
ARG = r"(?:[^,()\n;]|\((?:[^()\n]|\([^()\n]*\))*\))+?"
WRITES_IN = {
    "perl": [re.compile(r"""\bopen\s*\(?\s*(?:my\s+|local\s+)?[\$*\w{}]+\s*,\s*["']\s*\+?>>?[^"',]*["']\s*,\s*(""" + ARG + r""")\s*(?:\)|;|\bor\b|\|\||$)"""),
             re.compile(r"""\bopen\s*\(?\s*(?:my\s+|local\s+)?[\$*\w{}]+\s*,\s*["']\s*\+?>>?\s*([^"'\s>][^"']*)["']"""),
             re.compile(r"""\bpath\(\s*(""" + ARG + r""")\s*\)\s*->\s*(?:spew|append)\w*"""),
             re.compile(r"""\b(?:write_file|append_file|write_text|overwrite_file)\s*\(?\s*(""" + ARG + r""")\s*,""")],
    "node": [re.compile(r"""\b(?:writeFile|appendFile|outputFile)(?:Sync)?\s*\(\s*(""" + ARG + r""")\s*,"""),
             re.compile(r"""\bcreateWriteStream\s*\(\s*(""" + ARG + r""")\s*[,)]"""),
             re.compile(r"""\b(?:open|openSync)\s*\(\s*(""" + ARG + r""")\s*,\s*["'](?:[wa]|r\+)""")],
    "ruby": [re.compile(r"""\b(?:File|IO)\.(?:write|binwrite)\s*\(?\s*(""" + ARG + r""")\s*,"""),
             re.compile(r"""\b(?:File\.open|File\.new|open)\s*\(?\s*(""" + ARG + r""")\s*,\s*(?:mode:\s*)?["'](?:[wa]|r\+)"""),
             re.compile(r"""\bPathname(?:\.new)?\s*\(\s*(""" + ARG + r""")\s*\)\.(?:write|binwrite)\b""")],
}
ASSIGNED_IN = re.compile(r"""(?:^|[\s(,{])(?:(?:my|our|local|const|let|var)\s+)?([$@]?[A-Za-z_]\w*)\s*(?:\|\|)?=(?![=~>])\s*(.+)$""")
# What a path is made of when only a document's NAME is taken, and what says it is then put somewhere that is no planning folder.
NAME_ONLY = re.compile(r"""(?:os\.path\.)?basename\(\s*[^()]*\)|(?:pathlib\.)?(?:Pure)?(?:Posix|Windows)?Path\(\s*[^()]*\)\.(?:name|stem|suffix)\b(?!\s*\()"""
                       r"""|(?<![\w.])[A-Za-z_][\w.]*\.(?:name|stem|suffix)\b(?!\s*[(=])""")
ELSEWHERE = re.compile(r"""["'](?:/tmp|/var/tmp|/private/tmp|/var/folders|/dev/shm)(?:/[^"']*)?["']|\btempfile\.\w+|\bgettempdir\(|\bmkdtemp\(""")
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


def words_from(command, at):
    """The words of the simple command that begins there, split as a shell splits them: what is in quotes stays together, and the
    command ends at a `;`, `&`, `|` or new line outside them."""
    words, word, quote, index = [], None, None, at
    while index < len(command):
        char = command[index]
        if quote:
            if char == quote:
                quote = None
            elif char == "\\" and quote == '"' and index + 1 < len(command):
                index += 1
                word += command[index]
            else:
                word += char
        elif char in "'\"":
            quote, word = char, word or ""
        elif char == "\\" and index + 1 < len(command):
            index += 1
            word = (word or "") + command[index]
        elif char in ";&|\n":
            break
        elif char.isspace() or char in "<>":
            if word is not None:
                words.append(word)
            word = None
        else:
            word = (word or "") + char
        index += 1
    return words if word is None else [*words, word]


def read_script(path):
    """The text of a script on disk, or None where it is not there, is not text or is too long to be one a session wrote."""
    try:
        if not path.is_file() or path.stat().st_size > READ_AT_MOST:
            return None
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError, ValueError):
        return None


def of_a_plugin(path, root):
    """Whether a script is this plugin's own, or any plugin's: under the hook's root, or in a folder that is a plugin's (it or the
    one above holds `.claude-plugin/plugin.json`). Such a script is no helper a session wrote, and this plugin's are the ones that draw."""
    try:
        if root is not None and (path == root or root in path.parents):
            return True
        return any((folder / ".claude-plugin" / "plugin.json").is_file() for folder in list(path.parents)[:3])
    except (OSError, ValueError):
        return False


def planning_folder(folder):
    """Whether this folder, as it is on disk, is the one the planning documents are kept in: it holds one of the first documents or a slice's folder."""
    try:
        return any(TOP_OF_PLANNING.match(entry.name) for _count, entry in zip(range(2000), folder.iterdir()))
    except (OSError, ValueError):
        return False


def folder_at(where, before):
    """The folder the shell is in after the command so far: where the session is, then each `cd` before this point. None where it cannot be told."""
    at = pathlib.Path(where) if where else None
    for moved in CD.findall(before):
        moved = moved.strip("\"'")
        if not moved or moved == "-" or re.search(r"[$`*?]", moved):
            return None
        moved = pathlib.Path(os.path.expanduser(moved))
        at = moved if moved.is_absolute() else at / moved if at is not None else None
    return at


def path_of(name, where, before):
    """The full path of a file named so at this point of the command, or None where it cannot be told."""
    if not name or re.search(r"[$`*?]", name):
        return None
    path = pathlib.Path(os.path.expanduser(name))
    if path.is_absolute():
        return path
    at = folder_at(where, before)
    return at / path if at is not None else None


def tops_the_planning_folder(name, where, before):
    """Whether a file named so is one this plugin names at the top of the planning folder, and lands in that folder as it is on disk."""
    if not TOP_NAME.search(name):
        return False
    path = path_of(name, where, before)
    return path is not None and planning_folder(path.parent)


def is_document(target, before, whole):
    """Whether a file named so is a planning document, given the command before it (a folder gone into) and the whole of it."""
    return bool(DOCUMENT.search(target) or FOLDER.search(before) or (BESIDE.search(target) and SLICE.search(f"{whole}\n{target}")))


def taken_elsewhere(text):
    """An expression with what takes only a document's name out of it (`Path(p).name`, `os.path.basename(p)`), where the rest puts
    that name under a temporary folder: a copy written elsewhere is no write of the document. The text as it was otherwise."""
    rest = NAME_ONLY.sub("", text)
    if rest == text or not ELSEWHERE.search(rest) or SLICE.search(rest) or FOLDER.search(rest) or DOCUMENT.search(rest):
        return text
    return rest


def python_writes_a_document(command, where="", code=None, before=None):
    """Whether Python, given its code in the command (or a script of it written there), opens a planning document to write or
    writes one as a path. `code` is a script read from disk, run by `command` after `before`: the same is asked of it.

    Only a write is looked for, and only one that leads to a planning document: by a name written where the file is opened, or
    by a name the code gave it earlier. Code that reads a document, prints, or writes some other file is left as it was."""
    if code is None:
        run = INLINE_PYTHON.search(command) or PYTHON_FILE.search(command)
        if not run:
            return False
        code, before = command, command[:run.start()]
    # A folder of a stage counts where the shell is in it or goes into it, and then for a name given from there.
    inside = "\n".join([where, *("/" + folder for folder in re.findall(r"""\bcd\s+["']?([^\s"';&|]+)""", before))])
    named = lambda text: any((is_document(name, inside, f"{where}\n{command}") if not name.startswith(("/", "~")) else is_document(name, "", ""))   # noqa: E731
                             or tops_the_planning_folder(name, where, before) for name in re.findall(NAME, text))
    # The names the code gives a planning document, and what is made from them: `p = '.../010_design.md'`, `path = folder / p`.
    given, lines = set(), [found for line in STATEMENTS.split(code) for found in [ASSIGNED.match(line)] if found]

    def leads(text):
        text = taken_elsewhere(text)
        return (named(text) or any(re.search(rf"(?<![\w.]){re.escape(name)}(?!\w)", text) for name in given)
                or ("argv" in text and named(command)))   # a document named after the code, as its argument
    for _again in range(4):
        for found in lines:
            if leads(found.group(2)):
                given |= {name.strip() for name in found.group(1).split(",")}
    if any(leads(found.group(1)) for found in OPENED.finditer(code)):
        return True
    # `<a path>.write_text(...)`: the path is what stands before it in its statement.
    return any(leads(STATEMENTS.split(code[:found.start()])[-1]) for found in WRITTEN.finditer(code))


def told(language, words):
    """How `perl`, `ruby` or `node` is run by these words: (whether it changes its files in place, the code it is given or None, the other words)."""
    in_place, code, rest, index = False, None, [], 1
    while index < len(words):
        word = words[index]
        index += 1
        if word == "--":
            rest += words[index:]
            break
        if language == "node":
            if word in ("-e", "--eval", "-p", "--print", "-pe") and index < len(words):
                code, index = words[index], index + 1
            elif word.startswith(("--eval=", "--print=")):
                code = word.split("=", 1)[1]
            elif word in ("-r", "--require", "--import", "--loader") and index < len(words):
                index += 1
            elif not word.startswith("-") or word == "-":
                rest.append(word)
            continue
        if not word.startswith("-") or word == "-" or word.startswith("--"):
            if not word.startswith("--"):
                rest.append(word)
            continue
        at = 1
        while at < len(word):
            letter = word[at]
            at += 1
            if letter in "0l":            # a separator given as digits, which are no letters of an option
                while at < len(word) and word[at].isdigit():
                    at += 1
            elif letter in TAKES_THE_REST[language]:
                if at == len(word) and letter in ("I" if language == "perl" else "rICEF"):       # its own word follows
                    index += 1
                break
            elif letter == "i":
                in_place = True
                break
            elif letter in "eE":
                if at == len(word) and index < len(words):
                    code, index = words[index], index + 1
                else:
                    code = word[at:]
                break
    return in_place, code, rest


def other_code_writes_a_document(language, code, command, where, before, arguments=()):
    """Whether code of `perl`, `node` or `ruby` opens a planning document to write: by its name where it is opened, by a name the
    code gave it earlier, or as an argument of the command. Code that only reads one, or writes another file, is left."""
    inside = f"{where}\n{before}"
    document = lambda name: (is_document(name, inside, f"{where}\n{command}") if not name.startswith(("/", "~")) else is_document(name, "", "")) \
        or tops_the_planning_folder(name, where, before)   # noqa: E731
    named = lambda text: any(document(name) for name in re.findall(NAME, text))   # noqa: E731
    given, lines = set(), [found for line in STATEMENTS.split(code) for found in [ASSIGNED_IN.search(line)] if found]

    def leads(text):
        return (named(text) or any(re.search(rf"(?<![\w$@.]){re.escape(name)}(?!\w)", text) for name in given)
                or (re.search(r"\bargv\b|\bARGV\b|\bshift\b", text) is not None and any(document(word) for word in arguments)))
    for _again in range(4):
        for found in lines:
            if leads(found.group(2)):
                given.add(found.group(1))
    return any(leads(found.group(1)) for pattern in WRITES_IN[language] for found in pattern.finditer(code))


def given_to(text, arguments):
    """A shell script with what it was given put where it names it: `$1`, `${2}`, `"$@"`."""
    text = re.sub(r"\$\{?([1-9])\}?", lambda found: arguments[int(found.group(1)) - 1] if int(found.group(1)) <= len(arguments) else "", text)
    return re.sub(r"\$[@*]|\$\{[@*]\}", " ".join(arguments), text)


def runs_a_script_that_writes_a_document(command, where, root, depth):
    """Whether the command runs a script that is on disk already (written earlier, with the file tool or by a command) or gives
    `perl`, `node` or `ruby` its code, and that code writes a planning document. A script of this plugin's own is not read: its
    scripts are the ones that draw."""
    found_runs = [(found.start(), found.group(1), None) for found in RUNS.finditer(command)]
    found_runs += [(found.start(1), None, found.group(1)) for found in RUN_BY_PATH.finditer(command)]
    found_runs += [(found.start(1), "sh", None) for found in SOURCED.finditer(command)]
    for start, interpreter, by_path in found_runs:
        words, before = words_from(command, start), command[:start]
        language = "python" if (interpreter or "").startswith("python") else "node" if interpreter == "nodejs" else "sh" if interpreter in ("sh", "bash", "zsh", "dash", "ksh") else interpreter
        in_place, code, rest = False, None, words[1:]
        if by_path:
            script, arguments = words[0] if words else "", words[1:]
            language = KIND.get(pathlib.PurePosixPath(script).suffix)
        elif language in ("perl", "ruby", "node"):
            in_place, code, rest = told(language, words)
            if in_place:
                inside = f"{where}\n{before}"
                if any(is_document(word, inside, inside) or tops_the_planning_folder(word, where, before) for word in rest if re.search(r"\.(?:md|html)$", word)):
                    return True
            fed = re.search(r"<<-?\s*[\"']?(\w+)", command[start:].split("\n", 1)[0])
            if code is None and fed and [word for word in rest if word not in (fed.group(1), "-")] == []:
                code = command[start:]    # its code on its input, written in the command
            script, arguments = (None, rest) if code is not None else (rest[0], rest[1:]) if rest and rest[0] != "-" else (None, [])
        else:
            # `python3 -I /tmp/fix.py x`, `sh ./fix.sh x`: the options before the file are passed over; code given in the command is read elsewhere.
            index = 0
            while index < len(rest) and rest[index].startswith("-") and rest[index] != "-":
                if rest[index] in ("-c", "-m") or (language == "sh" and "c" in rest[index][1:]):
                    index = len(rest)
                    break
                index += 2 if language == "python" and rest[index] in ("-W", "-X") else 1
            if index >= len(rest) or rest[index] == "-":
                continue
            script, arguments = rest[index], rest[index + 1:]
        if code is None:
            path = path_of(script, where, before) if script else None
            if path is None or language is None:
                continue
            try:
                path = path.resolve()
            except OSError:
                continue
            if of_a_plugin(path, root):
                continue
            code = read_script(path)
            if code is None:
                continue
        at = folder_at(where, before)
        here = str(at) if at is not None else where
        if language == "python":
            if python_writes_a_document(command, where, code, before):
                return True
        elif language == "sh":
            if depth < 2 and writes_a_document(given_to(code, arguments), here, root, depth + 1):
                return True
        elif other_code_writes_a_document(language, code, command, where, before, arguments):
            return True
    return False


def writes_a_document(command, where="", root=None, depth=0):
    """Whether the command sends text into a planning document: by a redirect, `tee`, `sed -i`, Python given its code there, another
    language given its code or changing a file in place, or a script on disk that does one of these."""
    for found in WRITES.finditer(command):
        before = command[:found.start()]
        if is_document(found.group(1), f"{where}\n{before}", f"{where}\n{before}") or tops_the_planning_folder(found.group(1), where, before):
            return True
    for found in SED.finditer(command):
        words = words_from(command, found.start())
        if any(IN_PLACE_FLAG.fullmatch(word) or word.startswith(("-i", "--in-place")) for word in words[1:]):
            before = f"{where}\n{command[:found.start()]}"
            if any(is_document(word.strip("\"'\\"), before, before) or tops_the_planning_folder(word.strip("\"'\\"), where, command[:found.start()])
                   for word in words[1:] if re.search(r"\.(?:md|html)[\"'\\]*$", word)):
                return True
    return python_writes_a_document(command, where) or runs_a_script_that_writes_a_document(command, where, root, depth)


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


def data_folder(environ=None, told=None):
    """Where this plugin keeps its data, as its other scripts find it: the folder a command or the hook is told (`CLAUDE_PLUGIN_DATA`), else the one
    the startup hook kept the path of (`~/.kd-dev-team/data-folder`), else `~/.kd-dev-team`."""
    environ = os.environ if environ is None else environ
    home = pathlib.Path(environ.get("HOME") or os.path.expanduser("~"))
    given = told or environ.get("CLAUDE_PLUGIN_DATA") or ""
    if not given:
        try:
            given = (home / ".kd-dev-team" / "data-folder").read_text(encoding="utf-8").strip()
        except (OSError, UnicodeDecodeError):
            given = ""
    return pathlib.Path(given) if given else home / ".kd-dev-team"


def build_folder(data, slice_folder):
    """The folder this plugin keeps a slice's build in, on the user's own machine: the user's yes and what was done.
    One for each slice folder, by its full path, so that two projects with a slice of the same name keep apart."""
    path = pathlib.Path(slice_folder).resolve()
    name = re.sub(r"[^A-Za-z0-9]+", "-", path.name).strip("-") or "slice"
    return pathlib.Path(data) / "builds" / f"{name}-{zlib.crc32(path.as_posix().encode('utf-8')):08x}"


def yes_kept(data, slice_folder):
    """The user's one yes for a slice's build, as `steer.py yes` kept it, or None where none is kept."""
    try:
        kept = json.loads((build_folder(data, slice_folder) / YES).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None
    return kept if isinstance(kept, dict) and kept.get("slice") == pathlib.Path(slice_folder).resolve().as_posix() else None


def steered(words, where, told, environ):
    """Whether these words of the build's steering script go without a question: `preflight`, `next` and `prove` look and change nothing, and
    `next --do` or `prove --do` (or `--again`) does the build's next thing once the user's one yes for that slice is kept."""
    if not words or words[0] not in LOOKS or len(words) < 2:
        return False
    doing = [word for word in words[2:] if word in DOES]
    if not doing:
        return True
    if words[0] not in ("next", "prove"):
        return False
    folder = pathlib.Path(os.path.expanduser(words[1]))
    folder = folder if folder.is_absolute() else pathlib.Path(where or os.getcwd()) / folder
    return yes_kept(data_folder(environ, told), folder) is not None


def built(words, where, told, environ):
    """Whether these words of the builder's script go without a question: `begin` looks, and makes the worktree only under a yes kept already
    (`--yes`, which keeps one, is asked); its other commands go once the user's one yes for that slice is kept."""
    if len(words) < 2 or words[0] not in ("begin", *BUILDS):
        return False
    if words[0] == "begin" and "--yes" not in words:
        return True
    if words[0] == "begin":
        return False
    folder = pathlib.Path(os.path.expanduser(words[1]))
    folder = folder if folder.is_absolute() else pathlib.Path(where or os.getcwd()) / folder
    data = data_folder(environ, told)
    return yes_kept(data, folder) is not None or yes_kept(data, in_project(folder)) is not None


def in_project(folder):
    """A slice's folder inside a build's worktree, as the project's own folder holds it: the yes is kept for that one, and the builder's commands
    are run from the worktree too. A linked worktree's `.git` is a file that names the project's (`gitdir: PROJECT/.git/worktrees/NAME`). The
    folder itself where it is in no linked worktree."""
    folder = pathlib.Path(folder).resolve()
    for above in list(folder.parents)[:4]:
        mark = above / ".git"
        if mark.is_dir():
            break
        try:
            named = mark.read_text(encoding="utf-8").strip() if mark.is_file() else ""
        except (OSError, UnicodeDecodeError):
            named = ""
        if named.startswith("gitdir:"):
            kept = pathlib.Path(named[len("gitdir:"):].strip())
            if kept.parent.name == "worktrees" and kept.parent.parent.name == ".git":
                return kept.parent.parent.parent / folder.relative_to(above)
            break
    return folder


def own_script(words, root, where="", environ=None):
    """Whether these words run one script of this plugin, named by its full path, and not one a question is kept for."""
    told = None
    while words and TOLD.match(words[0]):
        if words[0].startswith("CLAUDE_PLUGIN_DATA="):
            told = words[0].split("=", 1)[1]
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
    if inside.startswith(BUILD):
        return (inside == STEER and steered(rest[1:], where, told, environ)) or (inside == BUILDER and built(rest[1:], where, told, environ))
    first = rest[1] if len(rest) > 1 else None
    return (inside, None) not in ASKED and (inside, first) not in ASKED


def filter_of_its_output(words):
    """Whether these words only cut down what was printed before them: a filter given no file to read."""
    return bool(words) and words[0] in FILTERS and not any("/" in word or word.startswith(("~", ".")) or "$" in word for word in words[1:])


def allowed(command, root, where="", environ=None):
    split = parts(command)
    if split is None:
        return False
    commands, joins = split
    for at, words in enumerate(commands):
        piped_into = at > 0 and joins[at - 1] == "|"
        if piped_into:
            if not filter_of_its_output(words):
                return False
        elif not own_script(words, root, where, environ):
            return False
    return True


def learned(asked, reason, root, environ):
    """A refusal kept in the log to learn from (`learn/learn.py`), where the plugin has one: read only when something is refused."""
    try:
        import importlib.util
        sys.dont_write_bytecode = True      # nothing is left beside the plugin's own files
        spec = importlib.util.spec_from_file_location("learn", pathlib.Path(root) / "learn" / "learn.py")
        learn = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(learn)
        learn.refused(asked, reason, os.environ if environ is None else environ)
    except Exception:   # noqa: BLE001  the log never changes what the hook decides
        pass


def main(given, root, out=sys.stdout, environ=None):
    try:
        asked = json.loads(given)
        if asked.get("tool_name") == "Write":
            if written_again_whole((asked.get("tool_input") or {}).get("file_path") or ""):
                json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                  "permissionDecisionReason": WHOLE}}, out)
                learned(asked, WHOLE, root, environ)
            return 0
        command = (asked.get("tool_input") or {}).get("command") or ""
        if asked.get("tool_name") != "Bash" or not command.strip() or not root:
            return 0
        if writes_a_document(command, asked.get("cwd") or "", pathlib.Path(root).resolve()):
            json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                              "permissionDecisionReason": REFUSED}}, out)
            learned(asked, REFUSED, root, environ)
            return 0
        if allowed(command, pathlib.Path(root).resolve(), asked.get("cwd") or "", environ):
            json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow",
                                              "permissionDecisionReason": "a script of the kd-dev-team plugin, run as its report gives it"}}, out)
    except Exception:   # noqa: BLE001  a hook that fails lets nothing through: the session asks, as it would have
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.stdin.read(), os.environ.get("CLAUDE_PLUGIN_ROOT") or str(pathlib.Path(__file__).resolve().parent.parent)))
