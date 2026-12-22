#!/usr/bin/env python3
"""The register of a build: one row a criterion, and what the build says of itself.

The start of a build makes it from the plan (`start.py start`), a builder fills its entries through the script
(`start.py set`), and every later command of the build stamps its rows (a test seen red, seen green, a gap).
It is one file, `register.json`, in the build's own folder, `building/<slice>/`, beside the project's
`planning/`: never in the plan's folder, which a build leaves byte for byte as it was merged.

Why a file of JSON, and a page drawn beside it:

- a script reads and writes it whole with the language's own library, the same on every system. A criterion's
  words hold bars, quotes, colons and signs of money, and none of them needs a rule of escape of this script's;
- a stamp is a thing with parts (what was seen, when, by which test, at which commit), and a later command adds
  a kind of stamp without the file changing its form;
- it is written in one move (a file beside it, then put in its place), so a command stopped half-way leaves the
  register as it was, never half of one;
- a person reads `register.md`, drawn from it at every write. Nothing is read back from that page.

Nobody writes either file by hand. Its form:

    {"register": 1, "slice": "slice-001", "title": "...", "plan": "<the mark of the plan it was made from>",
     "parts": {"C1": "<the part's title in the design>"},
     "rows": [{"name": "renew-and-pay / 1", "criterion": "Given ...", "from": "the slice" | "answer A931: its title",
               "under": "renew-and-pay", "homes": ["C1"], "no home": "" | "<the design's why>",
               "shown": [{"state": "S2", "title": "..."}], "not shown": "" | "<the plan's why>",
               "harm": "" | "high" | "medium" | "low",
               "mark": "<of everything above>", "stamps": [{"what": "red", "at": "...", ...}]}],
     "entries": {"start": {"holds": "...", "by": "step 0", "value": "", "proven": null | {"at": "...", "how": "..."}, "step": "<the step it was written in>"}},
     "step 0": null | {"at": "...", "base": "<the commit its own was made on: the plan's>", "commit": "<its own, made by the gate, or '' until then>", ...},
     "from": "<the commit the build's branch was made from>", "kept by the owner": ["<a file of their folder they said stays>"],
     "helper": {"laid": ["tests/drive.py", ...], "uses": "tests/drive.py", "how": "..."} | {"laid": [], "why": "..."},     the helper that drives pages,
                                                         decided at the start (`start.py`) and kept when the register is made again
     "step 0 commit": {"base": "...", "commit": "..."},     only while "step 0" is null after it was committed: its commit stands, and is put back when it is proven again
     "before the merge": {"default": "...", "stack": "...", "at": "..."},     only while a register made by the stack's proof waits for the plan's merge
                                                         (`steer.py prove`, 0.1.34): the default branch's commit the plan was laid on, the mark of the stack's
                                                         drawing step 0 is proven on; taken out once step 0's commit is put on the plan as merged (`start.py onto`)
     "step 0 refused": {"at": "...", "said": ["..."]},     what `start.py step0` last refused, each proof that failed, until step 0 is proven
     "limits": {"at": "...", "plan": "...", "proved": ["<a limit (its kind)>"], "gaps": [{"what": "gap", "stage": "stack", "kind": "...", "limit": "...", "missing": "...", "plan": "..."}],
                "not proved": ["<a limit or a kind: why>"]},     step 0's proof of the stack's limits, the last made (`start.py`)
     "steps": {"1": {"rows": ["renew-and-pay / 1"], "way": "one" | "batch", "base": "<the commit it started from>", "commit": "" | "<its own>",
                     "plan": "<the plan's mark it was opened under>", ...}}, "stamped": 12,
     "steps set aside": [{"step": "2", "at": "...", "why": "...", "stamps": 9, "record": {<the step as it was>}}]}     an open step set aside by the builder's
                                                         `reopen` after the plan changed; each stamp recorded in it carries `"set aside": {"step", "at"}` and
                                                         `"step": null`, so that no gate counts it

A row with `"journey": "<the step>"` is a journey of `.kd/journeys.json` the journeys step holds (`builder.py step SLICE N --journeys`), its name the
journey's (`J1`), its states and the rows it shows in its criterion: no criterion of the plan, kept as a fix's row is, and left out by `criteria`.
`browser` is the journey tool's own browser as step 0 installed it, where the stack picks the journeys: {"at", "command", "seconds", "megabytes"}.

A row with `"fix": "<the step>"` is a confirmed finding a fix step holds (`builder.py step SLICE N --fix FINDING`), and no criterion of the plan:
it is kept as it is when the register is made again, and `criteria` leaves it out.

`steps`, `stamped` and `steps set aside` are the builder's script's (`builder.py`): there once a step is opened, and kept when the register is made again, as are
`from` and `kept by the owner`, which the start alone writes.

No model, no cost.
"""
import json
import os
import pathlib
import re
import zlib

