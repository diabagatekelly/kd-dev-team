#!/usr/bin/env python3
"""The readers' scripts at the end of a slice (stages 20 and 21): what each reader is given, and each reader's file read back.

    python3 -I read.py cold SLICE DEST     the cold copy a cold reader is given, made at DEST (a new or empty folder) from the project as it
                                           stands: every file git does not ignore, committed or not, but the planning folder and `building/`,
                                           in a new repository of one commit with no remote and no history. `.kd/` stays: the build's tests
                                           read the entries and each state's sentences there, and every commit of the build holds it
    python3 -I read.py items SLICE         the items a walk must list, one a line: its name, then ": " and what it is. A name is
                                           `row NAME` for each row built (below); `state S1` for each state of `.kd/shown-words.json`, or
                                           `state S1 way N` for each way in where the screens give more than one (their `Enters by:` with
                                           its ways written "...; or ..."); `answer A913` for each answer whose harm is high or medium; and
                                           `either way T1` for each open fact's `Either way:`; and `frame ROW` for each row a journey kept a
                                           still frame of (`end.py journeys`), with the picture's path, judged from the picture alone. An answer an open fact names is walked by that
                                           fact's `Either way` and not listed again. All are cut to the rows built: a row of the plan not built
                                           is no item, nor an answer that is such a row, nor a state that only such rows name (a state no row
                                           names stays). Where the build's folder holds `walk-left.json` (laid by the end in the room of a
                                           late walk alone, below), only the items it names are printed, and `walk` checks only those
    python3 -I read.py walk SLICE FILE     a walk's file read: one line of JSON an item, {"item": NAME, "result": "holds" | "does not hold" |
                                           "could not be reached", "did": "what was done"}. It is refused where a line is not of this form,
                                           names an item `items` does not print or one already listed, or where an item is left unlisted.
                                           Printed: the counts, and every line that did not hold or could not be reached
    python3 -I read.py findings FILE       a reader's findings read: one line of JSON a finding, {"place": "path:line, or an address of the
                                           product", "meets": "what a person or the wire would meet", "command": "the command that showed it,
                                           or empty", "ran": true | false, "grave": true | false}, no other key; `ran` is false where `command`
                                           is empty. Refused with each line that is not so, and why
    python3 -I read.py match SLICE GROUPS FINDINGS...
                                           the matching session's file of groups, [{"defect": "words", "findings": ["READER:LINE", ...]}],
                                           READER being a findings file's name without its ending and LINE its line, from 1. A walk's file
                                           may be among FINDINGS: its lines that do not hold are its findings, the others need no group.
                                           Refused where a finding is in two groups or in none, or a group names no finding of the files.
                                           Printed: the defects, how many readers found each, and an estimate of how many no reader found
    python3 -I read.py handed SLICE        what the readers are handed from the build's own records, a short list a text can include: what
                                           the builder's script recorded at each step's gate (`end.py mutation`'s list: the tests never seen
                                           failing on what they assert, those written after their code, the rows built before their tests,
                                           the marks shortened, the limits knowingly not met); the mutation tool's survivors where the end's
                                           record (`end.json`) holds them; each line of a test the slice added that holds a value the plan's
                                           pages mark as an example; and each state entered more than one way, with whether any test of the
                                           slice holds the words of the link or button that leads in from another state. The tests
                                           reader is handed besides, first: each step's audit, the changes no test noticed (`audit-N.json`,
                                           its first 40, how many more and where the whole is), so that it reads the survivors and does
                                           not make its own; and the slice's tests measured (`end.py tests`, as `end.json` keeps it, each
                                           list's first 10). This command prints the tests reader's, the others' being the rest of it

SLICE is the slice's folder, for example planning/slice-001.

A late walk. Where the plan is drawn again during the build's end and more items are built after the walk was read, the end starts one more walk
handed only the items no walk lists, its file kept beside the first as `walk-2.jsonl` (then `walk-3`), so that the first walk's findings keep their
names. The walks are read together (`read_walks`): each item listed by exactly one. A late walk is the walk's, one reader and not another, where
readers are counted (`reader_of`).

What is built is read from the register's own record of the steps (`steps`, written by the builder's script): a row is built where a step the
gate has committed (its `commit` written) holds it and does not hold it as waiting on a gap (`waits`). A step opened and not committed, and a
row of the register no gated step holds, are not built; where every step is gated that is every row, as at a slice's end. A register cut to
the rows its steps built (the fixture's end place) reads the same. Where no step is gated, `items`, `walk` and `handed` refuse: nothing is
built. What `handed` lists of the gate's records is of the gated steps alone. These commands read files and run nothing a builder wrote, so they run anywhere:
the register is read where it lies (`building/SLICE-NAME/register.json`), never asked of a VM. `cold` runs git, and only in DEST.

The estimate of what no reader found. Each reader is one look at the same build; a defect found by one reader alone says the readers miss
things, one found by two says how often they overlap. Readers differ in power and defects in how easily they are seen, so an estimator that
supposes every reader equal (Lincoln and Petersen's) would count low. Chao's estimator for several looks (its incidence form, bias-corrected)
holds as a lower bound however unequal they are:

    unfound = (m - 1) / m * f1 * (f1 - 1) / (2 * (f2 + 1))

m being the number of readers, f1 the defects found by exactly one, f2 by exactly two. It cannot be made with fewer than two readers, nor with
no defect found; that is said in its place. It is a floor, said as about so many, never a count. (Chao, 1987, Biometrics 43; Chao, 1984.)

The exit is 0 where the file read holds (whatever it says of the build), 1 where it is refused, 2 for a command not written as above. No model,
no cost.
"""
import collections
import importlib.util
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


