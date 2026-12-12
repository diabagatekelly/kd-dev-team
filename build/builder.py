#!/usr/bin/env python3
"""The builder's script: what a builder calls while it builds one step of a slice, test first, and the gate at the step's commit.

It makes "red, then green" and "nothing of the slice is faked" facts a script recorded, and not lines of a session's report. Every
command is run inside the project's VM, in its copy of the project, and nowhere else; each refusal says what to do next, in one line.

    python3 -I builder.py step SLICE N ROW...           open step N, which holds these rows of the register (a row's name, as the register has it)
    python3 -I builder.py prove SLICE TEST OLD NEW      prove `test-one` (how one test file is run alone) and, where the register has one, `asserted`
                                                        (what the runner prints when a test fails on what it asserts). TEST is step 0's trivial
                                                        test, OLD the words in it to change and NEW what they become, so that it fails
    python3 -I builder.py red SLICE TEST                run the one test file; record that it failed on what it asserts, told by the proven sign.
                                                        Refuses one that passes
    python3 -I builder.py red SLICE TEST OLD NEW ...    the same, shown by words and not by the sign: the test fails as written, and passes once
                                                        the words OLD in it are turned to NEW (a pair for each thing it asserts that fails)
    python3 -I builder.py green SLICE TEST              run it again; record that it passes and what changed. Refuses one no longer the one seen red
    python3 -I builder.py gap SLICE ROW STAGE WORDS     record that the plan does not say what this row needs, and the planning stage whose it is
    python3 -I builder.py audit SLICE                   change each line the step added, one small change at a time, and run the tests. It asks no
                                                        command of a builder: the gate runs it where the step has none, or lines came after it
    python3 -I builder.py resolve SLICE CHANGE deleted  what a change no test noticed meant: the line is deleted,
    python3 -I builder.py resolve SLICE CHANGE test TEST    or TEST fails on that change
    python3 -I builder.py fakes SLICE                   every fake, stub and replaced module in the tests, and which the gate refuses
    python3 -I builder.py next SLICE                    what the open step still lacks that can be seen without a run. Nothing is recorded
    python3 -I builder.py gate SLICE MESSAGE            every refusal of the gate; where none refuses, the step's commit, made by this script

SLICE is the slice's folder, for example planning/slice-001. TEST is a file's path, taken from the project's folder.

What a builder writes that this script reads, in any language, since it is read as text:

    a test is a file          one test (with as many rows as it needs) a file: no script finds where one test ends in every language
    kd-holds: ROW             one line of the test file, in a comment: the criterion it holds, by its name in the register
    kd-branch: ROW: WORDS     or: the branch of that criterion it holds, and what the branch is
    kd-fake: WHAT             in a file among the tests that fakes something: which thing of the design's `Faked:` line it is
    test-one, asserted        two entries of the register, written with `start.py set` and proven by `prove`:
                              test-one    the stack's own test command with {file} ({folder}, {name}, {stem}) where one test file goes
                              asserted    a regular expression found in what that command prints when a test fails on an assertion,
                                          and not when it passes or cannot be run. Left out where the runner prints the same for a
                                          failed assertion and a mistake: each red is then shown by words

What it keeps, in `building/SLICE-NAME/` of the VM's copy and in no commit: the register's stamps and steps (`register.json`), and `audit.json`,
the audit's own record of every change it made (a file apart: it is one step's, large, and written whole at each audit).

What it hands to every run it makes, the clean copy's among them: `KD_REGISTER`, the register's path. A test that reaches the product from
outside reads `start` and `address` there, and the clean copy has no `building/` of its own. The name is this script's own choice: no page
of the plan gives it.

What no script can say in every language is said in the refusal or the answer that meets it, never passed over: see `LIMITS`.

Not held by this script, and so by no script: that each reply of a fake names the research fact it was copied from, and `assumed.md`; that
no limit was raised, no ignore added and no tool's settings edited; that nothing outside the step changed; which test notices which change
(so a branch's test that notices nothing new is not refused); and that a branch's test asserts nothing a criterion's test asserts.

No model, no cost.
"""
import fnmatch
import hashlib
import importlib.util
import json
import os
import pathlib
import re
import shlex
import sys
import tempfile
import time
import zlib

_HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("start", _HERE / "start.py")
start = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(start)
register, stack, last = start.register, start.stack, start.last

AUDIT, FORM = "audit.json", 1
ONE, ASSERTED = "test-one", "asserted"
REGISTER_AT = "KD_REGISTER"        # handed to every run this script makes: where the register is
BY_WORDS = ("red SLICE TEST OLD NEW, OLD the words in the test to turn round and NEW what they become, so that it passes on the code as it stands "
            "(as `assertEqual` and `assertNotEqual`), a pair for each thing it asserts that fails")
PLACES = ("{file}", "{folder}", "{name}", "{stem}")
MARK = re.compile(r"\bkd-(holds|branch|fake):[ \t]*(.*)$")
CLOSES = re.compile(r"\s*(\*/|-->|\*\)|--\]\]|#>|%>|\}\}|-\}|\"{3}|'{3})\s*$")       # what ends a comment after a mark
NAMED = re.compile(r"(^|[_.-])(tests?|specs?)([_.-]|$)", re.I)             # a file whose own name says it is a test
CAMEL = re.compile(r"[a-z0-9](Tests?|Specs?|IT)\.[^.]+$|^Tests?[A-Z]")
PROSE = re.compile(r"\.(md|markdown|txt|rst|adoc)$|(^|/)(LICEN[CS]E|NOTICE|AUTHORS|CHANGELOG)[^/]*$", re.I)
LOCKS = re.compile(r"(^|/)([^/]*\.lock|[^/]*-lock\.[^/]+|go\.sum|[^/]*\.lockb)$")
SETTINGS = re.compile(r"\.(json|toml|ya?ml|cfg|ini|lock|csv|tsv|svg|sum|mod)$", re.I)      # settings or data, and no behaviour. Markup is not here: a line of a page is what a person meets
SECRET_NAME = re.compile(r"(SECRET|TOKEN|PASSWORD|PASSWD|API_?KEY|PRIVATE_?KEY)", re.I)     # a variable of this machine whose value is never written in a file
SECRET_FILE = re.compile(r"^\.env(\.(?!example$|sample$|template$)[\w.-]+)?$|\.pem$|\.key$", re.I)
STAGES = ("problem", "scope map", "requirements", "slice", "approach", "research", "questions", "security", "answers", "open facts", "design", "screens", "stack")
BROKEN = ")]}\n"            # put first in a file, it stops the file being read as code in nearly every language
WAIT = 600                  # seconds one run of one test is given
LIMITS = """What this script cannot say in every language, and says where it is met:
- where one test ends inside a file: a test is a file;
- that a file among the tests with no mark holds no test of its own: it is listed as a helper, and one the step added that the tests pass without is refused;
- that white space in a test says nothing: a test whose lines are only folded or set in another way is taken for the test seen red;
- that a line is a comment, for a kind of file not in its list: such a line is changed like any other;
- that a fake made with no word of faking (a second class written by hand) is one: the audit shows it, as a criterion held by nothing;
- that a made-up value is made up: a value written beside a secret's name is refused."""

# How a line that is all comment begins, by the file's ending, and the pairs that open and close a comment of many lines.
_HASH, _SLASH = (("#",), ()), (("//",), (("/*", "*/"),))
COMMENTS = {**dict.fromkeys("py pyi".split(), (("#",), (('"""', '"""'), ("'''", "'''")))),
            **dict.fromkeys("rb sh bash zsh yml yaml toml pl pm r ex exs tf nim cr jl mk ps1 cfg ini conf".split(), _HASH),
            **dict.fromkeys("js jsx mjs cjs ts tsx mts cts go rs java kt kts c h cc cpp cxx hpp cs swift scala dart groovy gradle zig m mm sol proto scss less".split(), _SLASH),
            "php": (("//", "#"), (("/*", "*/"),)), "css": ((), (("/*", "*/"),)),
            **dict.fromkeys("html htm xml svg vue svelte".split(), ((), (("<!--", "-->"),))),
            **dict.fromkeys("sql hs elm ada adb".split(), (("--",), (("/*", "*/"), ("{-", "-}")))), "lua": (("--",), (("--[[", "]]"),)),
            **dict.fromkeys("erl tex".split(), (("%",), ())), **dict.fromkeys("clj cljs lisp el scm".split(), ((";",), ()))}
