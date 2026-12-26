#!/usr/bin/env python3
"""Run one example end to end: a planning session and a scripted user, turn by turn.

The session is the tool run headless in the example's project with the assembled plugin. The user
is a script: every word it says is written beforehand in the example's brief. A model is used for
one thing only, to say which of the brief's topics the session's message asks about; it never
writes an answer, and what it picked is kept beside each turn so a wrong pick can be seen.

What the user says, in this order:
- when a document has just appeared for the first time, the line the brief gives for that moment;
- else the brief's answers to the topics asked about, in the order asked (after the requirements
  are first shown, only as many as the brief allows), and the brief's "not known" line once for
  anything asked that no topic covers;
- else, when nothing was asked, the brief's line for going on.

Where the brief says so, the user closes the session once a document has been written and comes
back in a new one, which is given a fresh startup report and none of the conversation.

A run goes on through the slice stage and the approach: once a slice's own document has been
written and it needs nothing from outside, or every need of its approach is decided, its merge is
made up (the tracker's stand-in is given a merged pull request that names that document's
criteria), the user comes back in a new session and says the slice is built and merged, and the
run ends once the set says that slice is built (the coming-back), or four turns after the merge
if it never does. With `--through slice` it ends once a slice's own document is written. With
`--through approach` it goes on from the chosen slice into the approach and ends once the approach's
document is written with no need left waiting, four turns after it was written if one still
waits, or after one more turn when the slice needs nothing from outside. With `--through research`
it goes on from there and ends once a research document is written, or after one more turn when
there is nothing to research. With `--through core` it goes on and ends once the core is drawn
(`cored.md` beside `core.md`, no older than it or a page of its prototype). With `--through questions` it goes on and ends once the questions
are drawn (`questions.md` in the slice's questions folder). With `--through security` it goes on and
ends once `security.md` is written beside them and the questions drawn again after it. With `--through
answers` it goes on and ends once the answers are drawn by the script. With `--through open-facts` it
goes on through the tests of open facts and ends once they are drawn with no decision left waiting
for the owner (asked for a key or a site for a test, the user has none; shown their list, takes what
is recommended), or once the answers are drawn and leave nothing to test or decide. With `--through
design` it goes on through the design and ends once it is drawn with no decision of its own left waiting
and nothing going back to an earlier stage, or two turns after it is drawn with something going back. With `--through
screens` it goes on through the screens the same way (asked what there is to match, the user has nothing; shown directions, takes the
first). With `--through stack` it goes on through the stack and the repository the same way (asked where the code is kept, the user
says none yet). With `--through readiness` it goes on to the end of planning as it is built: past a drawing that sends something back to an
earlier stage (told what goes back, the user says to go on), and ends once the plan is drawn ready, or eight turns after something was
first sent back and still is. With `--through plan` it goes on the same way past readiness, and ends once the plan's own drawing, the text of
its pull request, is made (the pull request itself is the open command's, and its unit tests'). With `--through
requirements` it ends as it did before the slice stage existed, after the session's first turn
that began with a requirements document in the planning folder. It also ends when the user would
say the same thing a third time running, or at --max-turns.

An example need not be replayed from its first message each time (decision 38). `--keep STAGE
RUN` copies the documents a good run left, up to that stage, into the example
(`examples/NAME/after/STAGE/`), with a mark of every text they were made with. `--from STAGE` starts
a run with those documents in place and the user coming back; it is refused when one of those
texts has changed since, and the example is then run from its first message and kept again.

Usage, inside the evaluation VM:
    python3 -I e2e/run.py e2e/examples/NAME --out FOLDER [--model M] [--sorter-model M] [--max-turns N]
                          [--quiet N] [--through merge|plan|readiness|stack|screens|design|open-facts|answers|security|questions|core|research|approach|slice|requirements] [--from STAGE]
    python3 -I e2e/run.py e2e/examples/NAME --keep STAGE --out FOLDER_OF_A_FINISHED_RUN
"""
import argparse
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
SORTER = """You sort questions; you never answer them. You are given a message from a planning \
assistant to a person, and a list of topics, each a key and what it covers.

Reply with one line of JSON and nothing else:
{"asked": [the keys of the topics the message asks the person about, in the order it asks them], \
"uncovered": the number of separate questions in the message that no topic covers, \
"asks": true if the message asks the person anything at all or waits for their approval, else false}

A question counts only if the message puts it to the person and waits for the answer, with or \
without a question mark ("I need the folder from you" asks for the folder): something \
the assistant states, proposes or says it will do is not a question, and neither is a topic it \
merely mentions. A key is listed once. Use only keys from the list. When unsure whether a topic \
covers a question, count the question as uncovered.

# The topics

"""
DOCUMENTS = ("problem", "scope-map", "requirements", "slices", "slice", "approach", "research", "core", "questions", "security", "answers", "open-facts", "design", "screens", "stack", "readiness", "owner-list")
MERGED = 7   # the number of the made-up pull request
QUIET = 8   # turns with no new document after which a run is stuck, whatever the user says (the fourth example ran 29 turns, $15, at the slice)


def section(brief, heading):
    """The text under a second-level heading of the brief, or nothing."""
    out, inside = [], False
    for line in brief.splitlines():
        if line.startswith("## "):
            inside = line[3:].strip().lower() == heading.lower()
        elif inside:
            out.append(line)
    return "\n".join(out).strip()


def rows(text):
    """The rows of a markdown table as lists of cells, without its heading and rule."""
    found = [[cell.strip() for cell in line.strip().strip("|").split("|")]
             for line in text.splitlines() if line.strip().startswith("|")]
    return [row for row in found[2:] if any(row)]