FORM = 1
NAME = "register.json"
PAGE = "register.md"
ASIDE = NAME + ".unreadable"
ZERO_COMMIT = "step 0 commit"       # step 0's commit, kept here while step 0 waits to be proven again: {"base": "...", "commit": "..."}
BROWSER = "browser"                 # the journey tool's own browser, installed at step 0 where the stack picks the journeys: {"at", "seconds", "megabytes", "command"}
SET_ASIDE = "steps set aside"       # each open step set aside by the builder's `reopen` after the plan changed: [{"step", "at", "why", "stamps", "record"}]
BEFORE_MERGE = "before the merge"   # a register the stack's proof made before the plan's merge: {"default", "stack", "at"}
REFUSED = "step 0 refused"          # what `start.py step0` last refused, each proof that failed: {"at", "said": [...]}
# What an entry a builder writes holds, where the build knows the entry: said in the register's table of entries.
KNOWN = {"test-one-covered": "how one test file is run alone with line coverage written as an lcov file: the stack's own test command with {file} where the "
                             "file goes and {out} where the folder for its lcov goes, or `none: WHY` where the stack has no coverage tool. Proven by the `step0` command "
                             "on the trivial test, which refuses step 0 without it. Read by the audit, for its map of which test file runs which line; where it "
                             "is not set, is none, or a run of it fails, the audit says so and runs as before",
         "journey-one": "how one journey file is run alone by the journey tool, with its video and its trace written in a folder: the stack's own journeys "
                        "command with {file} where the file goes and {out} where that folder goes (`pnpm exec playwright test {file} --output {out}`, its "
                        "settings recording a video and a trace of every test). Proven by the `step0` command on the trivial journey where the stack picks "
                        "the journeys; read by the builder's script (`red` and `green` of a journey) and by the end's `journeys`",
         "journeys-at": "the folder the journeys live in, among the tests (`tests/journeys`), which the unit runner is told not to run. Proven by the "
                        "`step0` command with the trivial journey in it; read by the gate, which keeps the journeys to their own step"}
# What every build says of itself, empty until a builder fills it and the script proves it by a run.
OWN = (("start", "the command that starts the product, run from the project's folder", "step 0"),
       ("address", "the one address it answers at once started, on the machine it runs on", "step 0"),
       ("load", "the command that loads the starting data, with {name} where each file's path goes; run with the product stopped",
        "the first step that needs it"))
ENTRY = re.compile(r"[a-z][a-z0-9]*(-[a-z0-9]+)*\Z")
AGAIN = "It is never written by hand: make it again with the start's `register` command, in the build's worktree, which sets this one aside and keeps the plan's rows."


class Unreadable(Exception):
    """The register is not as the script wrote it; the words say what is wrong and what to do."""


def mark(*parts):
    """A number that changes when any of these words does."""
    return str(zlib.crc32("\x1f".join(parts).encode("utf-8")))


def row_mark(row):
    shown = ";".join(f"{each['state']}={each['title']}" for each in row["shown"])
    return mark(row["name"], row["criterion"], row["from"], row["under"], ",".join(row["homes"]), row.get("no home", ""), shown, row["not shown"], row["harm"])


