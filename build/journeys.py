#!/usr/bin/env python3
"""The journeys of a slice: drawn from its screens' states, marked in the journey tool's files, and read back from what the tool recorded.

A journey is one test of the journey tool (Playwright) that goes through the screens as a person does, from a state with no way in to one with no
way out, each row a person sees there one named step: `test.step('A44: her renewal is shown', ...)` in Node, `context.tracing.group("A44: ...")`
in another binding. Where the stack picks the journeys (`For: journeys`), the start draws them, the builder's journeys step writes them, and the
end runs each once and keeps its video, its trace and a still frame of each row.

    flows(states, rows)          the journeys drawn from the states of `.kd/shown-words.json` (each state's `leaves`, by what and to which state)
                                 and the register's rows that a state shows: the fewest paths, greedily, each from a state no other leads to,
                                 each at most MOST states and ending where no way out leads on by a way not taken yet (a state may be passed
                                 twice, a way never), until every state a row names is on one.
                                 {"J1": {"states": ["S1", "S2"], "rows": {"S2": ["A44", ...]}}}: each state a row names is given to the first
                                 journey that passes it, and its rows are that journey's steps
    drawn(states, rows)          the text of `.kd/journeys.json`, which the start draws into every commit beside the shown words, never by hand:
                                 {"drawn": "...", "journeys": {...as flows...}}
    step_marks(text, names)      [(the row, the step's title)] a journey file names as steps, read as text in any binding; a title built at run
                                 time (a template, `${...}`, an f-string, a concatenation) is read by its literal opening, which names its row
    read_trace(path)             what a trace (`trace.zip`) holds that the build reads: its steps or groups, each with its title, start and end,
                                 and its screencast frames, each with its time and the picture's name in the zip; and when its context began
    step_of(trace, row)          the row's step in a trace: the last whose title opens with the row's name and a colon, whatever follows (or is
                                 the very name given), so that a title the source builds at run time is found as the trace holds it expanded
    frame_of(trace, row)         the picture of the last frame at or before the end of the row's step, as the trace holds it, or else the first after (JPEG)
    moment(trace, row)           seconds from the context's start to the end of that step, rounded: about where the video shows it
    recorded(folder)             ([each video], [each trace]) the journey tool wrote under a folder, by path

How a trace is read, and what is not known. A trace is a zip of lines of JSON (`*.trace`) and of the pictures they name (`resources/SHA1`). Each
action and each test step is a `before` event (its `callId`, `startTime`, and its `title` or `apiName`, or for a group of another binding its
`params.name`) and an `after` event (its `endTime`); an older form keeps both in one `action` event's `metadata`. A `screencast-frame` event names
its picture (`sha1`, a file under `resources/`; or, as newer versions write it, `file`, its own path in the zip, `screencast/page@...jpeg`: met in
a real build, 2026-12-21, whose step 0 stopped on a trace it could have read) and its `timestamp`, on the same clock. That form is Playwright's own and not a published contract: it is read here as it is
documented and seen, and step 0 proves it on the stack's own version (`start.py step0`, the trivial journey's step found and its frame read)
before any journey is written. A version that writes it otherwise is refused there with a plain sentence for the owner, never at the slice's end.

No tool is needed for a frame: each is a JPEG the trace holds already, taken out with Python's own `zipfile`. The video (`.webm`) is written by the
journey tool itself, with the ffmpeg it downloads beside its browser (`playwright install`); nothing here reads or cuts it.

No model, no cost.
"""
import json
import pathlib
import re
import zipfile

MOST = 12                   # states on one journey at most
PATHS_AT_MOST = 5000        # paths looked at from one state, so that a large graph is drawn in bounded time
DRAWN_NOTE = "drawn from the screens' states and the register's rows, by the build's script, at the start and before every commit: never written by hand"
# A step's or group's title, as its literal text: a template (`A3: ${said}`), an f-string or C#'s `$"..."` read as written, a concatenation by its first
# literal (`"A3: " + said`). Met in a real build, 2026-12-21: `test.step(`A3: ${said}`, ...)` was read as that text and looked for whole in the trace,
# which holds it expanded, and its row had no frame at the end; a row's step is found by its name and a colon alone (`step_of`).
MARK = re.compile(r"""\.(?:step|[gG]roup(?:Async)?)\s*\(\s*(?:name\s*=\s*)?(?:[fF]|\$@?|@\$)?(["'`])((?:\\.|(?!\1).)*)\1""")