class Brief:
    """Everything the user will ever say, read from the example's brief."""

    def __init__(self, text):
        self.opening = section(text, "Opening")
        self.folder = section(text, "Planning folder") or "planning"
        self.topics = {key: (covers, says) for key, covers, says in rows(section(text, "Answers"))}
        # Asked whether to begin or go on, any user says yes unless their brief says otherwise.
        self.topics.setdefault("proceed", ("whether to go on, begin or continue with the next stage or step", "Yes, go on."))
        # Asked where to start, any user takes the slice recommended unless their brief says otherwise.
        self.topics.setdefault("start", ("where to start, which slice to begin with or build first", "Start with the one you recommend."))
        # The approach's three questions: asked for candidates, any user has none; asked whether it may
        # search, says no; asked to commit, takes what is recommended. A brief says otherwise where it matters.
        self.topics.setdefault("candidates", ("whether the user has a provider, a service or a tool in mind for something "
                                              "needed from outside, or has ruled any out", "None in mind, and none ruled out."))
        self.topics.setdefault("search", ("whether the assistant may search the web for candidates", "No, don't search."))
        self.topics.setdefault("commit", ("whether to commit to, take or go with the way recommended for something needed "
                                          "from outside", "Yes, take what you recommend."))
        # The tests of open facts: asked for a key or a site for a test, any user has none to give; shown
        # the decisions that wait for them, takes what is recommended for each. A brief says otherwise.
        self.topics.setdefault("test-access", ("a key or an account of a test environment, or a site to be allowed, so that a test "
                                               "can be run", "I have no test account for it. Go on without it."))
        self.topics.setdefault("decide", ("which option to take for the decisions brought to the owner as their list, or whether "
                                          "to accept a risk said to be theirs", "I take what you recommend for each of them."))
        self.merged = section(text, "After the merge") or "That slice is built and merged. What's next?"
        self.not_known = section(text, "Not known") or "I don't know yet."
        self.go_on = section(text, "Nothing asked") or "Go on."
        self.shown = {name: says for name, says in rows(section(text, "When a document is first shown"))}
        # After which documents the user closes the session and comes back in a new one, and what they say then.
        self.away_after = {name for name in DOCUMENTS if name in section(text, "A new session after").lower()}
        self.back = section(text, "On coming back") or "Let's carry on where we left off."
        limit = section(text, "Answers to the requirements' questions")
        self.limit = int(re.search(r"\d+", limit).group()) if re.search(r"\d+", limit) else None

    def topic_list(self):
        return "\n".join(f"- {key}: {covers}" for key, (covers, _) in self.topics.items())

    def reply(self, picked, appeared, limited):
        """The user's next message: from what was picked, the documents that just appeared, and
        whether the requirements have just been shown (when only `limit` answers are given)."""
        for name in DOCUMENTS:
            if name in appeared and name in self.shown:
                return self.shown[name]
        asked = [key for key in dict.fromkeys(picked.get("asked") or []) if key in self.topics]
        skipped = 0
        if limited and self.limit is not None:
            asked, skipped = asked[:self.limit], len(asked[self.limit:])
        parts = [self.topics[key][1] for key in asked]
        if picked.get("uncovered") and not (limited and self.limit is not None and skipped):
            parts.append(self.not_known)
        return " ".join(parts) if parts else self.go_on


def path_without(absent, path, bin_folder):
    """A PATH on which the tools named in `absent` are not found.

    The evaluation VM keeps its stand-in tools in one folder with the tool under test, and a
    script asks whether a tool is installed by looking for it on the PATH. Every folder that
    holds an absent tool is left out, and what else it held is linked from `bin_folder`.
    """
    kept = []
    bin_folder.mkdir(parents=True, exist_ok=True)
    for folder in dict.fromkeys(path.split(os.pathsep)):
        here = pathlib.Path(folder)
        if not any((here / tool).exists() for tool in absent):
            kept.append(folder)
            continue
        for entry in here.iterdir():
            if entry.name not in absent and not (bin_folder / entry.name).exists():
                try:
                    (bin_folder / entry.name).symlink_to(entry)
                except OSError:   # a system that keeps links for administrators: a copy serves
                    shutil.copy2(entry, bin_folder / entry.name)
    return os.pathsep.join([str(bin_folder), *kept])


def ask(command, prompt, cwd, extra, env=None):
    """One headless call; its reply, its session and its cost."""
    done = subprocess.run([*command, "-p", prompt, "--output-format", "json", *extra], cwd=cwd, env=env,
                          capture_output=True, text=True, timeout=1500)
    try:
        answer = json.loads(done.stdout)
    except ValueError:
        raise SystemExit(f"the tool gave no answer:\n{done.stdout[-2000:]}\n{done.stderr[-2000:]}")
    return answer.get("result") or "", answer.get("session_id"), answer.get("total_cost_usd") or 0.0


def picked_from(text):
    """What the sorter said, or "one thing asked that no topic covers" when it cannot be read."""
    found = re.search(r"\{[\s\S]*\}", text or "")
    try:
        picked = json.loads(found.group()) if found else None
    except ValueError:
        picked = None
    if not isinstance(picked, dict) or not isinstance(picked.get("asked", []), list):
        return {"asked": [], "uncovered": 1, "asks": True, "unread": True}
    return picked