def new(slice_, title, plan, rows, old=None, parts=None):
    """(the register made from these rows, what to say of the one it replaces).

    Made again over an older one, it keeps what the build has said of itself, and the stamps of every row
    whose words in the plan are the same. A row the plan changed starts again with no stamp."""
    said, kept = [], {row["name"]: row for row in (old or {}).get("rows", [])}
    drawn = []
    for row in rows:
        row = {**row, "stamps": []}
        row["mark"] = row_mark(row)
        before = kept.pop(row["name"], None)
        if before is not None and before.get("mark") == row["mark"]:
            row["stamps"] = before.get("stamps", [])
        elif before is not None and before.get("stamps"):
            said.append(f"{row['name']}: the plan says it differently now, so its {len(before['stamps'])} stamps are dropped: its test is seen red again")
        drawn.append(row)
    for name, before in list(kept.items()):
        if before.get("fix") or before.get("journey"):      # a finding a fix step holds, or a journey the journeys step holds: the build's own, no row of the plan
            drawn.append(kept.pop(name))
    for name, before in kept.items():
        said.append(f"{name}: no longer a criterion of the plan, so its row is gone" + (f", with its {len(before['stamps'])} stamps" if before.get("stamps") else ""))
    entries = {name: {"holds": holds, "by": by, "value": "", "proven": None} for name, holds, by in OWN}
    for name, entry in (old or {}).get("entries", {}).items():
        entries[name] = {**entries.get(name, {}), **entry}
    steps = {name: (old or {})[name] for name in ("from", "kept by the owner", "steps", "stamped", ZERO_COMMIT, SET_ASIDE, BROWSER, BEFORE_MERGE, REFUSED) if name in (old or {})}     # the start's own, and the builder's script's: each step, and how many stamps were given
    return {"register": FORM, "slice": slice_, "title": title, "plan": plan, "parts": dict(parts or {}), "rows": drawn, "entries": entries,
            "step 0": (old or {}).get("step 0"), **steps}, said


def parse(text, named):
    """The register these words are, wherever they were read from (`named` says where, for the refusal)."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError as error:
        raise Unreadable(f"the register ({named}) is not as the script wrote it (line {error.lineno}: {error.msg}). {AGAIN}") from None
    if not isinstance(data, dict) or data.get("register") != FORM or not isinstance(data.get("rows"), list) or not isinstance(data.get("entries"), dict):
        raise Unreadable(f"the register ({named}) is not as the script wrote it: it has no rows, no entries, or another form than {FORM}. {AGAIN}")
    for row in data["rows"]:
        if not isinstance(row, dict) or not isinstance(row.get("name"), str) or not isinstance(row.get("stamps"), list):
            raise Unreadable(f"the register ({named}) holds a row with no name or no stamps. {AGAIN}")
    for name, entry in data["entries"].items():
        if not isinstance(entry, dict) or not isinstance(entry.get("value"), str):
            raise Unreadable(f"the register ({named}) holds an entry, {name}, with no value. {AGAIN}")
    return data


def load(path):
    """The register as kept, or None where there is none yet."""
    path = pathlib.Path(path)
    if not path.is_file():
        return None
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise Unreadable(f"the register ({path}) cannot be read ({error}). {AGAIN}") from None
    return parse(text, path)


def text(data):
    """The register as it is written in its file."""
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def save(path, data):
    """Write the register in one move, and the page a person reads beside it."""
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    for target, words in ((path, text(data)), (path.with_name(PAGE), drawing(data))):
        beside = target.with_name(target.name + ".writing")
        beside.write_text(words, encoding="utf-8", newline="\n")
        os.replace(beside, target)


def set_aside(path):
    """A register that cannot be read, kept beside where it was under another name; where it is now."""
    path = pathlib.Path(path)
    aside = path.with_name(ASIDE)
    os.replace(path, aside)
    return aside


def row(data, name):
    """The row of that name, or None."""
    return next((each for each in data["rows"] if each["name"] == name), None)


def criteria(data):
    """The rows that are the plan's criteria: every row but the findings a fix step holds (`fix`) and the journeys the journeys step holds (`journey`)."""
    return [each for each in data["rows"] if not each.get("fix") and not each.get("journey")]