def ways_out(states):
    """{a state: [each state a way out of it leads to, in order, once]}."""
    return {state: list(dict.fromkeys(leave.get("to") for leave in (held.get("leaves") or []) if leave.get("to") in states and leave.get("to") != state))
            for state, held in states.items()}


def shown_at(states, rows):
    """{a state: [the rows that name it as shown]}, in the states' order."""
    held = {}
    for row in rows:
        for each in row.get("shown") or []:
            if each.get("state") in states:
                held.setdefault(each["state"], []).append(row["name"])
    return {state: list(dict.fromkeys(held[state])) for state in states if state in held}


def paths_from(first, out):
    """Every path from `first` that ends where no way out leads on by a way it has not taken yet, or at MOST states; at most PATHS_AT_MOST. A
    state may be passed again (she goes back to the list and on to another state), a way out of it never twice."""
    found, stack = [], [[first]]
    while stack and len(found) < PATHS_AT_MOST:
        path = stack.pop()
        taken = set(zip(path, path[1:]))
        onward = [state for state in out.get(path[-1], []) if (path[-1], state) not in taken]
        if not onward or len(path) >= MOST:
            found.append(path)
            continue
        stack.extend(path + [state] for state in reversed(onward))
    return found


def flows(states, rows):
    """The journeys drawn: {"J1": {"states": [...], "rows": {state: [rows]}}}, the fewest paths, greedily, until every state a row names is on one."""
    out, wanted = ways_out(states), shown_at(states, rows)
    entered = {state for each in out.values() for state in each}
    starts = [state for state in states if state not in entered] or list(states)[:1]
    left, journeys = set(wanted), {}
    candidates = [path for state in starts for path in paths_from(state, out)]
    while left:
        best = max(candidates, key=lambda path: (len(left & set(path)), -len(path)), default=None)
        if best is None or not left & set(best):
            # a state no start reaches (a screen of its own entered by a link, whose ways lead back to it): its paths are looked at from the first
            # state, in the screens' order, that reaches one left
            first = next(state for state in states if any(left & set(path) for path in paths_from(state, out)))
            candidates = paths_from(first, out)
            continue
        given = {state: wanted[state] for state in best if state in left}
        journeys[f"J{len(journeys) + 1}"] = {"states": best, "rows": given}
        left -= set(given)
    return journeys


def drawn(states, rows):
    """The text of `.kd/journeys.json`: the journeys flows draws, with a line that says how it is made."""
    return json.dumps({"drawn": DRAWN_NOTE, "journeys": flows(states, rows)}, indent=2, ensure_ascii=False) + "\n"


def rows_of(journeys):
    """{a row: the journey that shows it} of a journeys.json's journeys."""
    return {row: name for name, held in journeys.items() for names in held.get("rows", {}).values() for row in names}


def step_marks(text, names):
    """[(the row, the step's title)] of each step or group a journey file names whose title opens with a row's name and a colon. Read as text."""
    found = []
    for match in MARK.finditer(text):
        title = match.group(2)
        row = next((name for name in sorted(names, key=len, reverse=True) if title.startswith(name + ":")), None)
        if row is not None:
            found.append((row, title))
    return found


def _events(archive):
    for name in sorted(archive.namelist()):
        if not name.endswith(".trace"):
            continue
        for line in archive.read(name).decode("utf-8", "replace").splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if isinstance(event, dict):
                yield event


def _title(event):
    params = event.get("params") if isinstance(event.get("params"), dict) else {}
    group = "group" in str(event.get("method", "")).lower() or "group" in str(event.get("apiName", "")).lower()
    return event.get("title") or (params.get("name") if group else "") or event.get("apiName") or ""