STRING = re.compile(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|`(?:\\.|[^`\\\n])*`')
TURNED = {"===": "!==", "!==": "===", "==": "!=", "!=": "==", "<=": "<", ">=": ">", "&&": "||", "||": "&&", "+=": "-=", "-=": "+=", " and ": " or ", " or ": " and ",
          "true": "false", "false": "true", "True": "False", "False": "True", " < ": " <= ", " > ": " >= ", " + ": " - ", " - ": " + "}
TURN = re.compile(r"===|!==|==|!=|<=|>=|&&|\|\||\+=|-=| and | or |\b(?:true|false|True|False)\b| < | > | \+ | - ")
NUMBER = re.compile(r"(?<![\w.$#])\d+(?:\.\d+)?(?![\w.])")
NOTHING = re.compile(r"\W*(else|end|try|finally|do|begin|fi|done|esac|then|pass)?\W*\Z")
FAKING = re.compile(r"mock|stub|fake|monkeypatch|stand[-_ ]?in|\bpatch(\.\w+)*\s*\(|\bspy(On)?\b|\bspies\b|test[-_ ]?double|\b(instance_|class_)?double\s*\(|"
                    r"sys\.modules\s*\[[^\]]*\]\s*=|\b(nock|sinon|proxyquire|rewire|freezegun|timecop|httpretty|wiremock|testdouble)\b|\btd\.replace", re.I)
SECRETS = (("a private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
           ("a cloud access key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
           ("a code host's token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})")),
           ("a live payment key", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{16,}")),
           ("a chat service's token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
           ("a model service's key", re.compile(r"\bsk-(ant-)?[A-Za-z0-9_-]{32,}")),
           ("a signed token", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
           ("a value written beside a secret's name", re.compile(r"(?i)\b\w*(passwd|password|secret|token|api[_-]?key|private[_-]?key)\w*[\"']?\s*[:=]\s*[\"'](?=[^\"'\s]*[0-9])(?=[^\"'\s]*[A-Za-z])[^\"'\s]{12,}[\"']")))


class Refused(Exception):
    """A command refuses: the words say what is wrong and what to do next."""


# --- what a file is, and what a test names -----------------------------------------------------------------------

def among_tests(path):
    return bool(start.TESTS.search(path))


def named_test(path):
    name = path.rsplit("/", 1)[-1]
    return bool(NAMED.search(name) or CAMEL.search(name))


def no_code(read, path):
    """Why a file is not code the audit changes, or '' where it is: the plan's and the build's own, a file under a dotted name (a tool's),
    the manifest and lockfile (the stack's, held by step 0's install), prose, and a kind of file that holds settings or data and no behaviour.
    Markup is code: a line of a page is what a person meets."""
    name = path.rsplit("/", 1)[-1]
    if path.startswith((start.relative(read, read["planning"]) + "/", start.BUILDING + "/")):
        return "the plan's"
    if any(part.startswith(".") for part in path.split("/")):
        return "a tool's"
    if name in stack.MANIFESTS or LOCKS.search(path):
        return "the stack's"
    if PROSE.search(path):
        return "prose"
    return "settings or data" if SETTINGS.search(name) else ""


def text_of(read, path):
    """A file's words, or None where it is not there or is no text."""
    try:
        held = (read["project"] / path).read_bytes()
        return None if b"\0" in held else held.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def content(read, path):
    """A test's content, as a mark: of everything in its file but the white space. The cycle's third step is the stack's own tidying, and a line
    folded another way is the same test; so is an end of line, however a system writes it."""
    held = (read["project"] / path).read_bytes()
    try:
        held = "".join(held.decode("utf-8").split()).encode("utf-8")
    except UnicodeDecodeError:
        pass
    return hashlib.sha256(held).hexdigest()


def lines_in(text):
    """A file's lines with their ends, cut where git cuts them: at a line feed and nowhere else."""
    return re.findall(r"[^\n]*\n|[^\n]+", text)


def marks(text, names):
    """Every mark of a file's words: [{kind: holds | branch | fake, row, words, said}]. A row not in the register is None."""
    found = []
    for line in text.splitlines():
        match = MARK.search(line)
        if not match:
            continue
        kind, said = match.group(1), CLOSES.sub("", match.group(2)).strip().rstrip(".")
        row, words = (said if said in names else None), ""
        if kind == "branch":
            row = next((name for name in sorted(names, key=len, reverse=True) if said.startswith(name + ":")), None)
            words = said[len(row) + 1:].strip() if row else ""
        found.append({"kind": kind, "row": row, "words": words, "said": said})
    return found


def files(machine):
    """Every file of the project that is not ignored, committed yet or not."""
    code, said = machine.git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if code != 0:
        raise Refused(f"git could not list what the project holds ({last(said)}): it is put right in the VM's copy, and the command run again")
    return sorted(name for name in filter(None, said.split("\0")) if (machine.project / name).is_file())


def tests(read, machine, kept):
    """({a test file: its one mark, or why it has none that holds}, [the helpers]) of everything among the tests."""
    names, found, helpers = [row["name"] for row in kept["rows"]], {}, []
    for path in files(machine):
        if not among_tests(path) or no_code(read, path) == "the plan's":
            continue
        text = text_of(read, path)
        held = [mark for mark in marks(text or "", names) if mark["kind"] != "fake"]
        if not held and not named_test(path):
            helpers.append(path)
        elif len(held) != 1:
            found[path] = (f"it carries {len(held)} marks, and a test names one thing: one line `kd-holds: ROW` for a criterion, or `kd-branch: ROW: what the branch is`, in a comment"
                           + ("; a file of helpers is given a name that does not say test or spec" if not held else ""))
        elif held[0]["row"] is None or (held[0]["kind"] == "branch" and not held[0]["words"]):
            found[path] = f"its mark says '{held[0]['said']}', which is no row of the register" + (" followed by a colon and what the branch is" if held[0]["kind"] == "branch" else "")
        else:
            found[path] = held[0]
    return found, helpers


def the_mark(read, machine, kept, test):
    """The one mark of a test file, or the refusal that says what it lacks."""
    project = read["project"].resolve()
    path = (project / test).resolve()
    if project not in path.parents or not path.is_file():
        raise Refused(f"there is no file '{test}' in the project: a test is given as its file's path, taken from the project's folder")
    test = path.relative_to(project).as_posix()
    if not among_tests(test):
        raise Refused(f"{test} is not among the tests: the gate finds a test by its path (a folder or a name that says test or spec), so the file is put there")
    mark = tests(read, machine, kept)[0].get(test)
    if mark is None:
        raise Refused(f"{test} is ignored by the repository, or is the plan's: a test is a file the commit will hold")
    if isinstance(mark, str):
        raise Refused(f"{test}: {mark}. The register's rows: {', '.join(row['name'] for row in kept['rows'])}")
    return test, mark


# --- the step, and the stamps --------------------------------------------------------------------------------------

def open_step(kept):
    """(the number, the record) of the step being built."""
    for number, step in kept.get("steps", {}).items():
        if not step.get("commit"):
            return number, step
    raise Refused("no step is open: a step is opened first, with the `step` command, the rows it holds named")


def stamp(kept, row, what, **said):
    kept["stamped"] = kept.get("stamped", 0) + 1
    return register.stamp(kept, row, what, start.now(), n=kept["stamped"], **said)


def seen(kept, test, what):
    """The last stamp of one kind a test was given, with its row's name, or None."""
    found = [{**each, "row": row["name"]} for row in kept["rows"] for each in row["stamps"] if each.get("what") == what and each.get("test") == test]
    return max(found, key=lambda each: each.get("n", 0)) if found else None


def standing_red(kept, number):
    """The criterion's tests of this step seen red and not yet green: [(the test, its row)]."""
    reds = {each["test"]: row["name"] for row in kept["rows"] for each in row["stamps"]
            if each.get("what") == "red" and each.get("kind") == "holds" and each.get("step") == number}
    return [(test, row) for test, row in reds.items() if (seen(kept, test, "green") or {}).get("n", 0) < seen(kept, test, "red")["n"]]


def standing_gaps(kept):
    """[(the row, its gap's stamp)] for each gap not settled: the plan is as it was when the gap was recorded, and was not drawn again since."""
    return [(row["name"], each) for row in kept["rows"] for each in row["stamps"] if each.get("what") == "gap" and each.get("plan") == kept["plan"]]


def waiting(kept, number):
    """The step's rows that wait on a gap."""
    return list(dict.fromkeys(row for row, each in standing_gaps(kept) if each.get("step") == number))


def standing(read, kept, test):
    """new | changed | red | green: where a test stands, as its file is now."""
    was, passed = seen(kept, test, "red"), seen(kept, test, "green")
    if was is None:
        return "new"
    if was["hash"] != content(read, test):
        return "changed"
    return "green" if passed and passed["n"] > was["n"] else "red"


def tree(read, machine):
    """The project as it stands, as a tree of git's: every file that is not ignored, with no index and no commit touched."""
    index, environ = read["made"] / "index.kept", machine.environ
    machine.environ = {**environ, "GIT_INDEX_FILE": str(index)}
    try:
        index.unlink(missing_ok=True)
        for arguments in (("read-tree", "HEAD"), ("add", "-A", "--", "."), ("write-tree",)):
            code, said = machine.git(*arguments)
            if code != 0:
                raise Refused(f"git could not say what the project holds (`git {' '.join(arguments)}`: {last(said)}): it is put right in the VM's copy, and the command run again")
        return said.split()[-1]
    finally:
        machine.environ = environ
        index.unlink(missing_ok=True)


def changed(machine, old, new):
    """{a file: A, M or D} between two trees or commits."""
    code, said = machine.git("diff", "--name-status", "--no-renames", "-z", old, new)
    if code != 0:
        raise Refused(f"git could not say what changed ({last(said)}): it is put right in the VM's copy, and the command run again")
    parts = said.split("\0")
    return {parts[at + 1]: parts[at].strip()[:1] for at in range(0, len(parts) - 1, 2)}


def added(machine, old, new, path):
    """The numbers of the lines a file gained between two trees, from 1."""
    code, said = machine.git("diff", "-U0", "--no-color", "--no-renames", "--no-ext-diff", old, new, "--", path)
    if code != 0:
        raise Refused(f"git could not say which lines of {path} were added ({last(said)}): it is put right in the VM's copy, and the command run again")
    found = []
    for first, count in re.findall(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", said, re.M):
        found += range(int(first), int(first) + (1 if count == "" else int(count)))
    return found


def key(path, line):
    """A number for a line of a file that stays when the line moves."""
    return zlib.crc32(f"{path}\x1f{line.strip()}".encode("utf-8"))


def code_lines(read, machine, old, new):
    """{a code file: [(its number, the line)] for each line it gained between two trees}, and {a file left alone: why}."""
    found, left = {}, {}
    for path, how in changed(machine, old, new).items():
        if how == "D" or among_tests(path):
            continue
        why, text = no_code(read, path), text_of(read, path)
        if why or text is None:
            left[path] = why or "no text"
            continue
        lines = lines_in(text)
        found[path] = [(number, lines[number - 1]) for number in added(machine, old, new, path) if number <= len(lines)]
    return found, left


# --- running one test ------------------------------------------------------------------------------------------------

def one_test(read, kept, test, proven=True):
    """The command that runs one test file alone, from the register's `test-one`."""
    entry = kept["entries"].get(ONE, {})
    value, whole = entry.get("value", ""), start.command_of(read, "test")
    if not whole:
        raise Refused("the stack names no test command under `## Commands`: that goes back to the stack stage")
    if not value or not any(place in value for place in PLACES) or value.split()[0] != whole.split()[0]:
        raise Refused(f"the register's `{ONE}` does not say how one test file is run alone ('{value}'): it is the stack's own test command (`{whole}`) with {{file}} where the file goes "
                      f"(or {{folder}}, {{name}}, {{stem}}), written with: start.py set SLICE {ONE} \"...\"")
    if proven and not entry.get("proven"):
        raise Refused(f"`{ONE}` is not proven as it stands: the `prove` command proves it on step 0's trivial test, before any red leans on it")
    path = pathlib.PurePosixPath(test)
    for place, word in zip(PLACES, (test, path.parent.as_posix(), path.name, path.name.split(".")[0])):
        value = value.replace(place, shlex.quote(word))
    return value