def stamp(data, name, what, at, **said):
    """Add a stamp to a row: what was seen (`red`, `green`, `gap`, ...), when, and whatever the command that saw it records."""
    held = row(data, name)
    if held is None:
        raise KeyError(f"the register has no row named '{name}': its rows are {', '.join(each['name'] for each in data['rows'])}")
    held["stamps"].append({"what": what, "at": at, **said})
    return held


def stamps(held, what):
    """The stamps of one kind on a row, oldest first."""
    return [each for each in held["stamps"] if each.get("what") == what]


def fill(data, name, value, step=None):
    """A builder's word for an entry, and the step it was written in. What was proven of the older word is proven no longer. Returns what to say of that, or ''."""
    entry = data["entries"].setdefault(name, {"holds": KNOWN.get(name, SAID_BY_THE_BUILDER), "by": "the builder", "value": "", "proven": None})
    if step is not None and entry["value"] != value:
        entry["step"] = step
    said = ""
    if entry.get("proven") and entry["value"] != value:
        said = f"`{name}` was proven as it stood, and is not as it stands now: it is proven again"
        if name in ("start", "address") and data.get("step 0"):
            said += ", and step 0 with it"
    if entry["value"] != value:
        entry["proven"] = None
        if name in ("start", "address"):
            if (data.get("step 0") or {}).get("commit"):         # its commit stands, whatever is proven again of how the product starts
                data[ZERO_COMMIT] = {"base": data["step 0"].get("base", ""), "commit": data["step 0"]["commit"]}
            data["step 0"] = None        # step 0 was proven of another command or address
    entry["value"] = value
    return said


SAID_BY_THE_BUILDER = "said by the builder; this script proves nothing of it"


def drop(data, name):
    """An entry taken out: one every build has is emptied, and so is one handed with words of what it is for (an outside test's), which keep them;
    any other is gone. Returns what to say of what was proven of it, or ''. Met in the four arms' pass 4: `settings` taken out and written again
    lost the words it was handed, and was then written with the product's own settings."""
    said = fill(data, name, "")
    if name in [each[0] for each in OWN] or data["entries"][name].get("holds", SAID_BY_THE_BUILDER) not in (SAID_BY_THE_BUILDER, KNOWN.get(name)):
        data["entries"][name].pop("step", None)
    else:
        del data["entries"][name]
    return said


def proved(data, name, at, how):
    data["entries"][name]["proven"] = {"at": at, "how": how}


def cell(text):
    return re.sub(r"\s+", " ", str(text)).replace("|", "/").strip() or "-"


