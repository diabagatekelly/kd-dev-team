#!/usr/bin/env python3
"""A gap met in the build answered in the plan, by a session of the planning stage whose it is, at once (the owner's choice of 2026-12-19): never a
stop, never the owner's to read.

Called by `principles.py gap` while the builder's command waits, and by the end for a finding its sorting sent to planning or research. One planner
session, on the planning stages' model, in the project, with the whole plan and its kept pages: it first looks whether the plan says it already (the
answer is the document and the line, and nothing changes: counted, as a gap that was none); else it writes the answer into the plan's own document.
An answer costly to undo (money, security, personal data, the shape of what is stored) is argued against by a second session, and the first
settles it, once. The plan's own checks are run on the change (`start.check_ready`), the register is made again from it (`start.make_again`), the
gap and its answer are written in the plan (`gaps-answered.md` in the slice's folder) and the change is committed on the build's branch alone ("The
plan answers a gap: ROW"). Where the planner does not return, or its answer does not hold, nothing of the plan changes, and the gap is recorded
`unanswered: the planner did not return`, which the end's scripts report.

No model of its own: the sessions are the conductor's command (`KD_PLAN_COMMAND`), run here; the unit tests stand in for them (`run_session`).
"""
import importlib.util
import io
import json
import pathlib
import re
import sys

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


start = _load("start", _HERE / "start.py")
sessions = _load("sessions", _HERE / "sessions.py")
register = start.register

TEXTS = _HERE.parent / "steps" / "17-build" / "eval"
TEXT, AGAINST = TEXTS / "planner-text.md", TEXTS / "planner-against-text.md"
COMMAND = "KD_PLAN_COMMAND"           # the session line the conductor hands each builder, for its planner
RECORD = "gaps-answered.md"           # in the slice's folder: each gap the plan answered during the build, and its answer
SAYS = ("the plan says", "answered", "decided for the owner", "later")
PLACED = "placed-later.json"          # in the build's folder: what the planner placed for a later slice, each issued with the pull request (0.1.30)
# A planner's minutes: not the build's stall guard (`sessions.STALL_MINUTES`), as it runs inside the builder's own `gap` command, which the
# builder's shell ends at thirty minutes at most (`sessions.SHELL_WAIT`), and a second session may argue against its answer. No money's ceiling.
MINUTES = 10
UNANSWERED = "unanswered: the planner did not return"
SUBJECT = start.GAP_SUBJECT                    # each answer's commit, as the start tells it
MODEL = sessions.MODELS["cut"]        # the planning stages' model, as the cut's


def run_session(command, project, environ, folder, minutes, given):
    """The seam of the planner's sessions: (how it ended, its seconds). The unit tests put a stand-in here."""
    code, seconds, _wall = sessions.session(command, project, environ, folder, minutes, given)
    return code, seconds


def slug(row):
    return re.sub(r"[^a-z0-9]+", "-", row.lower()).strip("-") or "gap"


def outside_plan(machine, inside):
    """The changes in no commit outside the plan's folder, as git lists them: what a planner must leave as it found it."""
    code, said = machine.git("status", "--porcelain", "--untracked-files=all")
    return sorted(line for line in said.splitlines() if code == 0 and line[3:].strip('"') and not line[3:].strip('"').startswith(inside))


def put_back(machine, inside):
    machine.git("checkout", "--", inside)
    machine.git("clean", "-fdq", "--", inside)