def read_trace(path):
    """{"steps": [{"title", "start", "end"}], "frames": [{"at", "picture"}], "began": a time, "path": ...} of a trace; ValueError where the file is
    no zip of a trace. Times are the trace's own, in milliseconds."""
    try:
        archive = zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as error:
        raise ValueError(f"{pathlib.Path(path).name} is not a trace the journey tool wrote ({error})") from None
    with archive:
        began, opened, steps, frames = [], {}, [], []
        for event in _events(archive):
            kind = event.get("type")
            if kind == "context-options" and isinstance(event.get("monotonicTime"), (int, float)):
                began.append(event["monotonicTime"])
            elif kind == "before" and event.get("callId"):
                opened[event["callId"]] = {"title": _title(event), "start": event.get("startTime")}
            elif kind == "after" and event.get("callId") in opened:
                step = opened.pop(event["callId"])
                steps.append({**step, "end": event.get("endTime")})
            elif kind == "action" and isinstance(event.get("metadata"), dict):
                held = event["metadata"]
                steps.append({"title": _title(held), "start": held.get("startTime"), "end": held.get("endTime")})
            elif kind == "screencast-frame" and isinstance(event.get("file"), str) and event["file"]:
                frames.append({"at": event.get("timestamp"), "picture": event["file"]})
            elif kind == "screencast-frame" and event.get("sha1"):
                frames.append({"at": event.get("timestamp"), "picture": f"resources/{event['sha1']}"})
        held = set(archive.namelist())
        frames = [each for each in frames if isinstance(each["at"], (int, float)) and each["picture"] in held]
        steps = [each for each in steps if each["title"] and isinstance(each["end"], (int, float))]
        starts = [each["start"] for each in steps if isinstance(each["start"], (int, float))]
    return {"path": str(path), "steps": steps, "frames": sorted(frames, key=lambda each: each["at"]),
            "began": min(began) if began else min(starts + [each["at"] for each in frames], default=0)}


def names_row(title, row):
    """Whether a step's title is a row's: it opens with the row's name and a colon, whatever follows; or it is the very name given."""
    return title == row or title.startswith(row + ":")


def step_of(trace, row):
    """The row's step: the last whose title opens with the row's name and a colon (or is the very name given), or None. The source's title is not
    looked for whole: one built at run time is held expanded in the trace."""
    return next((each for each in reversed(trace["steps"]) if names_row(each["title"], row)), None)


def frame_of(trace, row):
    """The JPEG of the last frame at or before the end of the row's step, as the trace holds it, or where there is none the first frame after it (met
    in two real builds, 2026-12-22: a short step's only frame came just after its end, and step 0 stopped on the race); None where there is none."""
    step = step_of(trace, row)
    if step is None:
        return None
    before = [each for each in trace["frames"] if each["at"] <= step["end"]]
    after = [each for each in trace["frames"] if each["at"] > step["end"]]
    chosen = before[-1] if before else min(after, key=lambda each: each["at"], default=None)
    if chosen is None:
        return None
    with zipfile.ZipFile(trace["path"]) as archive:
        return archive.read(chosen["picture"])


def moment(trace, row):
    """Seconds from the context's start to the end of the row's step, rounded; None where there is no such step."""
    step = step_of(trace, row)
    return None if step is None else max(0, round((step["end"] - trace["began"]) / 1000))


def is_jpeg(data):
    return bool(data) and data[:3] == b"\xff\xd8\xff"


def recorded(folder):
    """([each video], [each trace]) the journey tool wrote under a folder, by path, in order."""
    folder = pathlib.Path(folder)
    if not folder.is_dir():
        return [], []
    files = sorted(path for path in folder.rglob("*") if path.is_file())
    return [path for path in files if path.suffix == ".webm"], [path for path in files if path.name.endswith(".zip") and "trace" in path.name]


def at_clock(seconds):
    """Seconds as a video's clock shows them: 0:42, 1:05."""
    return f"{int(seconds) // 60}:{int(seconds) % 60:02d}"