def drawing(data):
    """The page a person reads: the same rows and entries, as tables."""
    parts = data.get("parts", {})
    lines = [f"# The register: {data['title']}", "",
             f"Drawn by script from `{NAME}` beside it, which is the register. Nothing here is written by hand, and nothing is read back from this page.", "",
             f"## Each criterion ({len(data['rows'])})", "",
             "| Criterion | Says | From | Home | Shown by | Harm | Stamps |", "|---|---|---|---|---|---|---|"]
    for each in data["rows"]:
        home = ", ".join(f"{part} ({parts[part]})" if parts.get(part) else part for part in each["homes"]) or "none: " + each.get("no home", "")
        shown = ", ".join(f"{state['state']} ({state['title']})" for state in each["shown"]) or "not shown: " + each["not shown"]
        seen = ", ".join(f"{one['what']} {one['at']}" for one in each["stamps"]) or "none yet"
        lines.append(f"| {cell(each['name'])} | {cell(each['criterion'])} | {cell(each['from'])} | {cell(home)} | {cell(shown)} | {cell(each['harm'])} | {cell(seen)} |")
    lines += ["", "## What the build says of itself", "", "| Entry | Holds | Filled by | Written in | As it stands | Proven |", "|---|---|---|---|---|---|"]
    for name, entry in data["entries"].items():
        proven = f"{entry['proven']['at']}: {entry['proven']['how']}" if entry.get("proven") else "no"
        lines.append(f"| `{name}` | {cell(entry.get('holds', ''))} | {cell(entry.get('by', ''))} | {'step ' + entry['step'] if entry.get('step') else '-'} | "
                     f"{'`' + entry['value'].replace('|', '/') + '`' if entry['value'] else 'empty'} | {cell(proven)} |")
    done = data.get("step 0")
    lines += ["", "## Step 0", "", (f"Proven {done['at']}: {done['how']}" + (f" Committed by the gate: {done['commit']}." if done.get("commit") else " Not committed yet: its commit is the gate's.")) if done else "Not proven yet."]
    limits = data.get("limits")
    if limits:
        lines += ["", "## The stack's limits, proven at step 0", "", f"Proven {limits['at']}: each shown to refuse a file written to break it, and to pass one within it.", "",
                  *[f"- refused: {each}" for each in limits["proved"]], *[f"- a gap of the {gap['stage']} stage: {gap['limit']} ({gap['kind']}): {gap['missing']}" for gap in limits["gaps"]],
                  *[f"- not proved: {each}" for each in limits["not proved"]]]
    if data.get(BEFORE_MERGE):
        lines += ["", f"Made by the stack's proof before the plan's merge ({data[BEFORE_MERGE].get('at', '')}): step 0's commit is put on the plan as merged at the build's start."]
    helper = data.get("helper")
    if helper:
        lines += ["", "## The helper that drives pages", "", (f"{', '.join(helper['laid'])}: {helper.get('how', '')}. A test loads `{helper.get('uses', '')}`."
                                                          if helper.get("laid") else f"None: {helper.get('why', '')}.")]
    if data.get("kept by the owner"):
        lines += ["", f"Kept in the owner's own folder at their word, asked before the start, and never opened: {', '.join(data['kept by the owner'])}."]
    for number, step in data.get("steps", {}).items():
        lines += step_drawn(number, step)
    for each in data.get(SET_ASIDE, []):
        lines += ["", f"## Step {each['step']}, set aside {each['at']}", "", f"It {each['why']}: set aside, with the {each['stamps']} stamps recorded in it, and opened again."]
    return "\n".join(lines) + "\n"


def step_drawn(number, step):
    """A step's lines on the page: what it holds, its commit or that it is open, and each limit knowingly not met in it, with why."""
    lines = ["", f"## Step {number}", "", f"Holds: {', '.join(step['rows'])}." + (" Built the batch way: every test red first, then the code in one pass." if step.get("way") == "batch" else
                                                                             " A fix: each finding's reproduction made a test, seen red before the fix." if step.get("way") == "fix" else
                                                                             " The journeys: each drawn journey a file of the journey tool, every row it shows a named step." if step.get("way") == "journeys" else ""), ""]
    lines += ([f"Committed {step.get('at', '')}: {step['commit']}.", *([f"Waiting on a gap: {', '.join(step['waits'])}."] if step.get("waits") else []), step.get("said", "")]
              if step.get("commit") else [f"Open since {step.get('opened', '')}, from {step.get('base', '')}: not committed yet."])
    unmet, unseen = step.get("unmet", []), step.get("not seen failing", [])
    lines += [f"Built before its test: {', '.join(step['built before its test'])}."] if step.get("built before its test") else []
    lines += [f"Written after their code, each failing without the step's code: {step['written after their code']} tests."] if step.get("written after their code") else []
    lines += ["Marks shortened since their red: " + "; ".join(f"{each['test']} (kd-{each['kind']}: \"{each['was']}\" to \"{each['now']}\")" for each in step["marks shortened"])
              + "."] if step.get("marks shortened") else []
    return lines + (["", "Limits knowingly not met, each after a mend was tried and refused again:",
                     *[f"- {each['limit']} knowingly not met in {each['file']} ({each['row']}): {each['why']}" for each in unmet]] if unmet else []) + (
        ["", "Tests not seen failing on what they assert, for the mutation tool and the readers at the slice's end:",
         *[f"- {each['test']} ({each['row']}): {each['why']}" for each in unseen]] if unseen else [])