def one(read, machine, command, kind, text, values, name):
    """One session of the planner (`kind` planner or against): (the object its file holds, or None; why not)."""
    folder = read["made"] / "sessions" / name
    number = 1
    while (folder / str(number)).exists():
        number += 1
    folder = folder / str(number)
    out = folder / "out"
    out.mkdir(parents=True)
    unknown, given = sessions.fill(text.read_text(encoding="utf-8"), {**values, "out": out.resolve().as_posix()})
    if unknown:
        return None, f"the planner's text marks a place with no value ({', '.join(unknown)})"
    (folder / "text.md").write_text(given, encoding="utf-8")
    environ = {**machine.environ, "KD_SESSION": name, "KD_KIND": kind, "KD_MODEL": MODEL, "KD_MAX_MINUTES": f"{MINUTES:g}",
               "KD_OUT": out.resolve().as_posix(), "BASH_DEFAULT_TIMEOUT_MS": str(sessions.SHELL_WAIT_DEFAULT), "BASH_MAX_TIMEOUT_MS": str(sessions.SHELL_WAIT_DEFAULT)}
    environ.pop(COMMAND, None)
    code, _seconds = run_session(command, read["project"], environ, folder, MINUTES, given)
    path = out / ("answer.json" if kind == "planner" else "against.json")
    try:
        held = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None, "it ended " + ("at its ceiling" if code is None else f"with {code}") + f" and wrote no {path.name} that is JSON"
    return (held if isinstance(held, dict) else None), ("" if isinstance(held, dict) else f"{path.name} is no object")


def document_of(read, where):
    """The plan's document a planner's `where` names, read leniently (met in the 0.1.27 smoke run, two of eight refused for its shape alone): with or
    without `planning/SLICE/` before it, with or without a line after it; a bare name is the slice's own document. None where none is."""
    name = re.sub(r":\d+(?:-\d+)?$", "", str(where or "").strip().strip("`")).strip()
    if not name:
        return None
    for base in (read["project"], read["planning"], read["folder"], read["folder"].parent):
        path = (base / name).resolve()
        if path.is_file() and (read["planning"].resolve() in path.parents):
            return path
    return None


def checked(held, read, changed, kept=None):
    """Why the planner's answer does not hold, or ''. The owner's rule for 0.1.30 (met in their build on 0.1.27, where the slice grew from 6
    criteria to 87 rows): what the plan says is no gap; new behaviour comes into this slice only where a criterion of the slice cannot hold without
    it, and names it; anything else is placed for a later slice, and nothing of the plan is changed for it."""
    if held is None:
        return "no answer"
    if held.get("says") not in SAYS:
        return f"\"says\" is {held.get('says')!r}, and it is one of {', '.join(SAYS)}"
    if held["says"] == "later":
        if not str(held.get("slice") or "").strip() or not str(held.get("why") or "").strip():
            return "a later slice is named (`slice`: the slice of the set it belongs to, or `a new slice`) with why (`why`)"
        return "it is placed for later, and the plan was changed all the same" if changed else ""
    if not str(held.get("answer") or "").strip():
        return "an answer is given in words"
    if document_of(read, held.get("where")) is None:
        return f"{held.get('where')} names no document of the plan"
    if held["says"] == "the plan says" and changed:
        return "the plan says it, and the plan was changed all the same"
    if held["says"] != "the plan says" and not changed:
        return "an answer was given, and no document of the plan holds it"
    if held["says"] != "the plan says" and kept is not None:
        own = {row["name"] for row in kept.get("rows", []) if (row.get("from") or "the slice") == "the slice"}
        criterion = str(held.get("criterion") or "").strip()
        if not criterion:
            return ("an answer into this slice names the criterion of the slice that cannot hold without it (`criterion`); new behaviour no criterion "
                    "needs is placed for a later slice (`\"says\": \"later\"`)")
        if criterion not in own:
            return f"{criterion} is no criterion of the slice: one of {', '.join(sorted(own))}"
    return ""