def tool_calls(record):
    """What a session did, from the tool's own record of it: each tool call as its name and the
    file, text or command it was given, shortened."""
    calls = []
    for line in record.splitlines():
        try:
            message = json.loads(line).get("message") or {}
        except ValueError:
            continue
        if not isinstance(message, dict) or message.get("role") != "assistant" or not isinstance(message.get("content"), list):
            continue
        for part in message["content"]:
            if part.get("type") == "tool_use":
                given = part.get("input") or {}
                what = given.get("file_path") or given.get("skill") or given.get("pattern") or given.get("command") or ""
                calls.append(f"{part.get('name')}: {str(what).splitlines()[0][:160] if what else ''}".rstrip())
    return calls


def record_of(session, home):
    """The tool's record of a session, wherever under its projects folder it was kept, or nothing."""
    found = sorted(pathlib.Path(home, ".claude", "projects").glob(f"*/{session}.jsonl")) if session else []
    return found[0].read_text(encoding="utf-8", errors="replace") if found else ""


def written_down(files, project, script):
    """Each place in the project where a value of one of the user's own files is written, as the
    plugin's scan reports it (where, never what); and whether every file could be scanned."""
    places, scanned = [], True
    for path in sorted(files.iterdir()) if files.is_dir() else []:
        done = subprocess.run(["sh", str(script), "scan", str(path), str(project)], capture_output=True, text=True)
        scanned = scanned and done.returncode in (0, 1)
        places += [line[2:] for line in done.stdout.splitlines() if " line " in line and ": a value of column " in line]
    return places, scanned


def present(planning):
    """Which of the documents exist in the planning folder, by name: the first three, the set of
    slices, and a slice's own document in its folder."""
    names = [path.name for path in planning.glob("*.md")] if planning.is_dir() else []
    found = {name for name in DOCUMENTS[:3] if any(name in file for file in names)}
    if any(re.match(r"\d+_slices", file) for file in names):
        found.add("slices")
    if planning.is_dir() and any(planning.glob("slice-*/*_slice.md")):
        found.add("slice")
    if planning.is_dir() and any(planning.glob("slice-*/*_approach.md")):
        found.add("approach")
    if research(planning):
        found.add("research")
    if planning.is_dir() and any(planning.glob("slice-*/*_core.md")):
        found.add("core")
    if drawn(planning):
        found.add("questions")
    if secured(planning):
        found.add("security")
    if planning.is_dir() and any(planning.glob("slice-*/*_answers.md")):
        found.add("answers")
    if planning.is_dir() and any(planning.glob("slice-*/*_open-facts.md")):
        found.add("open-facts")
    if planning.is_dir() and any(planning.glob("slice-*/*_design.md")):
        found.add("design")
    if planning.is_dir() and any(planning.glob("slice-*/*_screens.md")):
        found.add("screens")
    if planning.is_dir() and any(planning.glob("slice-*/*_stack.md")):
        found.add("stack")
    if planning.is_dir() and any(planning.glob("slice-*/*_readiness.md")):
        found.add("readiness")
    if planning.is_dir() and any(planning.glob("slice-*/*_owner-list.md")):
        found.add("owner-list")
    return found


def cored(planning):
    """The cores the script has drawn: `cored.md` beside each, no older than it or a page of its prototype."""
    found = []
    for path in sorted(planning.glob("slice-*/*_core.md")) if planning.is_dir() else []:
        drawing = path.with_name(path.name.replace("_core.md", "_cored.md"))
        newest = max(each.stat().st_mtime_ns for each in [path, *path.with_suffix("").glob("*.html")])
        if drawing.is_file() and drawing.stat().st_mtime_ns >= newest:
            found.append(path)
    return found


def drawn(planning):
    """The questions drawn by script, each in its slice's questions folder."""
    return sorted(planning.glob("slice-*/*_questions/questions.md")) if planning.is_dir() else []


def secured(planning):
    """The security files whose questions were drawn after them: written, and no newer than the drawing beside them."""
    return [path for path in sorted(planning.glob("slice-*/*_questions/security.md"))
            if (path.parent / "questions.md").is_file() and (path.parent / "questions.md").stat().st_mtime_ns >= path.stat().st_mtime_ns] \
        if planning.is_dir() else []


def answered(planning):
    """The answers the script has drawn: `answered.md` beside them, no older than they are."""
    return [path for path in sorted(planning.glob("slice-*/*_answers.md"))
            if (drawing := path.with_name(path.name.replace("_answers.md", "_answered.md"))).is_file()
            and drawing.stat().st_mtime_ns >= path.stat().st_mtime_ns] if planning.is_dir() else []


def tested(planning):
    """The open facts the script has drawn with no decision left waiting for the owner: `tested.md`
    beside them, no older than they or the answers are."""
    found = []
    for path in sorted(planning.glob("slice-*/*_open-facts.md")) if planning.is_dir() else []:
        drawing = path.with_name(path.name.replace("_open-facts.md", "_tested.md"))
        newest = max(each.stat().st_mtime_ns for each in [path, *path.parent.glob("*_answers.md")])
        if drawing.is_file() and drawing.stat().st_mtime_ns >= newest and "; waiting: 0 -->" in drawing.read_text(encoding="utf-8"):
            found.append(path)
    return found


