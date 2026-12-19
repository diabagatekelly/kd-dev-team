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
SAYS = ("the plan says", "answered", "decided for the owner")
MINUTES = 10                          # a planner's ceiling, and its money's in proportion to a reader's
UNANSWERED = "unanswered: the planner did not return"
SUBJECT = "The plan answers a gap: "          # each answer's commit
MODEL = sessions.MODELS["cut"]        # the planning stages' model, as the cut's


def ceiling():
    named = next((cost for word, cost in sessions.READER_COST.items() if word in MODEL.lower()), sessions.READER_COST_ELSE)
    return round(named * MINUTES / sessions.READER_MINUTES, 2)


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
    environ = {**machine.environ, "KD_SESSION": name, "KD_KIND": kind, "KD_MODEL": MODEL, "KD_MAX_COST": f"{ceiling():g}", "KD_MAX_MINUTES": f"{MINUTES:g}",
               "KD_OUT": out.resolve().as_posix(), "BASH_DEFAULT_TIMEOUT_MS": str(sessions.SHELL_WAIT_DEFAULT), "BASH_MAX_TIMEOUT_MS": str(sessions.SHELL_WAIT_DEFAULT)}
    environ.pop(COMMAND, None)
    code, _seconds = run_session(command, read["project"], environ, folder, MINUTES, given)
    path = out / ("answer.json" if kind == "planner" else "against.json")
    try:
        held = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None, "it ended " + ("at its ceiling" if code is None else f"with {code}") + f" and wrote no {path.name} that is JSON"
    return (held if isinstance(held, dict) else None), ("" if isinstance(held, dict) else f"{path.name} is no object")


def checked(held, read, changed):
    """Why the planner's answer does not hold, or ''."""
    if held is None:
        return "no answer"
    if held.get("says") not in SAYS:
        return f"\"says\" is {held.get('says')!r}, and it is one of {', '.join(SAYS)}"
    if not str(held.get("answer") or "").strip() or not re.fullmatch(r"[^:]+:\d+", str(held.get("where") or "").strip()):
        return "an answer is given in words, and where it is as DOCUMENT:LINE"
    document = read["project"] / str(held["where"]).rsplit(":", 1)[0]
    if not document.is_file():
        document = read["planning"] / str(held["where"]).rsplit(":", 1)[0]
    if not document.is_file():
        return f"{held['where']} names no document of the plan"
    if held["says"] == "the plan says" and changed:
        return "the plan says it, and the plan was changed all the same"
    if held["says"] != "the plan says" and not changed:
        return "an answer was given, and no document of the plan holds it"
    return ""


def record_line(row, question, held, step):
    return (f"## {row}, step {step}\n\nThe question: {question.strip()}\n\nThe answer ({held['says']}, {held['where']}): {held['answer'].strip()}\n")


def ask(read, machine, kept, row, stage, question, files, step, out, command=None, stamped=True):
    """The gap answered in the plan: {"says", "where", "answer", "costly", "commit"} as recorded, or {"unanswered": why}. The register is made again where
    the plan changed, and saved; the caller reads it again."""
    command = command or machine.environ.get(COMMAND, "")
    inside = start.relative(read, read["planning"]) + "/"
    name = f"gap-{slug(row)}"
    values = {"slice": start.relative(read, read["folder"]), "made": start.made_in(read), "pages": start.relative(read, read["folder"] / "pages"),
              "row": row, "stage": stage, "question": question.strip(), "files": ", ".join(f"`{each}`" for each in files) or "nothing in particular",
              "challenged": ""}

    def unanswered(why):
        put_back(machine, inside)
        if stamped:
            register.stamp(kept, row, "gap answered", start.now(), step=step, stage=stage, question=question.strip(), says=UNANSWERED, why=why, plan=kept["plan"])
            register.save(read["register"], kept)
        return {"unanswered": why}

    if not command.strip():
        return unanswered("no planner's command is given (`KD_PLAN_COMMAND`): the build is not conducted")
    before = outside_plan(machine, inside)
    held, why = one(read, machine, command, "planner", TEXT, values, name)
    changed = bool(machine.git("status", "--porcelain", "--", inside)[1].strip())
    wrong = why or checked(held, read, changed)
    if not wrong and outside_plan(machine, inside) != before:
        wrong = "it changed what is not the plan's"
    if not wrong and held.get("costly") is True and held["says"] != "the plan says":
        against, why = one(read, machine, command, "against", AGAINST, {**values, "where": held["where"], "answer": held["answer"]}, f"{name}-against")
        if against and str(against.get("against") or "").strip():
            settled, why = one(read, machine, command, "planner", TEXT, {**values, "challenged": (
                f"Your first answer, now in {held['where']}, was: {held['answer']}. Another planner argued against it: {against['against'].strip()} Settle it, "
                "once: keep your answer or change it in the plan, and write answer.json again.")}, f"{name}-settled")
            changed = bool(machine.git("status", "--porcelain", "--", inside)[1].strip())
            wrong = why or checked(settled, read, changed)
            held = settled if not wrong else held
    if wrong:
        return unanswered(f"{UNANSWERED} with an answer that holds ({wrong})")
    held = {key: held[key] for key in ("says", "where", "answer")} | {"costly": bool(held.get("costly"))}
    if held["says"] != "the plan says":
        path = read["folder"] / RECORD
        was = path.read_text(encoding="utf-8") if path.is_file() else ("# Gaps answered during the build\n\nEach gap a builder met, answered in the plan by its "
                                                                          "planner at once; one decided for the owner says so.\n")
        start.write(path, was.rstrip("\n") + "\n\n" + record_line(row, question, held, step))
        said = io.StringIO()
        answer_, ready = start.check_ready(read, machine)
        if answer_ == start.NO or start.make_again(read, machine, kept, said) != 0:
            return unanswered(f"the plan's own checks refused the change: {ready if answer_ == start.NO else said.getvalue().strip()[-300:]}")
        machine.git("add", "--", inside)
        code, made = machine.git("commit", "-q", "-m", f"{SUBJECT}{row}", "--", inside)
        if code != 0:
            return unanswered(f"its change could not be committed ({made.strip()[-200:]})")
        held["commit"] = machine.git("rev-parse", "HEAD")[1].strip()
        kept = register.load(read["register"])
    if stamped:              # a builder's gap, on its row; a finding of the end's is kept in the end's own record
        register.stamp(kept, row, "gap answered", start.now(), step=step, stage=stage, question=question.strip(), plan=kept["plan"], **held)
        register.save(read["register"], kept)
    return held


def counted(kept):
    """{"answered": N, "the plan says": M, "decided for the owner": K, "unanswered": U} of the gaps the planner was asked."""
    found = {"answered": 0, "the plan says": 0, "decided for the owner": 0, "unanswered": 0}
    for row in kept.get("rows", []):
        for each in row.get("stamps", []):
            if each.get("what") == "gap answered":
                found["unanswered" if each.get("says") == UNANSWERED else each.get("says", "answered")] += 1
    return found


def unanswered(kept):
    """[(the row, the stamp)] of each gap the planner did not answer."""
    return [(row["name"], each) for row in kept.get("rows", []) for each in row.get("stamps", []) if each.get("what") == "gap answered" and each.get("says") == UNANSWERED]