def asserted(kept, said):
    return bool(re.search(kept["entries"][ASSERTED]["value"], said, re.M))


class Altered:
    """A file changed for one run, or taken away where `text` is None, and put back as it was, whatever happens: kept in the build's folder
    meanwhile, as step 0's broken test is."""

    def __init__(self, read, path, text):
        self.read, self.path, self.text = read, read["project"] / path, text
        self.kept = start.relative(read, self.path) + "\n" + start.base64.b64encode(self.path.read_bytes()).decode("ascii")

    def __enter__(self):
        start.write(start.kept_test(self.read), self.kept)
        if self.text is None:
            self.path.unlink()
            return
        self.path.write_bytes(self.text.encode("utf-8"))
        start.moved_on(self.path)        # a change of the same length, made within a second of the last, is still read as a change

    def __exit__(self, *_error):
        start.put_back(self.read)


def prove(read, machine, kept, test, old, new, out):
    """`test-one`, proven on a test this script breaks three ways itself; and `asserted`, where the register has one, by what the same four runs print."""
    sign = kept["entries"].get(ASSERTED, {}).get("value", "")
    refuse = lambda text: (print(f"- NO: {text}\n`{ONE}` is not proven" + (f", nor `{ASSERTED}`" if sign else "") + ".", file=out), 1)[1]   # noqa: E731
    try:
        re.compile(sign)
    except re.error:
        return refuse(f"the register's `{ASSERTED}` is not a regular expression ('{sign}'): it is what the runner prints when a test fails on an assertion, "
                      f"as `^FAIL: ` for Python's own runner, written with: start.py set SLICE {ASSERTED} \"...\"")
    project = read["project"].resolve()
    path = (project / test).resolve()
    if project not in path.parents or not path.is_file():
        return refuse(f"there is no file '{test}' in the project: step 0's trivial test is given as its path, taken from the project's folder")
    test = path.relative_to(project).as_posix()
    whole = text_of(read, test)
    if whole is None or old == new or whole.count(old) != 1:
        return refuse(f"the words to change (\"{old}\") are in {test} {0 if whole is None else whole.count(old)} times: they name one place in the trivial test, "
                      "and become something else there, so that what it asserts no longer holds")
    command = one_test(read, kept, test, proven=False)
    absent = pathlib.PurePosixPath(test)
    absent = absent.with_name("not-there-" + absent.name).as_posix()
    printed = lambda said: bool(sign) and asserted(kept, said)   # noqa: E731
    wrong = []          # what the sign said that it should not, where the command itself holds
    code, said = machine.vm(command, timeout=WAIT)
    if code != 0:
        return refuse(f"run as written (`{command}`), {test} fails: {last(said)}. `{ONE}` is put right with the `set` command")
    if printed(said):
        wrong.append(f"run as written (`{command}`), {test} passes, and what is printed holds the sign of a failed assertion")
    print(f"- yes: `{command}` passes on {test} as written", file=out)
    with Altered(read, test, whole.replace(old, new)):
        code, said = machine.vm(command, timeout=WAIT)
    if code == 0:
        return refuse(f"with what {test} asserts turned round, `{command}` still passes: it does not run that file. `{ONE}` is put right with the `set` command")
    if sign and not printed(said):
        wrong.append(f"with what {test} asserts turned round, `{command}` fails and prints no such sign (its last words: {last(said)})")
    print("- yes: with what it asserts turned round, it fails", file=out)
    with Altered(read, test, BROKEN + whole):
        code, said = machine.vm(command, timeout=WAIT)
    if code == 0:
        return refuse(f"with {test} made unreadable (a line of closing brackets put first), `{command}` still passes: a mistake in a test would be taken for green. "
                      f"`{ONE}` is put right with the `set` command")
    if printed(said):
        wrong.append(f"with {test} made unreadable (a line of closing brackets put first), `{command}` prints the sign of a failed assertion: "
                     "a mistake in a test could not be told from a failure of what it asserts")
    print("- yes: made unreadable, it fails", file=out)
    code, said = machine.vm(one_test(read, kept, absent, proven=False), timeout=WAIT)
    if code == 0:
        return refuse(f"asked for a file that is not there ({absent}), the command passes: a test that ran nothing would be taken for green. "
                      f"`{ONE}` is put right with the `set` command, so that a file that is not there fails")
    if printed(said):
        wrong.append(f"asked for a file that is not there ({absent}), the command prints the sign of a failed assertion")
    print("- yes: asked for a file that is not there, it fails", file=out)
    at = start.now()
    kept["entries"][ONE].update(holds="how one test file is run alone: the stack's own test command, with {file} where the file goes", by="the builder, before the first red")
    register.proved(kept, ONE, at, f"it ran {test} alone: passed as written, failed with its assertion turned round, failed when unreadable and when not there")
    if sign:
        kept["entries"][ASSERTED].update(holds="a regular expression found in what that command prints when a test fails on what it asserts, and not when it cannot be run",
                                         by="the builder, before the first red", proven=None)
    if sign and not wrong:
        register.proved(kept, ASSERTED, at, "printed when the trivial test's assertion was turned round, and not when it passed, was unreadable or was not there")
    register.save(read["register"], kept)
    if wrong:
        print(f"- NO: {wrong[0]} ('{sign}'). `{ONE}` is proven, and the register says so; `{ASSERTED}` is not: it is made narrower with the `set` command and proven again, "
              f"or, where the runner prints the same for a failed assertion and a mistake, each red is shown by words: {BY_WORDS}", file=out)
        return 1
    if not sign:
        print(f"`{ONE}` is proven, and the register says so. The register has no `{ASSERTED}`, so each red is shown by words: {BY_WORDS}.", file=out)
        return 0
    print(f"- yes: the sign ('{sign}') is printed when what it asserts is turned round, and at no other of these runs", file=out)
    print(f"`{ONE}` and `{ASSERTED}` are proven, and the register says so.", file=out)
    return 0