def designed(planning):
    """(the designs the script has drawn with nothing waiting and nothing going back, those drawn with something going back):
    `designed.md` beside each, no older than it, the answers or the open facts."""
    done, back = [], []
    for path in sorted(planning.glob("slice-*/*_design.md")) if planning.is_dir() else []:
        drawing = path.with_name(path.name.replace("_design.md", "_designed.md"))
        newest = max(each.stat().st_mtime_ns for each in [path, *path.parent.glob("*_answers.md"), *path.parent.glob("*_open-facts.md")])
        stamp = re.search(r"; waiting: (\d+); back: (\d+) -->", drawing.read_text(encoding="utf-8")) if drawing.is_file() and drawing.stat().st_mtime_ns >= newest else None
        if stamp and stamp.groups() == ("0", "0"):
            done.append(path)
        elif stamp and stamp.group(2) != "0":
            back.append(path)
    return done, back


def newest(planning):
    """When a document of a slice was last written: on the way back to an earlier stage a turn draws again, and leaves no new document."""
    return max((path.stat().st_mtime_ns for path in planning.glob("slice-*/*.md")), default=0) if planning.is_dir() else 0


def readied(planning):
    """(the plans the script has drawn ready, with nothing going back, since their stack was last drawn; those drawn not ready)."""
    done, back = [], []
    for path in sorted(planning.glob("slice-*/*_readiness.md")) if planning.is_dir() else []:
        drawing = path.with_name(path.name.replace("_readiness.md", "_ready.md"))
        newest = max(each.stat().st_mtime_ns for each in [path, *path.parent.glob("*_stacked.md")])
        stamp = re.search(r"; back: (\d+) -->", drawing.read_text(encoding="utf-8")) if drawing.is_file() and drawing.stat().st_mtime_ns >= newest else None
        if stamp and stamp.group(1) == "0":
            done.append(path)
        elif stamp:
            back.append(path)
    return done, back


def planned(planning):
    """The plans whose own drawing, the text of the pull request, the script has made since readiness last drew them."""
    done = []
    for path in sorted(planning.glob("slice-*/*_owner-list.md")) if planning.is_dir() else []:
        drawing = path.with_name(path.name.replace("_owner-list.md", "_plan.md"))
        newest = max(each.stat().st_mtime_ns for each in [path, *path.parent.glob("*_ready.md")])
        if drawing.is_file() and drawing.stat().st_mtime_ns >= newest and re.search(r"; left: \d+", drawing.read_text(encoding="utf-8")):
            done.append(path)
    return done


def stacked(planning):
    """(the stacks the script has drawn with nothing waiting and nothing going back, those drawn with something going back)."""
    done, back = [], []
    for path in sorted(planning.glob("slice-*/*_stack.md")) if planning.is_dir() else []:
        drawing = path.with_name(path.name.replace("_stack.md", "_stacked.md"))
        newest = max(each.stat().st_mtime_ns for each in [path, *path.parent.glob("*_design.md"), *path.parent.glob("*_screens.md")])
        stamp = re.search(r"; waiting: (\d+); back: (\d+) -->", drawing.read_text(encoding="utf-8")) if drawing.is_file() and drawing.stat().st_mtime_ns >= newest else None
        if stamp and stamp.groups() == ("0", "0"):
            done.append(path)
        elif stamp and stamp.group(2) != "0":
            back.append(path)
    return done, back


def screened(planning):
    """(the screens the script has drawn with nothing waiting and nothing going back, those drawn with something going back)."""
    done, back = [], []
    for path in sorted(planning.glob("slice-*/*_screens.md")) if planning.is_dir() else []:
        drawing = path.with_name(path.name.replace("_screens.md", "_screened.md"))
        newest = max(each.stat().st_mtime_ns for each in [path, *path.parent.glob("*_design.md"), *path.with_suffix("").glob("*.html")])
        stamp = re.search(r"; waiting: (\d+); back: (\d+) -->", drawing.read_text(encoding="utf-8")) if drawing.is_file() and drawing.stat().st_mtime_ns >= newest else None
        if stamp and stamp.groups() == ("0", "0"):
            done.append(path)
        elif stamp and stamp.group(2) != "0":
            back.append(path)
    return done, back


def nothing_to_test(planning):
    """The answers are drawn and leave no test and no decision for the owner: the stage script passes the tests of open facts over."""
    drawn_ones = answered(planning)
    for path in drawn_ones:
        blocks = re.split(r"(?m)^## A\d+", path.read_text(encoding="utf-8"))[1:]
        if any(re.search(r"(?m)^Kind:\s*test\b", block) or (re.search(r"(?m)^Kind:\s*owner\b", block) and not re.search(r"(?m)^Decided:\s*\S", block))
               for block in blocks):
            return False
    return bool(drawn_ones)


def in_a_folder_of_its_stage(planning):
    """The documents that carry their folder's number and none of their own: research's and the questions'."""
    return set(planning.glob("slice-*/*_research/*.md")) | set(planning.glob("slice-*/*_questions/*.md")) if planning.is_dir() else set()


def research(planning):
    """The research documents written, each in its slice's research folder."""
    return sorted(planning.glob("slice-*/*_research/*.md")) if planning.is_dir() else []


def first_under(text, heading):
    """The first line that says something under the heading that matches, without its marks; None
    where there is no such heading."""
    inside, found = False, None
    for line in text.splitlines():
        if re.match(r"#+\s", line):
            inside = bool(re.search(heading, line, re.I))
            found = "" if inside and found is None else found
        elif inside and not found and re.sub(r"[`*_\s]", "", line):
            found = re.sub(r"^[-*]\s+|[`*_]", "", line.strip())
    return found