end = _load("end", _HERE / "end.py")
builder, start = end.builder, end.start

RESULTS = ("holds", "does not hold", "could not be reached")
FINDING = {"place": str, "meets": str, "command": str, "ran": bool, "grave": bool}
STEP = {"item": str, "result": str, "did": str}
REAL_HARM = ("high", "medium")
WAYS = re.compile(r";\s*or\s+", re.I)
COLD = {"GIT_AUTHOR_NAME": "A cold copy", "GIT_AUTHOR_EMAIL": "cold@copy.example", "GIT_AUTHOR_DATE": "2026-01-01T00:00:00+00:00",
        "GIT_COMMITTER_NAME": "A cold copy", "GIT_COMMITTER_EMAIL": "cold@copy.example", "GIT_COMMITTER_DATE": "2026-01-01T00:00:00+00:00"}


class Refused(Exception):
    """The command cannot be answered: the words say why, and what to do next."""


# --- the cold copy ---------------------------------------------------------------------------------------------------

def git(folder, *arguments, environ=None):
    done = subprocess.run(["git", "-C", str(folder), *arguments], capture_output=True, env=environ)
    return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace")


def cold(read, dest):
    """The cold copy at DEST: [the files it holds]."""
    project, dest = read["project"], pathlib.Path(dest)
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise Refused(f"{dest} holds something already: a cold copy is made in a folder that is new or empty")
    code, said = git(project, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if code != 0:
        raise Refused(f"git could not list what the project holds ({start.last(said)})")
    planning = start.relative(read, read["planning"]) + "/"
    held = sorted(name for name in filter(None, said.split("\0"))
                  if not name.startswith((planning, start.BUILDING + "/")) and (project / name).is_file())
    dest.mkdir(parents=True, exist_ok=True)
    for name in held:
        (dest / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(project / name, dest / name)
        shutil.copymode(project / name, dest / name)
    none = dest / ".git" / "no-settings"
    environ = {**{name: value for name, value in os.environ.items() if not name.startswith("GIT_")}, **COLD, "GIT_CONFIG_NOSYSTEM": "1",
               "GIT_CONFIG_GLOBAL": str(none), "GIT_TERMINAL_PROMPT": "0"}
    for arguments in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main"), ("config", "core.autocrlf", "false"),
                      ("add", "-A", "--", "."), ("commit", "-q", "--no-verify", "--no-gpg-sign", "-m", "The project as a stranger is given it")):
        if arguments[0] == "symbolic-ref":
            none.write_bytes(b"")
        code, said = git(dest, *arguments, environ=environ)
        if code != 0:
            raise Refused(f"`git {arguments[0]}` failed in {dest}: {start.last(said)}")
    return held


# --- what the plan asks a walk of --------------------------------------------------------------------------------------

def register_of(read):
    try:
        kept = start.register.load(read["register"])
    except start.register.Unreadable as error:
        raise Refused(f"the register could not be read: {error}") from None
    if kept is None:
        raise Refused(f"the build of {read['folder'].name} has not started: there is no register ({start.made_in(read)}/{start.register.NAME})")
    return kept


def gated(kept):
    """The steps the gate has committed: {its number: the step}. A step opened and not committed is building, not built."""
    return {number: step for number, step in kept.get("steps", {}).items() if step.get("commit")}


def built(kept):
    """The names of the rows built: each row a step the gate has committed holds, and does not hold as waiting on a gap (`waits`): the builder's
    script records a step's rows when it is opened and its commit when its gate passes (`register.py`, `steps`; `builder.py`, `step` and `gate`).
    A row waiting in one step and built in a later one is built. Met on a builder's own project in the readers' pilot (2026-12-13): its register
    holds every row of the slice, and the rows of steps never built were walked as not holding."""
    return {row for step in gated(kept).values() for row in step.get("rows", []) if row not in step.get("waits", [])}


def built_rows(kept):
    """The register's rows that are built, in the register's order (the plan's criteria: a finding a fix step holds is none); Refused where no step is
    gated, for there is nothing built to read."""
    if not gated(kept):
        raise Refused("no step of the build is committed by its gate (the register's `steps`): nothing is built yet to walk or to hand over")
    done = built(kept)
    return [row for row in start.register.criteria(kept) if row["name"] in done]


def cut_away(read, kept):
    """The rows of the plan not built: those the register lacks (a register cut, as the fixture's end place has) and those no gated step holds."""
    planned, _wrong = start.rows(read)
    held = {row["name"] for row in built_rows(kept)}
    return {row["name"]: row for row in planned if row["name"] not in held}, planned


def states(read, kept):
    """[(the state, its title, [its ways in])] of `.kd/shown-words.json`, cut as the register is."""
    if not start.has_screens(read):
        return []
    path = read["project"] / start.SHOWN_WORDS
    try:
        drawn = json.loads(path.read_text(encoding="utf-8"))["states"]
    except (OSError, ValueError, KeyError) as error:
        raise Refused(f"{start.SHOWN_WORDS} cannot be read ({type(error).__name__}): the start's `register` draws it, and every commit of the build holds it") from None
    shaped = isinstance(drawn, dict) and all(isinstance(held, dict) and isinstance(held.get("entered", ""), str) and isinstance(held.get("leaves", []), list)
                                            and all(isinstance(each, dict) for each in held.get("leaves", [])) for held in drawn.values())
    if not shaped:
        # Met on a kept build of the readers' pilot (2026-12-13), drawn before each state said how it is entered and left: a state was a list of sentences.
        raise Refused(f"{start.SHOWN_WORDS} is not of the shape the build's scripts draw now (each state {{\"entered\": ..., \"leaves\": [...], \"says\": [...]}}): "
                      "it was drawn by an older script. It is drawn again from the plan by the start's `register`, or by `keep_drawn`, before it is read")
    away, planned = cut_away(read, kept)
    naming = {}
    for row in planned:
        for each in row["shown"]:
            naming.setdefault(each["state"], set()).add(row["name"])
    titles = {block["name"]: block["title"] for block in read["readiness"]["screened"]["blocks"] if block["letter"] == "S"}
    return [(state, titles.get(state, ""), [way.strip() for way in WAYS.split(held.get("entered", "")) if way.strip()], held.get("leaves", []))
            for state, held in drawn.items() if not (naming.get(state) and naming[state] <= set(away))]


def items(read, kept):
    """[(an item's name, what it is)] a walk must list, in the order: rows, states, answers, open facts."""
    found = [(f"row {row['name']}", row["criterion"]) for row in built_rows(kept)]
    for state, title, ways, _leaves in states(read, kept):
        if len(ways) > 1:
            found += [(f"state {state} way {number}", f"{title}: entered when {way}") for number, way in enumerate(ways, 1)]
        else:
            found.append((f"state {state}", f"{title}: entered when {ways[0] if ways else 'the screens do not say'}"))
    facts = read["readiness"]["facts"]
    by_fact = {start.one(block, "Answer").strip("` "): block for block in facts["blocks"] if start.one(block, "Either way")}
    away, _planned = cut_away(read, kept)
    for answer in facts["answers"]:
        harm = (start.one(answer, "Harm").lower().split() or [""])[0].strip(".,:;")
        if harm in REAL_HARM and answer["name"] not in by_fact and answer["name"] not in away:
            found.append((f"answer {answer['name']}", f"{answer['title']} (harm {harm}): {start.one(answer, 'Says')}"))
    for name, block in by_fact.items():
        found.append((f"either way {block['name']}", f"{start.one(block, 'Either way')} (answer {name})"))
    done = {row["name"]: row for row in built_rows(kept)}
    for row, path in frames(read).items():
        if row in done:
            found.append((f"frame {row}", f"the picture {path}, taken where the journey's step `{row}` ended: it shows {done[row]['criterion']}"))
    return found


def frames(read):
    """{a row: its frame's path} of the end's record of the journeys (`journeys.json`), each path whole, in the build's folder; {} where there is
    none (the stack picks no journey tool, or the end has not run them)."""
    try:
        record = json.loads((read["made"] / end.JOURNEYED).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    found = {}
    for held in (record.get("journeys run") or {}).values():
        for row, each in (held.get("rows") or {}).items():
            if isinstance(each, dict) and each.get("frame"):
                found.setdefault(row, (read["project"] / each["frame"]).as_posix())
    return found


# --- a reader's lines read back -----------------------------------------------------------------------------------------

def lines_of(path, form, check=None, optional=()):
    """[(its line number, the line as read)] of a file of one line of JSON a thing, each held to `form` ({key: type}, no other key, those of
    `optional` there or not) and to `check` (a line's other wrongs, or ''); Refused with every line that is not so. Empty lines are passed over and
    counted."""
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"{path} cannot be read: {type(error).__name__}") from None
    found, wrong = [], []
    for at, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            held = json.loads(line)
        except ValueError:
            wrong.append(f"line {at}: it is not one line of JSON")
            continue
        if not isinstance(held, dict):
            wrong.append(f"line {at}: it is not an object {{...}}")
            continue
        why = [f"it has no \"{key}\"" for key in form if key not in held and key not in optional] + [f"\"{key}\" is no key of this file" for key in held if key not in form]
        why += [f"\"{key}\" is not {'true or false' if kind is bool else 'words'}" for key, kind in form.items() if key in held and type(held[key]) is not kind]
        if not why and check:
            why = [each for each in [check(held, at)] if each]
        if why:
            wrong.append(f"line {at}: " + "; ".join(why))
            continue
        found.append((at, held))
    if wrong:
        raise Refused(f"{path} is not as asked ({len(wrong)} lines): " + " | ".join(wrong[:20]))
    return found


def finding_wrong(held, _at=0):
    if not held["place"].strip():
        return "\"place\" is empty: a file and its line, or an address"
    if not held["meets"].strip():
        return "\"meets\" is empty: what a person or the wire would meet"
    if held["ran"] and not held["command"].strip():
        return "\"ran\" is true and \"command\" is empty: a finding was run by some command"
    return ""


def read_findings(path):
    return lines_of(path, FINDING, finding_wrong)


LATE_WALK = re.compile(r"walk-\d+")          # a walk of the items the first walk could not list, as the build's end names it: walk-2, walk-3
WALK_LEFT = "walk-left.json"                  # laid in a late walk's room alone: the items it walks, which `items` and `walk` keep to


def reader_of(name):
    """The reader a file's name is of: a late walk is the walk's, so that the walks count as one reader."""
    return "walk" if LATE_WALK.fullmatch(name) else name


def read_walks(paths, names):
    """[(the file, line, step)] of the walks read together, the first and each late one: every item listed by exactly one of them. Refused where an
    item is unknown, listed twice (in one file or two) or left unlisted by all."""
    found, seen = [], {}
    for path in paths:
        for at, step in read_walk(path, names, whole=False):
            if step["item"] in seen:
                raise Refused(f"{path} lists \"{step['item']}\", which {seen[step['item']]} lists already: the walks list each item once between them")
            seen[step["item"]] = path
            found.append((path, at, step))
    left = [name for name in names if name not in seen]
    if left:
        raise Refused(f"the walks ({', '.join(str(path) for path in paths)}) leave {len(left)} items unlisted: " + "; ".join(left[:20]) + (" ..." if len(left) > 20 else ""))
    return found


def walk_left(read):
    """The items a late walk is to walk, where its room lays them (`WALK_LEFT` in the build's folder), or None: every item."""
    path = read["made"] / WALK_LEFT
    try:
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None
    except (OSError, ValueError):
        raise Refused(f"{path} cannot be read as JSON: it is laid by the end for a late walk alone") from None


def read_walk(path, names, whole=True):
    """[(line, step)] of a walk's file, refused where an item is unknown, listed twice or (where `whole`) left unlisted."""
    seen = {}

    def wrong(held, at):
        if held["result"] not in RESULTS:
            return f"\"result\" is \"{held['result']}\", and it is one of " + ", ".join(f'"{each}"' for each in RESULTS)
        if held["item"] not in names:
            return f"\"{held['item']}\" is no item of the walk (`read.py items` prints them)"
        if held["item"] in seen:
            return f"\"{held['item']}\" was listed already, at line {seen[held['item']]}: one line an item"
        if not held["did"].strip():
            return "\"did\" is empty: what was done"
        seen[held["item"]] = at
        return ""

    found = lines_of(path, STEP, wrong)
    left = [name for name in names if name not in seen]
    if left and whole:
        raise Refused(f"{path} leaves {len(left)} items unlisted: " + "; ".join(left[:20]) + (" ..." if len(left) > 20 else ""))
    return found


def is_walk(path):
    """Whether a file of FINDINGS is a walk's: its first line holds an `item`."""
    try:
        first = next((line for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines() if line.strip()), "")
        return isinstance(json.loads(first), dict) and "item" in json.loads(first)
    except (OSError, UnicodeDecodeError, ValueError):
        return False


def leads(paths):
    """{"READER:LINE": the finding} of each file: a reader's findings, or a walk's lines that do not hold. Refused where two files share a name."""
    found, readers = {}, {}
    for path in map(pathlib.Path, paths):
        reader = path.stem
        if reader in readers:
            raise Refused(f"{path} and {readers[reader]} are both named {reader}: each reader's file has a name of its own")
        readers[reader] = path
        if is_walk(path):
            held = [(at, step) for at, step in lines_of(path, STEP) if step["result"] == "does not hold"]
        else:
            held = read_findings(path)
        found.update({f"{reader}:{at}": each for at, each in held})
    return found, sorted({reader_of(each) for each in readers})


def unfound(counts, readers):
    """(about how many defects no reader found, or None; why where None), by Chao's bias-corrected estimator for several readers."""
    if readers < 2:
        return None, f"it cannot be made from {readers} reader: it needs two or more"
    if not counts:
        return None, "it cannot be made: no defect was found"
    once, twice = sum(1 for each in counts if each == 1), sum(1 for each in counts if each == 2)
    return (readers - 1) / readers * once * (once - 1) / (2 * (twice + 1)), f"{once} found by one reader alone, {twice} by exactly two"


def match(groups_path, paths):
    """(the lines to print, [{defect, readers}]) of a matching session's groups."""
    found, readers = leads(paths)
    try:
        groups = json.loads(pathlib.Path(groups_path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as error:
        raise Refused(f"{groups_path} cannot be read as JSON ({type(error).__name__})") from None
    wrong, placed = [], {}
    if not isinstance(groups, list):
        raise Refused(f'{groups_path} is not a list: [{{"defect": "words", "findings": ["READER:LINE", ...]}}]')
    for number, group in enumerate(groups, 1):
        if not isinstance(group, dict) or set(group) != {"defect", "findings"} or not isinstance(group["defect"], str) or not group["defect"].strip() \
                or not isinstance(group["findings"], list) or not group["findings"] or not all(isinstance(each, str) for each in group["findings"]):
            wrong.append(f"group {number}: it is not {{\"defect\": \"words\", \"findings\": [\"READER:LINE\", ...]}} with words and one finding at least")
            continue
        for each in group["findings"]:
            if each not in found:
                wrong.append(f"group {number}: \"{each}\" names no finding of the files given (READER is a file's name without its ending, LINE its line, from 1)")
            elif each in placed and placed[each] != number:
                wrong.append(f"group {number}: \"{each}\" is in group {placed[each]} too: a finding is one defect's")
            placed.setdefault(each, number)
    wrong += [f"\"{each}\" is in no group" for each in found if each not in placed]
    if wrong:
        raise Refused(f"{groups_path} is not as asked ({len(wrong)}): " + " | ".join(wrong[:20]))
    defects = [{"defect": group["defect"], "readers": sorted({reader_of(each.rsplit(":", 1)[0]) for each in group["findings"]})} for group in groups]
    estimate, why = unfound([len(each["readers"]) for each in defects], len(readers))
    lines = [f"{len(defects)} defects in {len(found)} findings of {len(readers)} readers ({', '.join(readers)}).", ""]
    lines += [f"- {each['defect']}: found by {len(each['readers'])} ({', '.join(each['readers'])})" for each in defects]
    lines += ["", ("No estimate of what no reader found: " + why + "." if estimate is None else
                   f"Not found by any reader: about {estimate:.1f} more, at the least ({why}; Chao's lower bound for several readers, a floor and not a count).")]
    return lines, defects


# --- what the readers are handed -----------------------------------------------------------------------------------------

def tests_of_the_slice(read, machine, kept):
    """{a test file the slice changed or added: the numbers of its lines it added} (every line where the register says no base)."""
    base = kept.get("from", "")
    found = {}
    for path in builder.code_files(read, machine, tests=True):
        if base:
            code, said = machine.git("diff", "-U0", "--no-color", "--no-renames", "--no-ext-diff", base, "--", path)
            tracked = machine.git("ls-files", "--error-unmatch", "--", path)[0] == 0
            if code == 0 and tracked:
                lines = []
                for first, count in re.findall(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", said, re.M):
                    lines += range(int(first), int(first) + (1 if count == "" else int(count)))
                if lines:
                    found[path] = set(lines)
                continue
        found[path] = None
    return found


def leading_in(words):
    """A pattern for the words of a link or button in a test, a place `{...}` standing for anything: the words as written, or as a name in code
    (`renew_it_now`, `RENEW_IT_NOW`)."""
    parts = [re.escape(part.strip()) for part in re.split(r"\{[^}]*\}", words) if part.strip()]
    written = r".{0,80}?".join(parts)
    named = "_".join(re.findall(r"[a-z0-9]+", words.lower())) if "{" not in words else ""
    return re.compile(written + (rf"|\b{named}\b" if named else ""), re.I)


SURVIVORS_SHOWN = 40         # of the audit's changes no test noticed, in the tests reader's text; the audit's records hold every one


def survivors(read, kept, most=SURVIVORS_SHOWN):
    """The lines that hand the tests reader the audit's changes no test noticed, step by step, as each step's record keeps them (`audit-N.json`):
    the pass is done, and its survivors are read, not found again. The first `most` of them; how many more, and where the whole is."""
    lines = ["", "The audit at each step's commit: each line the step added to the code changed one way at a time (a comparison or a joining word "
                 "turned round, a number moved by one, a quoted text emptied, else the line taken out) and the tests run on each change. That pass is done. Each change no test noticed, as "
                 "`path:line`: was → becomes (the row it sits under):"]
    shown, left, records = 0, 0, []
    for number, step in sorted(gated(kept).items(), key=lambda each: int(each[0])):
        record = builder.audited(read, number, step["commit"])
        where = start.relative(read, builder.audit_file(read, number))
        apart = record.get(builder.NO_UNIT) or {}
        if not record["changes"] and not apart:
            lines.append(f"- step {number}: not audited (no record of its commit in {where})")
            continue
        records.append(where)
        found = builder.findings(record)
        places = sorted({(each["path"], each["line"]) for each in apart.values()})
        files = collections.Counter(path for path, _line in places)
        lines.append(f"- step {number}: {len(record['changes'])} changes, {len(found)} noticed by no test"
                     + (f"; {len(apart)} more not tried, on {len(places)} lines no unit test runs (only an integration test can reach them, or no test "
                        "does), in " + ", ".join(f"{path} ({count})" for path, count in sorted(files.items())[:10])
                        + (f" and {len(files) - 10} more files" if len(files) > 10 else "") if apart else "") + (":" if found else ""))
        for each in found:
            if shown < most:
                lines.append(f"  - {each['file']}:{each['line']}: {each['change']}" + (f" ({each['row']})" if each["row"] else ""))
                shown += 1
            else:
                left += 1
    if left:
        lines.append(f"- and {left} more changes no test noticed: the whole is in {', '.join(records)}")
    return lines


def measured(read):
    """The lines that hand the tests reader `end.py tests`'s measures, as the end's record keeps them."""
    where = f"{start.made_in(read)}/{end.RECORD}"
    try:
        record = json.loads((read["made"] / end.RECORD).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        record = {}
    held = next((each for each in record.get("checks", []) if each.get("check") == "tests"), None)
    if held is None or not held.get("measures"):
        return ["", f"The slice's tests measured: not measured (the end's record, {where}, holds no `tests` check: `end.py all SLICE` makes it)."]
    return ["", f"The slice's tests measured by `end.py tests`, by script and with no model, each with what it cannot see (the whole in {where}, "
                "its check `tests`):", *end.tests_said(held["measures"], where=where)]


def handed(read, machine, kept, tests=False):
    """The lines a text includes: what the build's records hand the readers. With `tests`, the tests reader's: the audit's changes no test noticed and
    the measures of the slice's tests first, then what every reader of the code is handed."""
    check = "mutation"
    recorded = [one for number, step in gated(kept).items() for one in end.recorded(read, kept, number, step, check)]
    lines = [f"What the build's own records hand the readers ({start.made_in(read)}):"]
    if tests:
        lines += survivors(read, kept) + measured(read)
    lines += ["", "Recorded by the builder's script at each step's gate:"]
    lines += [f"- {one['place']}" + (f" ({one['row']})" if one["row"] and one["row"] not in one["place"] else "") + f": {one['says']}" for one in recorded] or ["- nothing"]
    lines += ["", "The mutation tool's survivors, each a change to the code that no test which imports it noticed:"]
    try:
        record = json.loads((read["made"] / end.RECORD).read_text(encoding="utf-8"))
        mutated = next((each for each in record.get("checks", []) if each.get("check") == check), None)
    except (OSError, ValueError):
        mutated = None
    if mutated is None:
        lines.append(f"- not run: the end's record ({start.made_in(read)}/{end.RECORD}) holds no run of the mutation tool")
    else:
        alive = [one for one in mutated.get("findings", []) if str(one.get("command", "")).startswith("mutmut show")]
        lines += [f"- {one['place']}" + (f" (nearest row {one['row']})" if one.get("row") else "") + f": {one['says']}" for one in alive] \
            or [f"- none: {'; '.join(mutated.get('not run', [])) or mutated.get('looked at', '')}"]
    tests = tests_of_the_slice(read, machine, kept)
    marked = start.screens.examples(read["readiness"]["screened"]) if start.has_screens(read) else {}
    lines += ["", "Lines of the slice's tests that hold a value the plan's pages mark as an example (a list for a reader: it refuses nothing):"]
    held = []
    for path, added in sorted(tests.items()):
        for at, line in enumerate((start.text_of(read, path) or "").splitlines(), 1):
            if added is not None and at not in added:
                continue
            values = [value for value in marked if start.screens.standing(value).search(line)]
            if values:
                held.append(f"- {path}:{at}: " + ", ".join(f"\"{value}\" ({' / '.join(marked[value]['stands for'])})" for value in values))
    lines += held or ["- none"]
    lines += ["", "States entered more than one way, and whether a test of the slice holds the words that lead in from another state "
                  "(a rough sign: a test may reach the way in by other words):"]
    texts = {path: start.text_of(read, path) or "" for path in tests}
    every = states(read, kept)
    many = []
    for state, title, ways, _leaves in every:
        if len(ways) < 2:
            continue
        ins = [(other, leave["by"]) for other, _title, _ways, leaves in every for leave in leaves if leave.get("to") == state and other != state]
        said = []
        for other, words in dict.fromkeys(ins):
            pattern = leading_in(words)
            named = sorted(path for path, text in texts.items() if pattern.search(text))
            said.append(f"from {other} by \"{words}\": " + (f"named in {', '.join(named)}" if named else "named by no test"))
        many.append(f"- {state} ({title}), entered {len(ways)} ways: " + ("; ".join(said) if said else "no other state of the slice leads in"))
    lines += many or ["- none"]
    pictures = frames(read)
    lines += ["", "The journeys' frames, a picture of each row a person sees, taken where its step ended (`end.py journeys`; the walk judges each as "
                  "its item `frame ROW`):"]
    lines += [f"- {row}: {path}" for row, path in pictures.items()] or ["- none: the stack picks no journey tool, or the end has not run the journeys"]
    return lines


# --- the commands ----------------------------------------------------------------------------------------------------------

def loaded(folder):
    if start.questions.absent(folder):
        raise Refused(start.questions.absent(folder))
    return start.load(folder)


def main(arguments, out=sys.stdout):
    shapes = {"cold": 3, "items": 2, "walk": 3, "findings": 2, "handed": 2}
    if not arguments or (arguments[0] in shapes and len(arguments) != shapes[arguments[0]]) or (arguments[0] == "match" and len(arguments) < 4) \
            or arguments[0] not in (*shapes, "match"):
        print(__doc__, file=out)
        return 2
    command = arguments[0]
    try:
        if command == "findings":
            found = read_findings(arguments[1])
            print(f"{len(found)} findings, {sum(1 for _at, each in found if each['grave'])} grave, {sum(1 for _at, each in found if each['ran'])} run.", file=out)
            return 0
        if command == "match":
            lines, _defects = match(arguments[2], arguments[3:])
            print("\n".join(lines), file=out)
            return 0
        read = loaded(arguments[1])
        if command == "cold":
            held = cold(read, arguments[2])
            print(f"The cold copy is at {arguments[2]}: {len(held)} files in one commit, no remote, no history; no {start.relative(read, read['planning'])}/, "
                  f"no {start.BUILDING}/.", file=out)
            return 0
        kept = register_of(read)
        only = walk_left(read)
        if command == "items":
            print("\n".join(f"{name}: {what}" for name, what in items(read, kept) if only is None or name in only), file=out)
            return 0
        if command == "walk":
            names = [name for name, _what in items(read, kept) if only is None or name in only]
            walked = read_walk(arguments[2], names)
            counts = {result: sum(1 for _at, step in walked if step["result"] == result) for result in RESULTS}
            print(f"The walk: {len(walked)} items, " + ", ".join(f"{count} {result}" for result, count in counts.items()) + ".", file=out)
            for at, step in walked:
                if step["result"] != "holds":
                    print(f"- {step['result'].upper()}: {step['item']} (line {at}): {step['did']}", file=out)
            return 0
        print("\n".join(handed(read, start.Machine(read["project"]), kept, tests=True)), file=out)
        return 0
    except (Refused, start.Refused, builder.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