# --- step, red, green, gap ---------------------------------------------------------------------------------------------

def step(read, machine, kept, number, rows, out):
    steps = kept.setdefault("steps", {})
    if not re.fullmatch(r"[1-9]\d*", number) or number in steps:
        raise Refused(f"'{number}' is not the number of a new step: steps are numbered from 1, and {', '.join(steps) or 'none'} is opened already")
    for other, held in steps.items():
        if not held.get("commit"):
            raise Refused(f"step {other} is open and not committed: its gate comes first (the `gate` command), then the next step is opened")
    for row, each in standing_gaps(kept)[:1]:
        raise Refused(f"the build stopped at a gap ({row}: {each['missing']}), which went to the {each['stage']} stage: no step is opened until it is settled and drawn again there, "
                      "and the register made again with the start's `register` command")
    names = [row["name"] for row in kept["rows"]]
    unknown = [name for name in rows if name not in names]
    if unknown or not rows:
        raise Refused(f"{', '.join(unknown) or 'no row'} is no row of the register: a step names the rows it holds, as the register names them: {', '.join(names)}")
    for name in rows:
        for other, held in steps.items():
            if name in held["rows"] and name not in held.get("waits", []):
                raise Refused(f"{name} is held by step {other} already: a row is in one step, and in a second only where it waited on a gap in the first")
    dirty = machine.git("status", "--porcelain")[1]
    if dirty:
        raise Refused(f"{len(dirty.splitlines())} files are changed and in no commit (the first: {dirty.splitlines()[0][3:]}): a step starts from a commit, so that what it added can be told. "
                      "They are committed with the step they belong to, or removed")
    code, head = machine.git("rev-parse", "HEAD")
    if code != 0:
        raise Refused(f"the VM's copy has no commit to start a step from ({last(head)}): step 0 is committed first")
    steps[number] = {"rows": list(dict.fromkeys(rows)), "base": head.strip(), "opened": start.now(), "commit": ""}
    register.save(read["register"], kept)
    print(f"step {number} is open, from {head.strip()[:7]}: it holds {', '.join(steps[number]['rows'])}. Each is built a criterion at a time: one test file marked `kd-holds: ROW`, "
          "`red`, the least code, `green`.", file=out)
    return 0


def red(read, machine, kept, test, pairs, out):
    number, held = open_step(kept)
    test, mark = the_mark(read, machine, kept, test)
    row = mark["row"]
    if row not in held["rows"]:
        raise Refused(f"{test} names {row}, which step {number} does not hold (it holds {', '.join(held['rows'])}): a step builds its own rows, and a fault met elsewhere is a line of the report")
    found, _helpers = tests(read, machine, kept)
    if mark["kind"] == "holds":
        twin = next((path for path, other in found.items() if path != test and isinstance(other, dict) and other["kind"] == "holds" and other["row"] == row), None)
        if twin:
            raise Refused(f"{twin} names {row} already: one test a criterion. A case is a row of that test, and a branch it cannot reach is marked `kd-branch: {row}: what the branch is`")
        other = next(((path, name) for path, name in standing_red(kept, number) if path != test), None)
        if other:
            raise Refused(f"{other[0]} ({other[1]}) is red and not yet green: one criterion at a time. It is made green first (`green {other[0]}`); "
                          "only a test of a branch is opened beneath a red")
    elif not any(each.get("what") == "red" and each.get("kind") == "holds" for each in register.row(kept, row)["stamps"]):
        raise Refused(f"{test} names a branch of {row}, and no test of {row} itself was seen red: the criterion's own test comes first, and a branch beneath it")
    command = one_test(read, kept, test)
    whole, turned, sign = text_of(read, test), None, kept["entries"].get(ASSERTED, {})
    if pairs:
        if len(pairs) % 2 or whole is None:
            raise Refused(f"the words to turn round come in pairs after the test's file: {BY_WORDS}")
        turned = whole
        for old, new in zip(pairs[::2], pairs[1::2]):
            if old == new or whole.count(old) != 1:
                raise Refused(f"the words to turn round (\"{old}\") are in {test} {whole.count(old)} times and become \"{new}\": they name one place in the test, "
                              "and become something else there")
            turned = turned.replace(old, new, 1)
    elif not sign.get("value"):
        raise Refused(f"the register has no `{ASSERTED}`, so a failed assertion cannot be told from a mistake by what the runner prints: the red is shown by words: {BY_WORDS}")
    elif not sign.get("proven"):
        raise Refused(f"`{ASSERTED}` is not proven as it stands: the `prove` command proves it on step 0's trivial test; or the red is shown by words: {BY_WORDS}")
    code, said = machine.vm(command, timeout=WAIT)
    if code == 0:
        raise Refused(f"{test} passes (`{command}`): nothing is recorded. A test is seen failing before the code that passes it: it asserts what is not built yet, "
                      "or what passes it is taken out until its red is recorded")
    if code in (124, 127) or (turned is None and not asserted(kept, said)):
        raise Refused(f"{test} failed, and not on what it asserts ({last(said)}): " + ("it could not be run, or gave no answer" if code in (124, 127) else
                      f"what is printed has no sign of a failed assertion ('{sign['value']}')")
                      + ". A missing file or a mistake in its setup is put right until the test reaches its assertion and fails there")
    shown, how = {"shown": "sign"}, ""
    if turned is not None:
        with Altered(read, test, turned):
            passed, again = machine.vm(command, timeout=WAIT)
        words = "; ".join(f"\"{old}\" turned to \"{new}\"" for old, new in zip(pairs[::2], pairs[1::2]))
        if passed != 0:
            raise Refused(f"with its words turned round ({words}) {test} still fails ({last(again)}): it does not fail on what those words assert, but on a file or a name "
                          "that is not there, a mistake in its setup, or something more it asserts. What it names is made to exist and to answer wrongly, "
                          "or a pair of words is given for each thing it asserts that fails, and it is seen red again")
        shown, how = {"shown": "turned", "pairs": [list(each) for each in zip(pairs[::2], pairs[1::2])]}, f": it passes with {words}, and is put back as written"
    stamp(kept, row, "red", test=test, hash=content(read, test), kind=mark["kind"], branch=mark["words"], step=number, tree=tree(read, machine), command=command, said=last(said), **shown)
    register.save(read["register"], kept)
    print(f"red: {test} failed on what it asserts ({last(said, 120)}){how}. It holds " + (f"the criterion {row}" if mark["kind"] == "holds" else f"a branch of {row}: {mark['words']}")
          + ". Next: the least code that passes it, then `green`.", file=out)
    return 0


def green(read, machine, kept, test, out):
    number, _held = open_step(kept)
    test, mark = the_mark(read, machine, kept, test)
    was = seen(kept, test, "red")
    if was is None or was.get("step") != number:
        raise Refused(f"{test} was never seen red in this step: `red {test}` comes first, before the code that passes it")
    if was.get("on") and was["hash"] == content(read, test):
        raise Refused(f"{test} was seen red on the change {was['on']} and green without it, by `resolve`: there is nothing more to record")
    command = one_test(read, kept, test)
    if was["hash"] != content(read, test) or was["command"] != command or was["row"] != mark["row"]:
        raise Refused(f"{test} is no longer the test that was seen red: " + ("its content changed" if was["hash"] != content(read, test) else "the way it is run changed")
                      + f" since {was['at']}. It is put back as it was, or seen red again as it stands (`red {test}`), with what passes it taken out")
    now = tree(read, machine)
    moved = sorted(changed(machine, was["tree"], now))
    if not moved:
        raise Refused(f"nothing changed since {test} was seen red: a test that passes with nothing changed is not held by the code. The code that passes it is written, then `green`")
    code, said = machine.vm(command, timeout=WAIT)
    if code != 0:
        raise Refused(f"{test} does not pass yet (`{command}`: {last(said)}): the least code that passes it is written, then `green` again")
    lines = sorted({key(path, line) for path, held in code_lines(read, machine, was["tree"], now)[0].items() for _number, line in held})
    stamp(kept, was["row"], "green", test=test, hash=was["hash"], step=number, changed=moved, lines=lines)
    register.save(read["register"], kept)
    print(f"green: {test} passes, and is the test seen red. Changed since its red: {', '.join(moved)}. Next: tidy, with the stack's own checks; then the next criterion, "
          "or the `gate` when the step's rows are all held.", file=out)
    return 0