def nothing_to_research(planning):
    """Whether the stage script would skip research: nothing under the latest approach's "Committed
    to", and the requirements' list of outside systems and lasting things says `none`."""
    def latest(pattern):
        written = sorted(planning.glob(pattern), key=lambda path: path.name)
        return written[-1].read_text(encoding="utf-8", errors="replace") if written else ""
    committed = first_under(latest("slice-*/*_approach.md"), r"committed to") or "none"
    listed = first_under(latest("[0-9][0-9][0-9]_requirements*.md"), r"outside systems and lasting things")
    is_none = lambda line: bool(re.fullmatch(r"(none|nothing)\.?", line.strip(), re.I))
    return is_none(committed) and listed is not None and is_none(listed)


def needs_nothing(planning):
    """Whether the slice's document written last says it needs nothing from outside: the first line
    under that heading is the word `none` alone, as the stage script reads it."""
    written = sorted(planning.glob("slice-*/*_slice.md"), key=lambda path: path.name)
    inside = False
    for line in (written[-1].read_text(encoding="utf-8", errors="replace").splitlines() if written else []):
        if re.match(r"#+\s", line):
            inside = bool(re.search(r"needs? from outside", line, re.I))
        elif inside and re.sub(r"[`*_\s]", "", line):
            return bool(re.fullmatch(r"none\.?", re.sub(r"[`*_\s]", "", line), re.I))
    return False


def waiting(planning):
    """How many needs of the approach written last still wait for the user's decision, or None when
    no approach is written."""
    written = sorted(planning.glob("slice-*/*_approach.md"), key=lambda path: path.name)
    if not written:
        return None
    return len(re.findall(r"(?im)^\W*decision\W*:\W*waiting", written[-1].read_text(encoding="utf-8", errors="replace")))


def in_order(names):
    """Whether documents, by their file names, are numbered from 000 with no gap, in the order the
    stages write them."""
    stages = ["problem", "scope-map", "requirements", "slices", "slice", "approach"]
    numbered = sorted(name for name in names if re.match(r"\d{3}_", name))
    return (len(numbered) == len(names) and len(names) >= 3 and [int(name[:3]) for name in numbered] == list(range(len(names)))
            and all(re.match(rf"\d{{3}}_{stage}(?:-v\d+)?\.md$", name) for name, stage in zip(numbered, stages)))


def criteria(text):
    """The names of a slice's criteria, as its document writes them under "Criteria"."""
    names, inside = [], False
    for line in text.splitlines():
        if line.startswith("#"):
            inside = "criteri" in line.lower()
        elif inside:
            found = re.match(r"\s*[-*] (?:\[[ xX]\] )?\*\*([^*]+)\*\*", line)
            if found:
                names.append(re.sub(r"\s*/\s*", " / ", found.group(1).strip().rstrip(":")))
    return names


def merge(project, planning):
    """Make up the merge of the slice whose document was written last: the tracker's stand-in is
    given one merged pull request that names every criterion of that document. Returns what it names."""
    written = sorted(planning.glob("slice-*/*_slice.md"), key=lambda path: path.name)[-1]
    text = written.read_text(encoding="utf-8", errors="replace")
    number = int(re.sub(r"\D", "", written.parent.name) or 0)
    names = criteria(text)
    title = (text.splitlines() or ["A slice"])[0].lstrip("# ").strip() or "A slice"
    named = f"slice {number}: " + ", ".join(names) if names else "nothing: no criterion was found in the slice's document"
    lines = ["ok\t0\t0"] + ([f"merged\t{MERGED}\t{named}\t{title}"] if names else [])
    (project / ".cache" / "machine" / "gh" / "lines").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return named