def placed(read):
    """[each placement for a later slice] the build's folder keeps, or []."""
    try:
        listed = json.loads((read["made"] / PLACED).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return [each for each in listed if isinstance(each, dict) and each.get("row") and each.get("slice")] if isinstance(listed, list) else []


def place(read, row, question, held, source, step=None):
    """What the planner placed for a later slice, kept in the build's folder (`placed-later.json`) and said in its notes: the end files each as an issue
    labelled with the slice it belongs to, which the startup's report asks to be placed in the set of slices (the owner's rule for 0.1.30)."""
    path = read["made"] / PLACED
    listed = [each for each in placed(read) if each.get("row") != row] + [{"row": row, "question": question.strip(), "slice": held["slice"].strip(),
                                                                       "why": held["why"].strip(), "from": source, "step": step, "at": start.now()}]
    start.write(path, json.dumps(listed, indent=2, ensure_ascii=False) + "\n")
    notes = read["made"] / "notes.md"
    was = notes.read_text(encoding="utf-8") if notes.is_file() else "# Notes\n"
    line = f"- {row}: placed for {held['slice'].strip()}, not built in this slice ({held['why'].strip()}): {question.strip()}"
    if line not in was:
        start.write(notes, was.rstrip("\n") + "\n\n" + line + "\n")


ANSWER_NAME = re.compile(r"^## A(\d+)\b", re.M)
DRAWS = (("questions", "questions/questions.py"), ("answers", "answers/answers.py"), ("open facts", "openfacts/openfacts.py"), ("design", "designing/design.py"),
         ("screens", "screens/screens.py"), ("stack", "stack/stack.py"))          # each stage of the plan readiness reads, by its own draw command
LAST = (("readiness", "readiness/readiness.py"), ("plan", "plan/plan.py"))


def next_answer(read):
    """The name a new answer takes, from the plan as it stands: one past the highest the slice's documents hold (met in the 0.1.27 smoke run: every
    planner named its new answer A945)."""
    numbers = [int(number) for path in read["folder"].glob("*.md") for number in ANSWER_NAME.findall(path.read_text(encoding="utf-8", errors="replace"))]
    return f"A{max(numbers, default=0) + 1}"


def draw_command(read, script):
    return f"python3 -I {(_HERE.parent / script).as_posix()} draw {start.relative(read, read['folder'])}"


def stale_stages(read):
    """The stages of the plan not drawn as their documents stand, in their order, as readiness reads them."""
    fresh = start.load(str(read["folder"]))
    return [name for name, _said, done in start.readiness.stages(fresh["readiness"]) if not done]


def draw_stage(read, machine, stage):
    """A stage of the plan drawn again by its own command: '' where it drew, else what it refused. The seam the unit tests stand in for."""
    script = dict((*DRAWS, *LAST))[stage]
    code, said = machine.here([sys.executable, "-I", str(_HERE.parent / script), "draw", start.relative(read, read["folder"])], timeout=600)
    return "" if code == 0 else said.strip()[-1500:]


MID_BUILD = ("questions", "answers")          # the stages a gap's answer is drawn by mid-build: the later ones are not drawn again, and are carried
# A gap of the stack stage is settled in the plan: the criterion changed to what the stack does, or the stack's document changed and drawn again by
# its own script (met in two real builds, 2026-12-22: the planner answered that the stack's document was at fault, changed nothing, and the gate went
# on refusing the workflow's line three sessions in turn). The stack is drawn mid-build for it alone; its later stages are carried as drawn.
STACK = "stack"


def drawn_by(stage):
    """The stages a gap's answer is drawn by mid-build, in their order: the stack's own too for a gap of the stack stage."""
    return (*MID_BUILD, STACK) if stage == STACK else MID_BUILD


def redrawn(read, machine, stage=None):
    """The answer drawn by its own stage, mid-build (met in the 0.1.27 planner's proof: drawing the whole plan again on a built branch made the design
    and the stack react to the code, and the planner removed an answer and edited both to get through): the questions and the answers drawn again
    where they stand stale, in that order, and nothing after them but the stack for a gap of its own. '' where they hold, else the refusal, with its
    stage."""
    stages = drawn_by(stage)
    for _round in range(len(stages) + 1):
        stale = [each for each in stale_stages(read) if each in stages]
        if not stale:
            return ""
        said = draw_stage(read, machine, stale[0])
        if said:
            return f"{stale[0]}: {said}"
    return "the answers were drawn again and still stand stale"


def documents(read, machine, stage=None):
    """The plan's documents a planner may change (the answers, their drawing and the questions'; for a gap of the stack stage, the slice's criteria and
    the stack's document and drawing besides), by path from the project."""
    drawn, written, answered = start.answers.find(read["folder"])
    allowed = {start.relative(read, path) for path in (written, answered) if path is not None}
    if stage == STACK:
        allowed |= {start.relative(read, path) for pattern in ("[0-9]*_slice.md", "[0-9]*_stack.md", "[0-9]*_stacked.md") for path in read["folder"].glob(pattern)}
    questions = read["folder"] / (drawn.parent.name if drawn else "007_questions")
    return allowed, start.relative(read, questions) + "/"


def answers_now(read):
    """{an answer's name: its text as written} of the plan's answers document."""
    _drawn, written, _answered = start.answers.find(read["folder"])
    found = start.answers.read(written.read_text(encoding="utf-8")) if written else []
    return {each["name"]: json.dumps(each["fields"], sort_keys=True) for each in found}


def beyond_the_answer(read, before, after, changed, held, stage=None):
    """What a planner changed beyond adding its answer, in plain words, or '': a document other than the answers' or the questions' (or, for a gap of
    the stack stage, the slice's or the stack's), or an answer that stood removed or rewritten, but the one it names (`changes`) where an existing
    answer truly must change."""
    allowed, questions = documents(read, None, stage)
    others = [path for path in changed if path not in allowed and not path.startswith(questions) and not path.endswith("/" + RECORD)]
    if others:
        return f"{others[0].rsplit('/', 1)[-1]} is not the answers' nor the questions' document"
    named = str((held or {}).get("changes") or "").strip()
    touched = [name for name, text in before.items() if after.get(name) != text and name != named]
    return f"{touched[0]} is removed or changed, and it stood before the gap" if touched else ""


def disagreeing(read, stage, before):
    """Why an answer to a gap of the stack stage does not hold, or '': it changes neither a criterion nor the stack's drawing, so the two still disagree
    (`before`: the stack's mark and the criteria as the plan stood before it)."""
    if stage != STACK:
        return ""
    fresh = start.load(str(read["folder"]))
    if (start.stack_mark(fresh), start.readiness.criteria(fresh["readiness"])) != before:
        return ""
    return ("a gap of the stack stage is settled in the plan: the criterion changed to what the stack does, or the stack's document changed and drawn "
            "again so the stack does it; this answer changes neither")


def criteria_now(read):
    fresh = start.load(str(read["folder"]))
    return start.stack_mark(fresh), start.readiness.criteria(fresh["readiness"])


def changed_paths(machine, inside):
    code, said = machine.git("status", "--porcelain", "--untracked-files=all", "--", inside)
    return [line[3:].strip().strip('"') for line in said.splitlines() if code == 0 and line.strip()]


def record_line(row, question, held, step):
    return (f"## {row}, step {step}\n\nThe question: {question.strip()}\n\nThe answer ({held['says']}, {held['where']}): {held['answer'].strip()}\n\n"
            "The plan changed during the build: the answers were drawn again, and its later stages were not drawn again (open facts, design, screens, "
            "stack, readiness and the plan), their drawings carried as they were.\n")


def ask(read, machine, kept, row, stage, question, files, step, out, command=None, stamped=True):
    """The gap answered in the plan: {"says", "where", "answer", "costly", "commit"} as recorded, or {"unanswered": why}. The register is made again where
    the plan changed, and saved; the caller reads it again."""
    command = command or machine.environ.get(COMMAND, "")
    inside = start.relative(read, read["planning"]) + "/"
    name = f"gap-{slug(row)}"
    values = {"slice": start.relative(read, read["folder"]), "made": start.made_in(read), "pages": start.relative(read, read["folder"] / "pages"),
              "row": row, "stage": stage, "question": question.strip(), "files": ", ".join(f"`{each}`" for each in files) or "nothing in particular",
              "challenged": "", "next answer": next_answer(read),
              "criteria": ", ".join(f"`{each['name']}`" for each in kept.get("rows", []) if (each.get("from") or "the slice") == "the slice") or "none",
              "set": ", ".join(f"`{start.relative(read, path)}`" for path in sorted(read["planning"].glob("*_slices*.md"))) or "the set of slices",
              "draws": "; ".join(f"`{draw_command(read, script)}`" for stage_, script in DRAWS if stage_ in drawn_by(stage))}

    def unanswered(why):
        put_back(machine, inside)
        if stamped:
            register.stamp(kept, row, "gap answered", start.now(), step=step, stage=stage, question=question.strip(), says=UNANSWERED, why=why, plan=kept["plan"])
            register.save(read["register"], kept)
        return {"unanswered": why}

    if not command.strip():
        return unanswered("no planner's command is given (`KD_PLAN_COMMAND`): the build is not conducted")
    before = outside_plan(machine, inside)
    stood = answers_now(read)
    agreed = criteria_now(read) if stage == STACK else None
    held, why = one(read, machine, command, "planner", TEXT, values, name)
    changed = bool(machine.git("status", "--porcelain", "--", inside)[1].strip())
    wrong = why or checked(held, read, changed, kept)
    beyond = "" if wrong or held.get("says") == "later" else beyond_the_answer(read, stood, answers_now(read), changed_paths(machine, inside), held, stage)
    if beyond:                 # once more, to the planner, in plain words
        again, why = one(read, machine, command, "planner", TEXT, {**values, "challenged": (
            f"Add the answer and change nothing that stands: {beyond}. Put back what you changed beyond your answer, and write answer.json again.")},
            f"{name}-kept")
        changed = bool(machine.git("status", "--porcelain", "--", inside)[1].strip())
        wrong = why or checked(again, read, changed, kept) or beyond_the_answer(read, stood, answers_now(read), changed_paths(machine, inside), again, stage)
        held = again if not wrong else held
    if not wrong and outside_plan(machine, inside) != before:
        wrong = "it changed what is not the plan's"
    if not wrong and held.get("costly") is True and held["says"] not in ("the plan says", "later"):
        against, why = one(read, machine, command, "against", AGAINST, {**values, "where": held["where"], "answer": held["answer"]}, f"{name}-against")
        if against and str(against.get("against") or "").strip():
            settled, why = one(read, machine, command, "planner", TEXT, {**values, "challenged": (
                f"Your first answer, now in {held['where']}, was: {held['answer']}. Another planner argued against it: {against['against'].strip()} Settle it, "
                "once: keep your answer or change it in the plan, and write answer.json again.")}, f"{name}-settled")
            changed = bool(machine.git("status", "--porcelain", "--", inside)[1].strip())
            wrong = why or checked(settled, read, changed, kept)
            held = settled if not wrong else held
    if not wrong and held["says"] not in ("the plan says", "later"):
        refused = redrawn(read, machine, stage)
        unsettled = "" if refused else disagreeing(read, stage, agreed)
        if refused or unsettled:              # once more, to the planner, with what the plan's own draw said, or what a gap of the stack asks
            again, why = one(read, machine, command, "planner", TEXT, {**values, "challenged": (
                f"Your answer is now in the plan, and the plan's own draw refused your change: {refused} Put it right in the plan, draw again until each "
                "draw passes, and write answer.json again." if refused else f"Your answer is now in the plan, and {unsettled}. Settle it in the plan, "
                "draw again until each draw passes, and write answer.json again.")}, f"{name}-drawn")
            changed = bool(machine.git("status", "--porcelain", "--", inside)[1].strip())
            wrong = why or checked(again, read, changed, kept) or redrawn(read, machine, stage) or disagreeing(read, stage, agreed)
            held = again if not wrong else held
    if wrong:
        return unanswered(f"{UNANSWERED} with an answer that holds ({wrong})")
    if held["says"] == "later":
        held = {"says": "later", "slice": held["slice"].strip(), "why": held["why"].strip()}
        if stamped:            # a builder's gap; a finding of the end's is placed by the end, beside its own record
            place(read, row, question, held, "a builder's gap", step)
            register.stamp(kept, row, "gap answered", start.now(), step=step, stage=stage, question=question.strip(), plan=kept["plan"], **held)
            register.save(read["register"], kept)
        return held
    held = {key: held[key] for key in ("says", "where", "answer")} | {"costly": bool(held.get("costly"))} | (
        {"criterion": str(held["criterion"]).strip()} if held.get("criterion") else {})
    if held["says"] != "the plan says":
        path = read["folder"] / RECORD
        was = path.read_text(encoding="utf-8") if path.is_file() else ("# Gaps answered during the build\n\nEach gap a builder met, answered in the plan by its "
                                                                          "planner at once; one decided for the owner says so.\n")
        start.write(path, was.rstrip("\n") + "\n\n" + record_line(row, question, held, step))
        said = io.StringIO()
        # Mid-build, the plan's later stages are carried as drawn (above): the register is made again from it without asking them current, on a read
        # of the plan as it stands now (met in the owner's build on 0.1.27: made from the read taken before the answer, the register kept the plan's
        # old mark, and every `start.py set` after it refused).
        read = start.load(str(read["folder"]))
        rows_before = {row["name"] for row in kept.get("rows", [])}
        if start.make_again(read, machine, kept, said, checked=False) != 0:
            return unanswered(f"the register could not be made again from the plan: {said.getvalue().strip()[-300:]}")
        machine.git("add", "--", inside)
        code, made = machine.git("commit", "-q", "-m", f"{SUBJECT}{row}", "--", inside)
        if code != 0:
            return unanswered(f"its change could not be committed ({made.strip()[-200:]})")
        held["commit"] = machine.git("rev-parse", "HEAD")[1].strip()
        kept = register.load(read["register"])
        held["rows"] = [row["name"] for row in kept.get("rows", []) if row["name"] not in rows_before]     # the rows the answer adds: built by a step
    if stamped:              # a builder's gap, on its row; a finding of the end's is kept in the end's own record
        register.stamp(kept, row, "gap answered", start.now(), step=step, stage=stage, question=question.strip(), plan=kept["plan"], **held)
        register.save(read["register"], kept)
    return held


def counted(kept):
    """{"answered": N, "the plan says": M, "decided for the owner": K, "unanswered": U} of the gaps the planner was asked."""
    found = {"answered": 0, "the plan says": 0, "decided for the owner": 0, "later": 0, "unanswered": 0}
    for row in kept.get("rows", []):
        for each in row.get("stamps", []):
            if each.get("what") == "gap answered":
                found["unanswered" if each.get("says") == UNANSWERED else each.get("says", "answered")] += 1
    return found


def unanswered(kept):
    """[(the row, the stamp)] of each gap the planner did not answer."""
    return [(row["name"], each) for row in kept.get("rows", []) for each in row.get("stamps", []) if each.get("what") == "gap answered" and each.get("says") == UNANSWERED]


def main(arguments, out=None):
    """`python3 -I planner.py ask SLICE ROW STAGE QUESTION [FILE ...] --command COMMAND`: one gap asked of the planner by hand, inside the VM, as the
    end asks one of its findings (nothing stamped on the register): what it answered, as JSON. For trying the planner on a plan as it stands."""
    import sys as _sys
    out = out or _sys.stdout
    if len(arguments) < 5 or arguments[0] != "ask" or "--command" not in arguments or arguments.index("--command") == len(arguments) - 1:
        print(main.__doc__, file=out)
        return 2
    at = arguments.index("--command")
    command, words = arguments[at + 1], arguments[1:at] + arguments[at + 2:]
    read = start.load(words[0])
    machine = start.Machine(read["project"])
    if machine.where() != "inside":
        print(f"- REFUSED: {start.INSIDE_ONLY}", file=out)
        return 1
    kept = register.load(read["register"])
    machine.environ = {**machine.environ, "KD_REGISTER": str(read["register"])}
    with start.settings_given(machine, kept):
        said = ask(read, machine, kept, words[1], words[2], words[3], words[4:], "by hand", out, command, stamped=False)
    print(json.dumps(said, indent=1), file=out)
    return 0 if "unanswered" not in said else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