def gap(read, machine, kept, row, stage, words, out):
    number, held = open_step(kept)
    names = [each["name"] for each in kept["rows"]]
    if row not in names:
        raise Refused(f"'{row}' is no row of the register: a gap names the criterion it stops, as the register names it: {', '.join(names)}")
    if row not in held["rows"]:
        raise Refused(f"{row} is not held by step {number} (it holds {', '.join(held['rows'])}): a gap is recorded in the step that meets it")
    stage = stage.strip().lower().replace("-", " ")
    if stage not in STAGES:
        raise Refused(f"'{stage}' is no stage of planning: the gap goes to the stage whose it is, one of: {', '.join(STAGES)}")
    if len(words.split()) < 3:
        raise Refused("what is missing is said in a sentence: the rule, the state, the number, the word or what an outside system does that the plan does not say")
    stamp(kept, row, "gap", step=number, stage=stage, missing=words.strip(), plan=kept["plan"])
    register.save(read["register"], kept)
    print(f"gap: {row} waits on the {stage} stage: {words.strip()}. Nothing is decided here in its place. What the gap does not touch is built, then the `gate`: "
          f"the step is committed without {row} and stops there, and the build goes on once the {stage} stage has settled it and the register is made again.", file=out)
    return 0


# --- the audit -----------------------------------------------------------------------------------------------------------

def comments(path, lines):
    """The numbers (from 0) of the lines that are blank or all comment, and whether this kind of file is one whose comments are known."""
    known = COMMENTS.get(path.rsplit(".", 1)[-1].lower() if "." in path.rsplit("/", 1)[-1] else "")
    starts, pairs = known or ((), ())
    found, closing = set(), None
    for at, line in enumerate(lines):
        bare = line.strip()
        if closing:
            found.add(at)
            closing = None if closing in bare else closing
        elif not bare or (starts and bare.startswith(starts)):
            found.add(at)
        else:
            for opens, closes in pairs:
                if bare.startswith(opens):
                    rest = bare[len(opens):]
                    if closes not in rest:
                        found.add(at)
                        closing = closes
                    elif not rest.split(closes, 1)[1].strip():
                        found.add(at)
                    break
    return found, known is not None


def small_changes(path, line):
    """The small changes one line of code takes: [(the kind, the line changed, or None for the line removed)]. One of each kind at most:
    a comparison or a joining word turned round, a number moved by one, a string emptied; and where the line has none of these, the line removed."""
    body = line.rstrip("\r\n")
    end, spans = line[len(body):], [found.span() for found in STRING.finditer(body)]
    inside = lambda at: any(first <= at < after for first, after in spans)   # noqa: E731
    cut = len(body)
    for mark in (COMMENTS.get(path.rsplit(".", 1)[-1].lower()) or ((), ()))[0]:
        for found in re.finditer(re.escape(mark), body):
            if not inside(found.start()) and (found.start() == 0 or body[found.start() - 1].isspace()):
                cut = min(cut, found.start())
    found = []
    turn = next((each for each in TURN.finditer(body) if each.end() <= cut and not inside(each.start())), None)
    if turn:
        found.append(("turned", body[:turn.start()] + TURNED[turn.group(0)] + body[turn.end():] + end))
    count = next((each for each in NUMBER.finditer(body) if each.end() <= cut and not inside(each.start())), None)
    if count:
        whole, _dot, rest = count.group(0).partition(".")
        found.append(("number", body[:count.start()] + str(int(whole) + 1) + _dot + rest + body[count.end():] + end))
    words = next(((first, after) for first, after in spans if after - first > 2 and after <= cut), None)
    if words:
        found.append(("string", body[:words[0] + 1] + body[words[1] - 1:] + end))
    if not found and not NOTHING.match(body[:cut]):
        found.append(("removed", None))
    return found


def changes(read, machine, base, now):
    """Every small change to a line the step added: ([{id, path, line, was, becomes, kind, key}], {a file left alone: why}, the kinds of file whose
    comments are not known). An id is made of the file, the line's own words, which of the same lines it is and the kind of change:
    it stays when a line above is added or deleted."""
    lines_of, left = code_lines(read, machine, base, now)
    found, unknown = [], set()
    for path, held in sorted(lines_of.items()):
        whole = lines_in(text_of(read, path))
        quiet, known = comments(path, whole)
        times = {}
        for number, line in held:
            if number - 1 in quiet:
                continue
            if not known:
                unknown.add(path.rsplit(".", 1)[-1] if "." in path else path)
            nth = times[line.strip()] = times.get(line.strip(), 0) + 1
            for kind, becomes in small_changes(path, line):
                name = "c" + hashlib.sha1(f"{path}\x1f{line.strip()}\x1f{nth}\x1f{kind}".encode("utf-8")).hexdigest()[:8]
                found.append({"id": name, "path": path, "line": number, "was": line.strip(), "becomes": None if becomes is None else becomes.strip(), "kind": kind,
                              "key": key(path, line), "text": "".join(whole[:number - 1] + ([becomes] if becomes is not None else []) + whole[number:])})
    return found, left, sorted(unknown)


def rows_of(kept, number):
    """{a line's key: the row it sits under}: the row of the last test that went from red to green as the line was added."""
    found = {}
    for row in kept["rows"]:
        for each in row["stamps"]:
            if each.get("what") == "green" and each.get("step") == number:
                for line in each.get("lines", []):
                    if found.get(line, (0, ""))[0] < each["n"]:
                        found[line] = (each["n"], row["name"])
    return {line: name for line, (_n, name) in found.items()}


def audit_file(read):
    return read["made"] / AUDIT


def audited(read, number, base):
    """The audit's record of this step, or an empty one."""
    path = audit_file(read)
    try:
        held = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except (OSError, ValueError):
        held = {}
    if held.get("audit") != FORM or held.get("step") != number or held.get("base") != base or not isinstance(held.get("changes"), dict):
        held = {"audit": FORM, "step": number, "base": base, "runs": 0, "seconds": 0.0, "changes": {}}
    return held