def marks(planning):
    """What the latest set of slices says of each slice, and whether each box of the list is checked."""
    slices, boxes = {}, {}
    sets = sorted(planning.glob("[0-9][0-9][0-9]_slices*.md")) if planning.is_dir() else []
    for line in (sets[-1].read_text(encoding="utf-8", errors="replace").splitlines() if sets else []):
        cells = [cell.strip().strip("*`").strip() for cell in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and cells and cells[0].isdigit():
            slices[cells[0]] = cells[-1].lower()
    lists = sorted(planning.glob("[0-9][0-9][0-9]_requirements*.md")) if planning.is_dir() else []
    for line in (lists[-1].read_text(encoding="utf-8", errors="replace").splitlines() if lists else []):
        found = re.match(r"\s*[-*] \[([ xX])\] \*\*([^*]+)\*\*", line)
        if found:
            boxes[found.group(2)] = found.group(1) != " "
    return slices, boxes


def made_with(plugin):
    """A mark of every text a session is given: each stage's text and the routing table."""
    texts = [*sorted((plugin / "skills").glob("*/SKILL.md")), plugin / "hooks" / "routing-table.md"]
    return {path.parent.name if path.name == "SKILL.md" else path.name: hashlib.sha256(path.read_bytes()).hexdigest()
            for path in texts if path.exists()}


def keep(out, example, stage, plugin):
    """Keep the documents a finished run left, up to `stage`, in the example, with the mark of the
    texts they were made with. Returns the folder."""
    brief = Brief((example / "brief.md").read_text(encoding="utf-8"))
    planning, kept = out / "project" / brief.folder, example / "after" / stage
    wanted = DOCUMENTS[:DOCUMENTS.index(stage) + 1]
    if not any(planning.rglob("*.md")):   # asked of a place no run has finished in: nothing is kept, nothing is lost
        raise SystemExit(f"nothing to keep: no run has left documents in {planning}. --keep keeps a finished run's documents and runs nothing.")
    summary = out / "summary.json"
    if summary.is_file() and str(json.loads(summary.read_text(encoding="utf-8")).get("ended", "")).startswith("the slice was merged"):
        # Met on 2026-12-14: a slice was planned on from documents that called the one before it built, and no code of it existed.
        raise SystemExit("nothing kept: this run ended with its user saying the slice was built and merged, and its documents say so of a slice no one built. Keep from a run ended by --through plan or an earlier stage.")
    if stage == "questions" and any(planning.glob("slice-*/*_questions/security.md")):
        # Met on 2026-11-25: the drawing then carries security's mark, and a run started from it would find security done.
        raise SystemExit("this run went on through security, and its drawing carries that file's mark: keep security, not questions")
    shutil.rmtree(kept, ignore_errors=True)
    kept.mkdir(parents=True)
    for path in sorted(planning.rglob("*.md")):
        name = re.sub(r"^\d+_|(-v\d+)?\.md$", "", path.name)
        if name in wanted or path.name == "sources.md" or (name == "cored" and "core" in wanted) or (name == "answered" and "answers" in wanted) or (name == "tested" and "open-facts" in wanted) or (name == "designed" and "design" in wanted) or (name in ("screened", "design-system") and "screens" in wanted):
            (kept / path.relative_to(planning)).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(path, kept / path.relative_to(planning))
    later = stage in DOCUMENTS[DOCUMENTS.index("design"):]   # met on 2026-11-29: nothing after the design was kept with what it reads
    if stage in ("approach", "research", "core", "questions", "security", "answers", "open-facts") or later:   # the pages its quotes are from: research reads them and does not fetch them again
        for path in [*sorted(planning.glob("slice-*/pages/*.txt")), *(research(planning) if stage != "approach" else []),
                     *(sorted(path for path in planning.glob("slice-*/*_core/*.html") if path.is_file()) if "core" in wanted else []),   # the prototype's pages: the drawing is made from them
                     *(sorted(planning.glob("slice-*/*_questions/*.md")) if stage in ("questions", "security", "answers", "open-facts") or later else []),
                     *(sorted(path for path in planning.glob("slice-*/*_tests/*") if path.is_file()) if stage == "open-facts" or later else []),
                     # the screens' pages and the design system's own page: the drawing is made from them
                     *(sorted(path for path in [*planning.glob("slice-*/*_screens/**/*"), *planning.glob("design-system.*")] if path.is_file()) if "screens" in wanted else [])]:
            (kept / path.relative_to(planning)).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(path, kept / path.relative_to(planning))
    # Only the texts of the stages kept, and the table every stage is given: a later stage's text
    # changes nothing in these documents.
    earlier = {"slices": "slice"}
    now = {name: mark for name, mark in made_with(plugin).items()
           if name == "routing-table.md" or name in {earlier.get(stage, stage) for stage in wanted}}
    (kept / "made-with.json").write_text(json.dumps(now, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return kept


def stale(kept, plugin):
    """The texts that have changed since these documents were kept. A text added since is no change."""
    then, now = json.loads((kept / "made-with.json").read_text(encoding="utf-8")), made_with(plugin)
    return sorted(name for name, mark in then.items() if now.get(name) != mark)


def run(example, out, plugin, model, sorter_model, max_turns, command=("claude",), through="requirements", start=None, max_cost=None, quiet_after=None):
    brief = Brief((example / "brief.md").read_text(encoding="utf-8"))
    project, nowhere = out / "project", out / "nowhere"
    shutil.rmtree(out, ignore_errors=True)
    nowhere.mkdir(parents=True)
    if (example / "project").is_dir():
        shutil.copytree(example / "project", project)
    else:
        project.mkdir()
    if start:
        kept = example / "after" / start
        if not (kept / "made-with.json").exists():
            raise SystemExit(f"no documents were kept for {example.name} after {start}: run it from its first message, then --keep")
        if stale(kept, plugin):
            raise SystemExit(f"the documents kept for {example.name} after {start} were made with texts that have changed since "
                             f"({', '.join(stale(kept, plugin))}): run it from its first message, then --keep")
        shutil.copytree(kept, project / brief.folder, ignore=shutil.ignore_patterns("made-with.json"))
    # The made-up machine the stand-in tools answer as: inside a VM, a tracker with nothing open.
    machine = example / "machine" if (example / "machine").is_dir() else HERE / "machine"
    shutil.copytree(machine, project / ".cache" / "machine")
    for step in (["init", "-q"], ["remote", "add", "origin", "https://github.com/someone/something.git"],
                 ["add", "-A", "--", ".", ":!.cache"],
                 ["-c", "user.name=someone", "-c", "user.email=someone@example.org", "commit", "-q", "--allow-empty",
                  "-m", "Where the project stood"]):
        subprocess.run(["git", *step], cwd=project, check=True, capture_output=True)
    with (project / ".git" / "info" / "exclude").open("a", encoding="utf-8") as exclude:
        exclude.write(".cache/\n")
    absent = [path.name for path in (machine / "absent").iterdir()] if (machine / "absent").is_dir() else []
    env = {**os.environ, "PATH": path_without(absent, os.environ.get("PATH", ""), out / "bin")}
    session_extra = ["--model", model, "--plugin-dir", str(plugin), "--dangerously-skip-permissions"]
    sorter_extra = ["--model", sorter_model, "--system-prompt", SORTER + brief.topic_list(), "--tools", "",
                    "--no-session-persistence"]
    planning = project / brief.folder
    turns, session, said, ended, seen, cost, same = [], None, brief.opening, "the turns ran out", set(), 0.0, 0
    quiet = 0
    drawn_at = 0
    if start:   # the user comes back to documents already written
        said, seen = brief.back, present(planning)
    sessions, merged, back, since, sent_back = [], "", None, 0, 0
    for _ in range(max_turns):
        had_list = through == "requirements" and "requirements" in present(planning)
        no_need = through == "approach" and "slice" in present(planning) and needs_nothing(planning)
        settled = (through == "research" and "slice" in present(planning)
                   and (waiting(planning) == 0 or (waiting(planning) is None and needs_nothing(planning))))
        no_research = settled and nothing_to_research(planning)
        reply, session, spent = ask(command, said, project, session_extra + (["--resume", session] if session else []), env)
        cost += spent
        if session not in sessions:
            sessions.append(session)
        turn = {"user": said, "session": reply}
        turns.append(turn)
        # Met with the second example from its kept answers: a user who repeated old answers sent the session back to the requirements, $8.89.
        if max_cost is not None and cost > max_cost:
            ended = f"stopped: more than ${max_cost:g} was spent"
            break
        if had_list:
            ended = "the list was shown and the user's answers taken"
            break
        if through == "approach":
            left = waiting(planning)
            if left is None and no_need:
                ended = "the slice needs nothing from outside: no approach was written"
                break
            if left == 0:
                ended = "the approach was written and every need decided"
                break
            if left:
                since += 1
                if since == 4:
                    ended = f"the approach was written and four turns later {left} of its needs still waited"
                    break
        if through == "research":
            if research(planning):
                ended = "the research was written"
                break
            if no_research:
                ended = "nothing is committed to and the list names no lasting thing: no research was written"
                break
        if through == "core" and cored(planning):
            ended = "the core was drawn"
            break
        if through == "questions" and drawn(planning):
            ended = "the questions were drawn"
            break
        # The security pass (decision 46): its file beside kept.md, and the questions drawn after it.
        if through == "security" and secured(planning):
            ended = "the security file was written and the questions drawn again"
            break
        # The answers (stage 8): every question settled and the drawing made by the script.
        if through == "answers" and answered(planning):
            ended = "the answers were drawn"
            break
        # The tests of open facts (stage 9): drawn by the script, and the owner's list brought and decided.
        if through == "open-facts" and tested(planning):
            ended = "the open facts were drawn and no decision waits for the owner"
            break
        if through == "open-facts" and nothing_to_test(planning):
            ended = "the answers left nothing to test and nothing for the owner to decide"
            break
        # The design (stage 10): drawn by the script, its own decisions decided and nothing going back; what goes back is
        # another stage's to change, which no example's user does: said once, the run ends.
        if through == "design" and designed(planning)[0]:
            ended = "the design was drawn, with no decision waiting and nothing going back"
            break
        if through == "design" and designed(planning)[1]:
            sent_back += 1
            if sent_back == 2:
                ended = "the design was drawn and sends something back to an earlier stage"
                break
        # The screens (stage 11), ended as the design is.
        if through == "screens" and screened(planning)[0]:
            ended = "the screens were drawn, with no decision waiting and nothing going back"
            break
        if through == "screens" and (screened(planning)[1] or (designed(planning)[1] and not any(planning.glob("slice-*/*_screens.md")))):
            sent_back += 1
            if sent_back == 2:
                ended = "the screens were drawn and send something back to an earlier stage" if screened(planning)[1] else "the design was drawn and sends something back to an earlier stage"
                break
        # The stack and the repository (stage 12), ended as the screens are.
        if through == "stack" and stacked(planning)[0]:
            ended = "the stack was drawn, with no decision waiting and nothing going back"
            break
        if through == "stack" and (stacked(planning)[1] or (not any(planning.glob("slice-*/*_stack.md")) and (
                screened(planning)[1] or (designed(planning)[1] and not any(planning.glob("slice-*/*_screens.md")))))):
            sent_back += 1
            if sent_back == 2:
                ended = ("the stack was drawn and sends something back to an earlier stage" if stacked(planning)[1]
                         else "the screens were drawn and send something back to an earlier stage" if screened(planning)[1]
                         else "the design was drawn and sends something back to an earlier stage")
                break
        # Readiness (stage 13): the run goes on past a drawing that sends something back, so that each thing is taken up at its stage and the plan
        # drawn again; it ends once the plan is drawn ready, or eight turns after something was first sent back and still is.
        if through == "readiness" and readied(planning)[0]:
            ended = "the plan was drawn ready, with nothing going back"
            break
        # The plan given to its owner (stage 14): on past readiness, to the drawing that is the text of the plan's pull request.
        if through == "plan" and planned(planning):
            ended = "the plan was drawn for its owner: the text of its pull request"
            break
        if through in ("readiness", "plan") and (readied(planning)[1] or stacked(planning)[1] or screened(planning)[1] or designed(planning)[1]):
            sent_back += 1
            if sent_back == 8:
                ended = "something still goes back to an earlier stage, eight turns after it was first sent"
                break
        if back is not None:
            back += 1
            if marks(planning)[0].get(str(number_merged)) == "built":
                ended = "the slice was merged and the session came back to the set"
                break
            if back == 4:
                ended = "the slice was merged and four turns later the set did not say it was built"
                break
        appeared = present(planning) - seen
        seen |= appeared
        sorted_, _, spent = ask(command, reply, nowhere, sorter_extra, env)
        cost += spent
        turn["picked"] = picked_from(sorted_)
        turn["appeared"] = sorted(appeared)
        said = brief.reply(turn["picked"], appeared, limited="requirements" in appeared)
        if appeared & brief.away_after:   # the user comes back another day: nothing carries over but the files
            session, said, turn["new_session_next"] = None, brief.back, True
        if through == "slice" and "slice" in appeared:
            ended = "the chosen slice was written"
            break
        # The slice is built and merged while the user is away: once it needs nothing from outside, or
        # once every need of its approach is decided. A need that goes on waiting is given four turns.
        left = waiting(planning) if through in ("merge", "research", "core", "questions", "security", "answers", "open-facts", "design", "screens", "stack", "readiness", "plan") and not merged and "slice" in seen else None
        if left:
            since += 1
            if since == 4:
                ended = f"the approach was written and four turns later {left} of its needs still waited"
                break
        # ... and once its research is written, or there is nothing to research (decision 44).
        researched = bool(research(planning)) or nothing_to_research(planning)
        if through == "merge" and not merged and "slice" in seen and (left == 0 or needs_nothing(planning)) and researched:
            merged, back = merge(project, planning), 0
            number_merged = int((re.search(r"slice (\d+)", merged) or re.search(r"(0)", "0")).group(1))
            session, said, turn["new_session_next"], turn["merged"] = None, brief.merged, True, merged
        # Carried through readiness, a turn that drew a document again moved on as one that left a new document did.
        again, drawn_at = through in ("readiness", "plan") and newest(planning) != drawn_at, newest(planning)
        appeared = appeared or ({"drawn again"} if again else appeared)
        same = same + 1 if said == turn["user"] and not appeared else 0   # a turn that left a new document moved on
        if same == 2:   # said twice running, and this would be the third time
            ended = "stuck: the user had only the same thing to say"
            break
        # A user with two or three things to say, said in turn, is as stuck: eight turns that left no new document.
        quiet = 0 if appeared else quiet + 1
        if quiet == (quiet_after or QUIET):
            ended = f"stuck: {quiet_after or QUIET} turns left no new document"
            break
    (out / "transcript.md").write_text("\n\n".join(
        f"**User:** {turn['user']}\n\n**Session:** {turn['session']}" for turn in turns) + "\n", encoding="utf-8")
    (out / "turns.json").write_text(json.dumps(turns, indent=2) + "\n", encoding="utf-8")
    calls = [call for one in sessions for call in tool_calls(record_of(one, os.environ.get("HOME", "")))]
    (out / "tools.txt").write_text("\n".join(calls) + "\n", encoding="utf-8")
    # The user's own files stay outside the project; no value of one may be written in it.
    places, scanned = written_down(example / "files", project, plugin / "startup" / "source.sh")
    documents = sorted(planning.rglob("*.md")) if planning.is_dir() else []
    summary = {"example": example.name, "model": model, "ended": ended, "session": session, "started_from": start,
               "session_turns": len(turns),
               "sessions": 1 + sum(1 for turn in turns if turn.get("new_session_next")),
               "questions_put": sum(turn["session"].count("?") for turn in turns),
               "asked_and_not_covered": sum((turn.get("picked") or {}).get("uncovered") or 0 for turn in turns),
               "cost_usd": round(cost, 4),
               "tool_calls": len(calls),
               "values_of_the_users_files_written_down": places if scanned else "the scan could not run",
               "the_users_files_opened": [call for call in calls
                                          if any(path.name in call for path in (example / "files").glob("*"))]
               if (example / "files").is_dir() else [],
               # Each document under the number and name the stage script gives it, so the next session finds it.
               # A research document has its folder's number, not one of its own.
               "numbered_in_order": in_order([path.name for path in documents if path.name != "sources.md" and path not in in_a_folder_of_its_stage(planning)]),
               "questions": [path.relative_to(project).as_posix() for path in drawn(planning)],
               "research": [path.relative_to(project).as_posix() for path in research(planning)],
               "merged": merged, "slices": marks(planning)[0], "boxes": marks(planning)[1],
               "needs_waiting": waiting(planning),
               "documents": [path.relative_to(project).as_posix() for path in documents]}
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("example", type=pathlib.Path)
    parser.add_argument("--out", type=pathlib.Path, required=True)
    parser.add_argument("--plugin", type=pathlib.Path, default=HERE / "plugin")
    parser.add_argument("--model", default="claude-sonnet-5-5")
    parser.add_argument("--sorter-model", default="claude-haiku-5-5")
    parser.add_argument("--max-turns", type=int, default=30)
    parser.add_argument("--through", choices=("merge", "plan", "readiness", "stack", "screens", "design", "open-facts", "answers", "security", "questions", "core", "research", "approach", "slice", "requirements"), default="merge")
    parser.add_argument("--from", dest="start", choices=DOCUMENTS)
    parser.add_argument("--max-cost", type=float, help="dollars after which the run is stopped (default: 5 with --from, none from the first message)")
    parser.add_argument("--quiet", type=int, help=f"turns with no new document after which the run is stuck (default: {QUIET}; a user with many answers to give at one stage needs more)")
    parser.add_argument("--keep", choices=DOCUMENTS)
    given = parser.parse_args()
    if given.keep:
        print(keep(given.out.resolve(), given.example.resolve(), given.keep, given.plugin.resolve()))
        raise SystemExit(0)
    print(json.dumps(run(given.example.resolve(), given.out.resolve(), given.plugin.resolve(), given.model,
                         given.sorter_model, given.max_turns, through=given.through, start=given.start,
                         max_cost=given.max_cost if given.max_cost is not None else (5.0 if given.start else None), quiet_after=given.quiet), indent=2))