def keep_audit(read, held):
    path = audit_file(read)
    beside = path.with_name(path.name + ".writing")
    beside.write_text(json.dumps(held, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    os.replace(beside, path)


def arrow(change):
    return f"{change['id']} {change['path']}:{change['line']} `{change['was']}` " + ("removed" if change["becomes"] is None else f"becomes `{change['becomes']}`")


def audit(read, machine, kept, out):
    number, held = open_step(kept)
    red_now = standing_red(kept, number)
    if red_now:
        raise Refused(f"{red_now[0][0]} is red and not yet green: the audit runs the tests on each change, and they pass first with nothing changed")
    command = start.command_of(read, "test")
    if not command:
        raise Refused("the stack names no test command under `## Commands`: that goes back to the stack stage")
    found, left, unknown = changes(read, machine, held["base"], tree(read, machine))
    record, tied = audited(read, number, held["base"]), rows_of(kept, number)
    began = time.monotonic()
    code, said = machine.vm(command, timeout=WAIT)
    clean = time.monotonic() - began
    if code != 0:
        raise Refused(f"the tests fail with nothing changed (`{command}`: {last(said)}): they are made to pass first, then the audit")
    todo = [each for each in found if each["id"] not in record["changes"]]
    print(f"The audit of step {number}: {len(found)} small changes to the lines it added, {len(todo)} not yet made; the tests take {clean:.1f} seconds a run, "
          f"so about {len(todo) * clean / 60:.1f} minutes.", file=out)
    for name in record["changes"]:
        record["changes"][name]["there"] = False
    for each in found:
        if each["id"] in record["changes"]:
            record["changes"][each["id"]].update(there=True, line=each["line"], row=tied.get(each["key"], ""))
            continue
        began = time.monotonic()
        with Altered(read, each["path"], each["text"]):
            code, said = machine.vm(command, timeout=max(30, int(clean * 4) + 10))
        record["runs"], record["seconds"] = record["runs"] + 1, round(record["seconds"] + time.monotonic() - began, 1)
        record["changes"][each["id"]] = {**{name: each[name] for name in ("path", "line", "was", "becomes", "kind", "key")}, "row": tied.get(each["key"], ""),
                                         "noticed": code != 0, "there": True, "resolved": None}
        keep_audit(read, record)
    keep_audit(read, record)
    return say_audit(kept, held, record, left, unknown, out)


def say_audit(kept, held, record, left, unknown, out):
    there = {name: each for name, each in record["changes"].items() if each["there"]}
    for row in [*held["rows"], ""]:
        under = {name: each for name, each in there.items() if (each["row"] if each["row"] in held["rows"] else "") == row}
        missed = {name: each for name, each in under.items() if not each["noticed"]}
        if not row and not under:
            continue
        title = row or "under no criterion (lines added outside any red to green)"
        if under and len(missed) == len(under):
            print(f"- {title}: nothing fails when its code is broken ({len(under)} changes, none noticed)", file=out)
        else:
            print(f"- {title}: {len(under)} changes, {len(under) - len(missed)} noticed" + ("" if under else ": no line of code was added under it"), file=out)
        for name, each in missed.items():
            done = each["resolved"]
            print(f"  - {'resolved (' + done['how'] + ')' if done else 'NOT NOTICED'}: {arrow({**each, 'id': name})}", file=out)
    if left:
        print(f"- left alone, as no code: {', '.join(f'{path} ({why})' for path, why in sorted(left.items()))}", file=out)
    if unknown:
        print(f"- this script knows no comment mark for files ending {', '.join(unknown)}: a comment there was changed like any other line", file=out)
    open_ = [name for name, each in there.items() if not each["noticed"] and not each["resolved"]]
    print(f"{record['runs']} runs of the tests in {record['seconds']} seconds so far. " + (f"{len(open_)} changes no test noticed: each is one of two things, said with "
          "`resolve CHANGE deleted` (the line was written ahead of any test, and is deleted) or `resolve CHANGE test TEST` (a test was missing, and fails on that change)."
          if open_ else "Every change is noticed or resolved."), file=out)
    return 1 if open_ else 0


def resolve(read, machine, kept, name, how, test, out):
    number, held = open_step(kept)
    record = audited(read, number, held["base"])
    change = record["changes"].get(name)
    survivors = [each for each, said in record["changes"].items() if not said["noticed"] and not said["resolved"]]
    if change is None or change["noticed"]:
        raise Refused(f"'{name}' is " + ("a change a test noticed: there is nothing to resolve" if change else "no change of this step's audit")
                      + f". The changes no test noticed: {', '.join(survivors) or 'none'}")
    found, _left, _unknown = changes(read, machine, held["base"], tree(read, machine))
    now = next((each for each in found if each["id"] == name), None)
    if how == "deleted":
        if now is not None:
            raise Refused(f"the line is still there ({now['path']}:{now['line']} `{now['was']}`): it is deleted, with whatever only it used, then resolved; "
                          f"or a test that fails on the change is written, and named: resolve {name} test TEST")
        change["resolved"] = {"how": "deleted", "at": start.now()}
        keep_audit(read, record)
        print(f"resolved: {name}: the line `{change['was']}` is no longer in {change['path']}: it was written ahead of any test, and is deleted.", file=out)
        return 0
    if how != "test" or not test:
        raise Refused(f"a change no test noticed is one of two things: resolve {name} deleted, or resolve {name} test TEST")
    if now is None:
        raise Refused(f"the line `{change['was']}` is no longer in {change['path']}, so no test can fail on a change to it: it is resolved as deleted: resolve {name} deleted")
    test, mark = the_mark(read, machine, kept, test)
    if mark["row"] not in held["rows"]:
        raise Refused(f"{test} names {mark['row']}, which step {number} does not hold: the test that notices the change is one of this step's")
    command = one_test(read, kept, test)
    code, said = machine.vm(command, timeout=WAIT)
    if code != 0:
        raise Refused(f"{test} fails with nothing changed ({last(said)}): it passes on the code as it stands first, then it is named")
    with Altered(read, now["path"], now["text"]):
        code, said = machine.vm(command, timeout=WAIT)
    if code == 0:
        raise Refused(f"{test} does not fail on that change ({arrow(now)}): it still passes. The test that was missing asserts what the line does; "
                      "where nothing a person or an outside system meets depends on the line, it is deleted")
    hash_ = content(read, test)
    stamp(kept, mark["row"], "red", test=test, hash=hash_, kind=mark["kind"], branch=mark["words"], step=number, tree="", command=command, said=last(said), on=name)
    stamp(kept, mark["row"], "green", test=test, hash=hash_, step=number, changed=[], lines=[])
    register.save(read["register"], kept)
    change["resolved"] = {"how": "test", "test": test, "hash": hash_, "at": start.now()}
    keep_audit(read, record)
    print(f"resolved: {name}: {test} fails on that change ({last(said, 120)}) and passes without it. That is its red and its green, recorded.", file=out)
    return 0


# --- the fake list ---------------------------------------------------------------------------------------------------------

def may_be_faked(read):
    """What the design's `Faked:` line lets a test fake, each as its first words: the whole list of what may be."""
    line = stack.lines_of(read["readiness"]["designed"]["sections"].get("tests", []), "Faked")
    if re.match(r"(nothing|none|no)\b", line, re.I):
        return []
    return [each for each in (plain(part) for part in re.split(r",|\band\b", re.sub(r"\([^)]*\)", "", line))) if each]


def plain(words):
    return re.sub(r"^(the|a|an)\s+", "", " ".join(words.lower().split()).strip(" .`"))


def own_modules(read, machine):
    """The names a test could call a part of the project by: each code file's path without its ending, written with slashes and with dots, and its own name."""
    found = set()
    for path in files(machine):
        if among_tests(path) or no_code(read, path):
            continue
        bare = path.rsplit(".", 1)[0] if "." in path.rsplit("/", 1)[-1] else path
        stem = bare.rsplit("/", 1)[-1]
        found |= {bare, bare.replace("/", ".")} | ({stem} if len(stem) > 2 and stem not in ("__init__", "__main__", "index", "main", "mod", "lib") else set())
    return found


def names_part(line, name):
    """Whether a line names a part of the project by this name: the name stands alone, and is not the end of a path that goes through the tests
    (a stand-in kept among the tests under the name of what it stands for, as `tests.fakes.payright` beside the project's own `payright`)."""
    for found in re.finditer(r"(?<!\w)" + re.escape(name) + r"(?!\w)", line):
        if not among_tests(re.search(r"[\w./-]*$", line[:found.start()]).group(0).replace(".", "/")):
            return True
    return False


def fakes(read, machine, kept):
    """([(the file, the line's number, the line, what it stands for, or '' and why it is refused)], what may be faked)."""
    allowed, own, found = may_be_faked(read), own_modules(read, machine), []
    for path in files(machine):
        text = text_of(read, path) if among_tests(path) and no_code(read, path) != "the plan's" else None
        if text is None:
            continue
        said = [plain(mark["said"]) for mark in marks(text, []) if mark["kind"] == "fake"]
        stands = [next((each for each in allowed if len(name) > 2 and (each.startswith(name) or name.startswith(each))), None) for name in said if name]
        for number, line in enumerate(text.splitlines(), 1):
            if not FAKING.search(line) or MARK.search(line):
                continue
            part = next((name for name in sorted(own, key=len, reverse=True) if names_part(line, name)), None)
            if part:
                why = f"it names `{part}`, a part of this project: nothing of the slice is faked. The test goes in at the product's real entry, and only the wire to an outside system is stood in for"
            elif not said:
                why = ("the file does not say what it stands for: a line `kd-fake: WHAT` names one thing of the design's `Faked:` line ("
                       + (", ".join(allowed) or "which allows nothing") + "), or the fake is taken out")
            elif None in stands:
                why = (f"its file says it stands for '{said[stands.index(None)]}', which the design's `Faked:` line does not allow (" + (", ".join(allowed) or "it allows nothing")
                       + "): what may be faked is the plan's to say, at the design stage, never the build's")
            else:
                why = ""
            found.append((path, number, line.strip(), "" if why else ", ".join(dict.fromkeys(stands)), why))
    return found, allowed


def say_fakes(read, machine, kept, out):
    found, allowed = fakes(read, machine, kept)
    print("The design's `Faked:` line allows: " + (", ".join(allowed) or "nothing") + f". {len(found)} lines of the tests fake, stub or replace something:", file=out)
    for path, number, line, stands, why in found:
        print(f"- {'REFUSED' if why else 'at the wire'}: {path}:{number} `{line}`: " + (why or f"stands for {stands}"), file=out)
    print("Found by the words a fake is written with, in the files among the tests. Not found here: a fake written with none of those words, "
          "which the audit shows as a criterion held by nothing, and the readers find.", file=out)
    return 1 if any(why for *_rest, why in found) else 0


# --- the gate ------------------------------------------------------------------------------------------------------------------

def gate_tests(read, machine, kept, number, held, moved, now):
    """Each test the step added has its red, whose content is its content now, and its green after it."""
    found, _helpers = tests(read, machine, kept)
    wrong = [f"{path} was removed, and it is a test an earlier step left: it is put back" for path, how in moved.items() if how == "D" and among_tests(path) and named_test(path)]
    mine = [path for path in found if path in moved]
    for path in mine:
        mark, was, passed = found[path], seen(kept, path, "red"), seen(kept, path, "green")
        if isinstance(mark, str):
            wrong.append(f"{path}: {mark}")
        elif was is None:
            wrong.append(f"{path} has no recorded red: it is seen failing first (`red {path}`), with what passes it taken out")
        elif was["hash"] != content(read, path):
            wrong.append(f"{path} is not the test that was seen red: its content changed since. It is put back, or seen red again as it stands (`red {path}`)")
        elif passed is None or passed["n"] < was["n"]:
            wrong.append(f"{path} was seen red and never green: `green {path}`")
    return wrong, f"each of the {len(mine)} tests the step added or changed has its recorded red, on the content it has now, and its green"


def gate_names(read, machine, kept, number, held, moved, now):
    """Every row of the step is named by one test, and every test of the step names a row of the step or a branch of one."""
    found, helpers = tests(read, machine, kept)
    waits, wrong = waiting(kept, number), []
    holds = {}
    for path, mark in found.items():
        if isinstance(mark, dict) and mark["kind"] == "holds":
            holds.setdefault(mark["row"], []).append(path)
        if isinstance(mark, dict) and path in moved and mark["row"] not in held["rows"]:
            wrong.append(f"{path} names {mark['row']}, which step {number} does not hold: it names a row of this step, or is left for the step that holds that row")
    for row in held["rows"]:
        if len(holds.get(row, [])) > 1:
            wrong.append(f"{row} is named by {len(holds[row])} tests ({', '.join(holds[row])}): one test a criterion; the second becomes rows of the first, or names a branch")
        elif not holds.get(row) and row not in waits:
            wrong.append(f"{row} is named by no test: its test is written and seen red (`kd-holds: {row}`), or what the plan lacks for it is recorded with the `gap` command")
    mine = [path for path in helpers if path in moved]
    return wrong, (f"each of the step's {len(held['rows'])} rows is named by one test" + (f", but {', '.join(waits)}, which waits on a gap" if waits else "")
                   + ", and every test names a row of the step or a branch of one" + (f"; taken as helpers, since they carry no mark and their names do not say test: {', '.join(mine)}" if mine else ""))


def unmade(read, machine, number, held, now):
    """The small changes the audit has not made yet: the step was never audited, or lines came after its audit."""
    record = audited(read, number, held["base"])["changes"]
    return [each for each in changes(read, machine, held["base"], now)[0] if each["id"] not in record]


def gate_audit(read, machine, kept, number, held, moved, now):
    """Every change the audit made that no test noticed is resolved. The changes not yet made are the gate's own to make (`unmade`)."""
    found, _left, _unknown = changes(read, machine, held["base"], now)
    record = audited(read, number, held["base"])["changes"]
    found = [each for each in found if each["id"] in record]
    wrong = [f"no test noticed {arrow({**record[each['id']], 'id': each['id'], 'line': each['line']})}: resolve {each['id']} deleted, or resolve {each['id']} test TEST"
             for each in found if not record[each["id"]]["noticed"] and not record[each["id"]]["resolved"]]
    return wrong, f"the audit made {len(found)} small changes to the lines the step added, and each was noticed by the tests or is resolved"


def gate_fakes(read, machine, kept, number, held, moved, now):
    found, allowed = fakes(read, machine, kept)
    return ([f"{path}:{number} `{line}`: {why}" for path, number, line, _stands, why in found if why],
            f"{len(found)} lines of the tests fake something, each at the wire the design allows (" + (", ".join(allowed) or "nothing") + ")")


def gate_plan(read, machine, kept, number, held, moved, now):
    inside = start.relative(read, read["planning"]) + "/"
    names = [path for path in moved if path.startswith(inside)]
    return ([f"{len(names)} documents of the plan are not as they were when the step began (the first: {names[0]}): each is put back (git checkout {held['base'][:7]} -- {names[0]}). "
             "A change to the plan is made at the stage whose it is, and a thing the plan lacks is a `gap`"] if names else []), "the plan's documents are byte for byte as they were"


def never_committed(path, pattern):
    """Whether a path is one the stack's `Ignored:` line names: a folder (`.venv/`), a path, or a name with a star, at any depth."""
    parts = path.split("/")
    if pattern.endswith("/"):
        return pattern.strip("/") in parts[:-1]
    return fnmatch.fnmatch(path, pattern.lstrip("/")) if "/" in pattern else any(fnmatch.fnmatch(part, pattern) for part in parts)


def gate_secrets(read, machine, kept, number, held, moved, now):
    wrong = []
    patterns = [each.strip().strip("`") for each in re.split(r"[,;]", start.repository(read, "Ignored")) if each.strip().strip("`")]
    code, listed = machine.git("ls-tree", "-r", "--name-only", "-z", now)
    if code != 0 or not patterns:
        return [("git could not list what the commit would hold" if code != 0 else "the stack's `Ignored:` line names nothing, so what is never committed cannot be told")
                + ": cannot be answered, and a gate does not pass on a guess. " + ("It is put right in the VM's copy" if code != 0 else "That goes back to the stack stage")], ""
    ignored = {line.strip() for line in (text_of(read, ".gitignore") or "").splitlines()}
    for each in patterns:
        if not {each, each.rstrip("/"), "/" + each} & ignored:
            wrong.append(f"`.gitignore` no longer holds `{each}`, which the stack says is never committed: the line is put back as the stack wrote it")
    data = kept["entries"].get("data", {}).get("value", "").strip().strip("/")
    for path in filter(None, listed.split("\0")):
        hit = next((each for each in patterns if never_committed(path, each)), None)
        if hit:
            wrong.append(f"{path} would be committed, and the stack says `{hit}` is never committed: it is taken out of the tree, and the line is put back in .gitignore")
        elif data and (path == data or path.startswith(data + "/")):
            wrong.append(f"{path} would be committed, and `{data}/` is where the product keeps what it is given (the register's `data`): what a product stored is never committed. "
                         "It is taken out of the tree; a made-up file for the tests is kept with the tests")
        elif SECRET_FILE.search(path.rsplit("/", 1)[-1]):
            wrong.append(f"{path} would be committed, and a file of that name holds settings or a key: it is taken out of the tree; whether its name goes in .gitignore is the stack stage's to say")
    named = {each.strip(" `") for each in kept["entries"].get("settings", {}).get("value", "").split(",")}
    values = {name: value for name, value in machine.environ.items() if len(value) >= 8 and (name in named or SECRET_NAME.search(name))}
    for path, how in moved.items():
        text = text_of(read, path) if how in ("A", "M") else None
        lines = lines_in(text or "")
        for at in (added(machine, held["base"], now, path) if text else []):
            line = lines[at - 1] if at <= len(lines) else ""
            kind = next((name for name, shape in SECRETS if shape.search(line)), None)
            if kind:
                wrong.append(f"{path}:{at} holds what reads as {kind}: no secret is in the tree. A real one is taken out and made new by its owner; a made-up one is made at run time or read from the environment, "
                             "since no script can tell it from a real one")
            for name in (name for name, value in values.items() if value in line):
                wrong.append(f"{path}:{at} holds the value this machine has for {name}: a secret is read from the settings where it is used and written in no file. It is taken out")
    return wrong, ("no file the stack says is never committed is in the tree (" + ", ".join(patterns) + "), and each of those lines is still in .gitignore; nothing under the register's `data`, "
                   "and no file named as settings or a key; no added line reads as a secret or holds the value this machine has for a setting. "
                   "Not looked at, since no script can: whether a made-up file is made up")


def clean_check(read, machine, commit):
    """The stack's check run on the commit itself, in a new folder that holds what the commit holds and nothing else: (how it ended, what it said)."""
    install, check = start.command_of(read, "install"), start.command_of(read, "check")
    if not install or not check:
        return 1, "the stack names no install or no check command under `## Commands`: that goes back to the stack stage"
    with tempfile.TemporaryDirectory(prefix="kd-clean-") as folder:
        copy = pathlib.Path(folder).resolve() / "copy"
        code, said = machine.git("worktree", "add", "--detach", str(copy), commit)
        if code != 0:
            return code, f"a clean copy of the commit could not be made ({last(said)})"
        try:
            for command in (install, check):
                code, said = machine.vm(command, at=copy)
                if code != 0:
                    return code, f"`{command}` fails there: {last(said)}"
        finally:
            machine.git("worktree", "remove", "--force", str(copy))
            machine.git("worktree", "prune")
    return 0, f"`{check}` passes on the commit itself, in a new folder that held what the commit holds and nothing else, after `{install}`"


def counts(read, machine, kept, number, held, moved, now):
    """What is recorded on the step and never gated, nor said to a builder: tests a criterion, branch tests, lines of test to lines of code."""
    found, _helpers = tests(read, machine, kept)
    branches = sum(1 for path, mark in found.items() if path in moved and isinstance(mark, dict) and mark["kind"] == "branch")
    lines = {True: 0, False: 0}
    for path, how in moved.items():
        text = text_of(read, path) if how in ("A", "M") and not no_code(read, path) else None
        if text is not None:
            whole = lines_in(text)
            lines[among_tests(path)] += sum(1 for at in added(machine, held["base"], now, path) if at <= len(whole) and whole[at - 1].strip())
    ratio = lines[True] / lines[False] if lines[False] else 0.0
    return (f"said, never gated: one test a criterion; {branches} tests of a branch; {lines[True]} lines of test to {lines[False]} of code"
            + (f" ({ratio:.1f} to one" + (": over two to one, which is said in the pull request)" if ratio > 2 else ")") if lines[False] else "")
            + ". Assertions a test are not counted: no script finds an assertion in every language")


def idle(read, machine, kept, moved):
    """The files the step added among the tests that carry no mark and that nothing needs: with each taken away in turn, the tests still pass.
    Such a file could hold tests of its own that no red was ever recorded for."""
    command, found = start.command_of(read, "test"), []
    for path in tests(read, machine, kept)[1]:
        text = text_of(read, path)
        if moved.get(path) != "A" or (text is not None and not text.strip()):
            continue        # an empty file holds no test
        with Altered(read, path, None):
            code, _said = machine.vm(command, timeout=WAIT)
        if code == 0:
            found.append(path)
    return found


CHECKS = (gate_tests, gate_names, gate_audit, gate_fakes, gate_plan, gate_secrets)


def gate(read, machine, kept, message, out):
    number, held = open_step(kept)
    if not message.strip():
        raise Refused("the step's commit has a message: gate SLICE \"what the step adds, in a line\"")
    now = tree(read, machine)
    moved = changed(machine, held["base"], now)
    found = [check(read, machine, kept, number, held, moved, now) for check in CHECKS]
    late = unmade(read, machine, number, held, now)
    if late and not any(wrong for wrong, _said in found):       # the audit asks no command: it is run here, at the end of the step
        audit(read, machine, kept, out)
        found[CHECKS.index(gate_audit)], late = gate_audit(read, machine, kept, number, held, moved, now), []
    for wrong, said in found:
        print("\n".join(f"- NO: {each}" for each in wrong) if wrong else f"- yes: {said}", file=out)
    refuse = lambda text: (print(f"- NO: {text}\nThe gate refuses step {number}: nothing is committed.", file=out), 1)[1]   # noqa: E731
    if any(wrong for wrong, _said in found):
        return refuse((f"{len(late)} small changes to the lines the step added are not yet made by the audit (the first: {late[0]['path']}:{late[0]['line']}): the gate makes them itself, "
                       "once nothing else is refused. " if late else "")
                      + "The tests and the stack's check were not run: what is refused above is put right first, each as its line says, then the `gate` again")
    if not moved:
        return refuse("the step added nothing: there is nothing to commit")
    command = start.command_of(read, "test")
    if not command:
        return refuse("the stack names no test command under `## Commands`: that goes back to the stack stage")
    code, said = machine.vm(command, timeout=WAIT)
    if code != 0:
        return refuse(f"the tests do not pass as the step stands (`{command}`: {last(said)}): they are made to pass first, then the `gate` again")
    lazy = idle(read, machine, kept, moved)
    if lazy:
        return refuse("\n- NO: ".join(f"{path} is among the tests, carries no mark, and the tests pass without it: where it holds a test, the test is put in a file whose name says test, "
                                      "marked `kd-holds: ROW` or `kd-branch: ROW: what the branch is`, and seen red; where nothing needs it, it is taken out" for path in lazy))
    print(f"- yes: the tests pass as the step stands (`{command}`), and no file the step added among the tests is one they pass without", file=out)
    code, commit = machine.git("commit-tree", now, "-p", held["base"], "-m", message.strip())
    if code != 0 or machine.git("rev-parse", "HEAD")[1].strip() != held["base"]:
        return refuse((f"the commit could not be made ({last(commit)}): the name and address commits are made as are set in the VM's copy, as the stack's `Commits as:` says" if code != 0
                       else f"something was committed since the step was opened at {held['base'][:7]}: a step is one commit, and this script makes it. The commit is taken back, keeping the files: "
                            f"git reset --soft {held['base'][:7]}"))
    commit = commit.split()[-1]
    code, said = clean_check(read, machine, commit)
    if code != 0:
        return refuse(f"the stack's check is not green from a clean state: {said}. It is put right in the project, and the `gate` run again; "
                      "what passes only beside a file the commit does not hold does not pass")
    if tree(read, machine) != now:
        return refuse("the project changed while the gate checked it: the `gate` is run again, on the project as it stands now")
    print(f"- yes: {said}", file=out)
    code, said = machine.git("reset", "-q", commit)
    if code != 0:
        return refuse(f"the commit {commit[:7]} was made and the branch could not be moved to it ({last(said)}): git reset {commit[:7]}")
    waits = waiting(kept, number)
    held.update(commit=commit, at=start.now(), waits=waits, said=counts(read, machine, kept, number, held, moved, now),       # the figures are recorded, and not said to a builder
                fakes=[{"file": path, "line": line, "says": says, "stands for": stands} for path, line, says, stands, _why in fakes(read, machine, kept)[0]])
    register.save(read["register"], kept)
    print(f"Step {number} is committed: {commit[:7]} {message.strip()}" + (f"\nThe build stops here: {', '.join(waits)} waits on a gap, which goes to its planning stage; "
          "once it is settled there and the register made again, a step is opened for it." if waits else ""), file=out)
    return 0


def next_(read, machine, kept, out):
    """What the open step lacks that can be seen without a run, and where each of its tests stands. Nothing is recorded."""
    number = next((number for number, step in kept.get("steps", {}).items() if not step.get("commit")), None)
    if number is None:
        gaps = standing_gaps(kept)
        print("No step is open. " + (f"The build stopped at a gap ({gaps[0][0]}), which went to the {gaps[0][1]['stage']} stage: no step is opened until it is settled there "
                                     "and the register made again." if gaps else "The next is opened with the `step` command, the rows it holds named."), file=out)
        return 0
    held = kept["steps"][number]
    now = tree(read, machine)
    moved = changed(machine, held["base"], now)
    print(f"Step {number} ({', '.join(held['rows'])}), open since {held['opened']}:", file=out)
    for path, mark in sorted(tests(read, machine, kept)[0].items()):
        if path in moved:
            names = "no mark that holds" if isinstance(mark, str) else f"holds {mark['row']}" if mark["kind"] == "holds" else f"a branch of {mark['row']}: {mark['words']}"
            print(f"- {path}: {names}: {standing(read, kept, path)}", file=out)
    wrong = [each for check in CHECKS for each in check(read, machine, kept, number, held, moved, now)[0]]
    print("\n".join(f"- NO: {each}" for each in wrong) if wrong else
          "- nothing is lacking that can be seen without a run: the `gate` runs the tests, and the stack's check from a clean state", file=out)
    late = unmade(read, machine, number, held, now)
    if late:
        print(f"- {len(late)} small changes to the lines the step added are not yet made by the audit (the first: {late[0]['path']}:{late[0]['line']}): "
              "the gate makes them itself, once nothing else is refused", file=out)
    waits = waiting(kept, number)
    if waits:
        print(f"- waiting on a gap, and left out of this step's commit: {', '.join(waits)}", file=out)
    return 0


# --- the commands ---------------------------------------------------------------------------------------------------------------

COMMANDS = {"step": 4, "prove": 5, "red": 3, "green": 3, "gap": 5, "audit": 2, "resolve": 4, "fakes": 2, "next": 2, "gate": 3}


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in COMMANDS or len(arguments) < COMMANDS[arguments[0]]:
        print(__doc__, file=out)
        return 2
    command, folder, rest = arguments[0], arguments[1], arguments[2:]
    if start.questions.absent(folder):
        print(start.questions.absent(folder), file=out)
        return 1
    read = start.load(folder)
    machine = machine or start.Machine(read["project"])
    try:
        if machine.where() != "inside":
            raise Refused(start.INSIDE_ONLY)
        back = start.put_back(read)
        if back:
            print(f"- {back} had been left changed or taken away by a run that was stopped: it is put back as it was", file=out)
        try:
            kept = register.load(read["register"])
        except register.Unreadable as error:
            raise Refused(str(error)) from None
        if kept is None:
            raise Refused(f"the build of {read['folder'].name} has not started: there is no register yet. The start's `start` command makes it, on the user's own machine")
        if start.state(read, kept).startswith("stale"):
            raise Refused("the plan changed after the register was made: the register is made again first, with the start's `register` command, and what the build wrote in it is kept")
        if not kept.get("step 0"):
            raise Refused("step 0 is not proven: no step is built on it until the start's `step0` command has proven it")
        machine.environ = {**machine.environ, REGISTER_AT: str(read["register"])}
        if command == "step":
            return step(read, machine, kept, rest[0], rest[1:], out)
        if command == "prove":
            return prove(read, machine, kept, rest[0], rest[1], rest[2], out)
        if command == "red":
            return red(read, machine, kept, rest[0], rest[1:], out)
        if command == "green":
            return green(read, machine, kept, rest[0], out)
        if command == "gap":
            return gap(read, machine, kept, rest[0], rest[1], " ".join(rest[2:]), out)
        if command == "audit":
            return audit(read, machine, kept, out)
        if command == "resolve":
            return resolve(read, machine, kept, rest[0], rest[1], rest[2] if len(rest) > 2 else "", out)
        if command == "fakes":
            return say_fakes(read, machine, kept, out)
        if command == "next":
            return next_(read, machine, kept, out)
        return gate(read, machine, kept, " ".join(rest), out)
    except Refused as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
