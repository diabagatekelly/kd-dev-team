#!/usr/bin/env python3
"""A log to learn from, kept as the plugin is used: read later by whoever improves the plugin, and shown to the owner by no stage.

    learn.py event                       a hook: reads the hook's JSON on its input, keeps one event, prints nothing, always exits 0
    learn.py note KIND "WHAT" "WHY"      a session's note: in-the-way (a script or a rule of the plugin got in the way: what it cost)
                                         or missing (something the owner or the work needed that the plugin does not offer)
    learn.py digest PROJECT [--slice S]  one page of what the run since the last digest of it met; prints its path, or nothing
    learn.py list [--since DATE] [--all] every digest of every project, newest first, with its first lines; the ones not yet seen
    learn.py seen PATH...                marks digests as gone through

Kept in the plugin's data folder, never in the project: `<data>/learned/<the project's key>/events.jsonl`, one JSON line an event, and
`digests/` beside it. Only in a project the plugin is at work in: one whose planning folder is remembered, or a build's worktree. No
environment variable is kept, and what a command printed or the owner wrote is cut short with any line that reads as a key dropped.
"""
import datetime
import json
import os
import pathlib
import re
import shlex
import sys
import zlib

ROOT = pathlib.Path(os.environ.get("CLAUDE_PLUGIN_ROOT") or pathlib.Path(__file__).resolve().parent.parent)
NOTES = ("in-the-way", "missing")
BUILD_NOTES = ("in-the-way", "missed", "disagreed", "not-built")
LINES, PRINTED, TOLD, COMMAND = 8, 600, 300, 200      # lines and characters kept of what a failing script printed; of a message; of a command
# What reads as a key, as the build's own look for a secret had it (`KEY_SHAPES`, which the stack's ground and the build's ground file refuse too),
# and here besides a long run of letters and figures, which a cloud's own names and paths can be.
KEY_SHAPES = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY|\b(AKIA|ASIA)[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{20,}|github_pat_|\b[sr]k_live_|\bxox[abprs]-"
                        r"|\bsk-(ant-)?[A-Za-z0-9_-]{20,}|\beyJ[A-Za-z0-9_-]{10,}\.|(?i:passw(or)?d|secret|token|api[_-]?key|private[_-]?key)\w*[\"']?\s*[:=]")
KEY = re.compile(KEY_SHAPES.pattern + r"|(?=[A-Za-z0-9+/_=-]*[0-9])(?=[A-Za-z0-9+/_=-]*[g-zG-Z])[A-Za-z0-9+/_=-]{32,}")
SLICE = re.compile(r"slice-\d{3}")
NONE = "(before any stage)"


def utc_now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def clean(text, most):
    """Text kept: its lines that read as no key, cut to `most` characters."""
    return "\n".join(line for line in str(text or "").splitlines() if not KEY.search(line)).strip()[:most]


# --- where things are kept -------------------------------------------------------------------------------------------------------------

def data_folder(environ):
    """Where this plugin keeps its data, as its other scripts find it (`startup/allow.py` data_folder)."""
    home = pathlib.Path(environ.get("HOME") or environ.get("USERPROFILE") or os.path.expanduser("~"))
    given = environ.get("CLAUDE_PLUGIN_DATA") or ""
    own = re.sub(rb"[^A-Za-z0-9]", b"-", pathlib.Path(__file__).resolve().parent.parent.as_posix().encode("utf-8")).decode("ascii")
    for kept in (home / ".kd-dev-team" / "data-folders" / own, home / ".kd-dev-team" / "data-folder"):
        if given:
            break
        try:
            given = kept.read_text(encoding="utf-8").strip()
        except (OSError, UnicodeDecodeError):
            given = ""
    return pathlib.Path(given) if given else home / ".kd-dev-team"


def folder_of(data, project):
    """A project's own folder in the log: keyed by its full path as a build's folder is (`allow.build_folder`), its name first."""
    project = pathlib.Path(project).resolve()
    name = re.sub(r"[^A-Za-z0-9]+", "-", project.name).strip("-") or "project"
    return pathlib.Path(data) / "learned" / f"{name}-{zlib.crc32(project.as_posix().encode('utf-8')):08x}"


def place_of(cwd):
    """(the project's root, the build's worktree or None) for a folder: a linked worktree's `.git` is a file naming the project's own."""
    folder = pathlib.Path(cwd).resolve()
    for above in [folder, *folder.parents][:40]:
        mark = above / ".git"
        if mark.is_dir():
            return above, None
        if mark.is_file():
            try:
                named = mark.read_text(encoding="utf-8").strip()
            except (OSError, UnicodeDecodeError):
                named = ""
            kept = pathlib.Path(named[len("gitdir:"):].strip()) if named.startswith("gitdir:") else None
            if kept is not None and kept.parent.name == "worktrees" and kept.parent.parent.name == ".git":
                return kept.parent.parent.parent.resolve(), above
            return above, None
    return folder, None


def at_work(cwd, environ):
    """(the project's root, "plan" or "build", the worktree) where the plugin is at work here, else None."""
    root, tree = place_of(cwd)
    if tree is not None and (tree / "building").is_dir():
        return root, "build", tree
    home = pathlib.Path(environ.get("HOME") or os.path.expanduser("~"))
    spelled = {root.as_posix(), str(root)}
    for store in (data_folder(environ) / "planning-folders", home / ".kd-dev-team" / "planning-folders"):
        try:
            if any(line.split("\t", 1)[0] in spelled for line in store.read_text(encoding="utf-8").splitlines()):
                return root, "plan", None
        except (OSError, UnicodeDecodeError):
            continue
    return None


def keep(given, event, environ, now, cwd=None):
    """One event appended where its project keeps them; nothing where the plugin is not at work there."""
    where = cwd or given.get("cwd")
    found = at_work(where, environ) if where else None
    if found is None:
        return False
    root, where, tree = found
    folder = folder_of(data_folder(environ), root)
    folder.mkdir(parents=True, exist_ok=True)
    if not (folder / "project.json").is_file():
        (folder / "project.json").write_text(json.dumps({"project": root.as_posix()}) + "\n", encoding="utf-8")
    common = {"at": now(), "session": str(given.get("session_id") or ""), "where": where, **({"tree": tree.as_posix()} if tree else {}),
              **({"agent": str(given["agent_id"])} if given.get("agent_id") else {})}
    lines = []
    session = re.sub(r"[^A-Za-z0-9_-]", "", common["session"])[:80]
    if session and given.get("transcript_path") and not (folder / "sessions" / session).exists():
        (folder / "sessions").mkdir(exist_ok=True)
        (folder / "sessions" / session).write_text("", encoding="utf-8")
        lines.append({**common, "kind": "session", "transcript": str(given["transcript_path"])})
    lines.append({**common, **event})
    with open(folder / "events.jsonl", "a", encoding="utf-8", newline="\n") as kept:
        kept.write("".join(json.dumps(each, ensure_ascii=False) + "\n" for each in lines))
    return True


# --- the hook --------------------------------------------------------------------------------------------------------------------------

def plugin_name():
    try:
        return json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["name"]
    except (OSError, ValueError, KeyError, TypeError):
        return "kd-dev-team"


def script_run(command):
    """{script, verb, slice} of the first script of this plugin a command runs by its full path, or None."""
    try:
        words = shlex.split(command)
    except ValueError:
        words = command.split()
    roots = {ROOT.as_posix(), ROOT.resolve().as_posix()}
    for at, word in enumerate(words):
        path = word.replace("\\", "/")
        inside = next((path[len(root) + 1:] for root in roots if path.startswith(root + "/")), None)
        if inside and inside.endswith((".py", ".sh")) and inside != "learn/learn.py":
            rest = words[at + 1:]
            verb = rest[0] if rest and re.fullmatch(r"[a-z][a-z-]*", rest[0]) else ""
            named = SLICE.search(" ".join(rest))
            return {"script": inside, "verb": verb, "slice": named.group(0) if named else ""}
    return None


def event_of(given):
    """The event a hook's input is, or None."""
    name, tool, asked = given.get("hook_event_name"), given.get("tool_name"), given.get("tool_input") or {}
    if name == "SessionStart":
        return {"kind": "start", "source": str(given.get("source") or "")}
    if name == "PreCompact":
        return {"kind": "compact", "trigger": str(given.get("trigger") or "")}
    if name == "Stop":
        return {"kind": "stop"}
    if name == "UserPromptSubmit":
        prompt = str(given.get("prompt") or "")
        typed = re.match(rf"/{re.escape(plugin_name())}:([\w-]+)", prompt)
        said = {"kind": "said", "length": len(prompt), "text": clean(" ".join(prompt.split()), TOLD)}
        return [said, {"kind": "skill", "name": typed.group(1)}] if typed else said
    if name not in ("PostToolUse", "PostToolUseFailure") or not isinstance(asked, dict):
        return None
    if tool == "Skill":
        prefix, _, skill = str(asked.get("skill") or "").partition(":")
        return {"kind": "skill", "name": skill} if skill and prefix == plugin_name() else None
    run = script_run(str(asked.get("command") or "")) if tool == "Bash" else None
    if run is None:
        return None
    if name == "PostToolUse":
        run["code"] = 0
    else:
        error = str(given.get("error") or "")
        code = re.match(r"Exit code (\d+)", error)
        run["code"] = int(code.group(1)) if code else None
        run["said"] = clean("\n".join(error.splitlines()[1 if code else 0:][:LINES]), PRINTED)
    if isinstance(given.get("duration_ms"), (int, float)):
        run["ms"] = int(given["duration_ms"])
    if asked.get("run_in_background"):
        run["background"] = True
    return {"kind": "ran", **run}


def hooked(text, environ, now):
    given = json.loads(text)
    found = event_of(given) if isinstance(given, dict) else None
    for each in found if isinstance(found, list) else [found] if found else []:
        keep(given, each, environ, now)


def refused(given, reason, environ, now=utc_now):
    """A refusal by the plugin's own hook (`startup/allow.py`), kept with its reason; never raises."""
    try:
        asked = given.get("tool_input") or {}
        keep(given, {"kind": "refused", "tool": str(given.get("tool_name") or ""), "reason": clean(reason, COMMAND),
                     "command": clean(asked.get("command") or asked.get("file_path") or "", COMMAND)}, environ, now)
    except Exception:   # noqa: BLE001  a hook never breaks the session
        pass


# --- the digest ------------------------------------------------------------------------------------------------------------------------

def when(at):
    return datetime.datetime.strptime(at[:19], "%Y-%m-%dT%H:%M:%S")


def shown(at):
    return at[:16].replace("T", " ")


def minutes(seconds):
    return round(seconds / 60)


def alike(line):
    """A refusal's first line with what changes from one to the next made alike: quoted text, then figures."""
    line = re.sub(r"`[^`]*`|\"[^\"]*\"|'[^']*'", lambda quoted: quoted.group(0)[0] + "…" + quoted.group(0)[0], line)
    return re.sub(r"\d+", "N", line).strip()[:160]


def read_lines(path, problems):
    try:
        found = []
        for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
            try:
                found.append(json.loads(line)) if line.strip() else None
            except ValueError:
                problems.append(f"a line of {pathlib.Path(path).name}")
        return [each for each in found if isinstance(each, dict)]
    except (OSError, UnicodeDecodeError):
        return None


def stages_of(events):
    """{id of an event: the stage it fell in}, and for each owner's message whether it opened a stage (a stage loaded after it, before the next)."""
    stage_at, opened, by_session = {}, {}, {}
    for each in events:
        by_session.setdefault(each.get("session", ""), []).append(each)
    for run in by_session.values():
        stage, waiting = NONE, None
        for each in run:
            if each["kind"] == "skill":
                stage = each["name"]
                if waiting is not None:
                    opened[id(waiting)] = stage
                waiting = None
            elif each["kind"] == "ran" and stage == NONE:
                stage = each["script"].split("/")[0]
            if each["kind"] == "said":
                waiting = each
            stage_at[id(each)] = stage
    return stage_at, opened, by_session


def time_by_stage(by_session, stage_at):
    table = {}
    for run in by_session.values():
        for before, after in zip(run, run[1:]):
            gap = (when(after["at"]) - when(before["at"])).total_seconds()
            row = table.setdefault(stage_at[id(before)], [0, 0])
            row[1 if before["kind"] == "stop" or after["kind"] in ("said", "start") else 0] += gap
    return table


def refusals(events):
    """[(times, longest run, passed after it, by, first line)] most first."""
    groups, run, last = {}, {}, {}
    for each in events:
        if each["kind"] == "refused":
            key = ("the plugin's hook", alike(each.get("reason", "").splitlines()[0] if each.get("reason") else ""))
            groups.setdefault(key, [0, 0, False])[0] += 1
            run[key] = run.get(key, 0) + 1 if last.get("hook") == key else 1
            last["hook"] = key
            groups[key][1] = max(groups[key][1], run[key])
        if each["kind"] != "ran" or each.get("background") or each.get("code") is None:
            continue
        by = f"{each['script']} {each.get('verb', '')}".strip()
        if each["code"] == 0:
            if last.get(by):
                groups[last[by]][2] = True
            last[by] = None
            continue
        first = next((line for line in each.get("said", "").splitlines() if line.strip()), f"exit {each['code']}")
        key = (by, alike(first))
        groups.setdefault(key, [0, 0, False])[0] += 1
        run[key] = run.get(key, 0) + 1 if last.get(by) == key else 1
        last[by] = key
        groups[key][1] = max(groups[key][1], run[key])
    return sorted(((times, longest, passed, by, line) for (by, line), (times, longest, passed) in groups.items()), key=lambda row: -row[0])


def transcript_compactions(path, problems):
    """[(at, trigger, tokens before)] of a session's transcript, as Claude Code writes it (`compact_boundary` records)."""
    try:
        found = []
        with open(path, encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if "compact_boundary" not in line:
                    continue
                try:
                    record = json.loads(line)
                except ValueError:
                    continue
                if record.get("subtype") == "compact_boundary" and record.get("timestamp"):
                    meta = record.get("compactMetadata") or {}
                    found.append((record["timestamp"][:19] + "Z", str(meta.get("trigger") or ""), meta.get("preTokens")))
        return found
    except OSError:
        problems.append("transcript")
        return []


def build_records(events, project, slice_):
    """The build's records of the slice, where a worktree of it is: `building/SLICE` in each worktree (`build/machinery.py` BUILDING)."""
    trees = {pathlib.Path(each["tree"]) for each in events if each.get("tree")}
    if slice_:
        trees |= set(project.parent.joinpath(f"{project.name}-builds").glob(f"{slice_}*"))
    return [records for tree in sorted(trees) for records in sorted((tree / "building").glob(slice_ or "slice-*")) if records.is_dir()]


def digest_text(project, folder, events, older, slice_, kind, problems):
    stage_at, opened, by_session = stages_of(events)
    began = {}
    for each in older + events:
        began.setdefault(each.get("session", ""), each["at"])
    version = "unknown"
    try:
        version = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    except (OSError, ValueError, KeyError, TypeError):
        pass
    sessions = [name for name in by_session if name]
    out = [f"# {slice_ or 'all slices'}, {kind}: {shown(events[0]['at'])} to {shown(events[-1]['at'])}", "",
           f"Plugin {version}; project {folder.name} ({project.as_posix()}); slice {slice_ or 'none named'}; {kind}; "
           f"{len(sessions)} session{'s' if len(sessions) != 1 else ''}; {len(events)} events, {shown(events[0]['at'])} to {shown(events[-1]['at'])}.", ""]
    out += ["## Time by stage", "", "Minutes. Waiting: from the end of a turn, or up to a message of the owner or a session's start.", "",
            "| stage | working | waiting |", "|---|---|---|"]
    out += [f"| {stage} | {minutes(work)} | {minutes(wait)} |" for stage, (work, wait) in time_by_stage(by_session, stage_at).items()]
    rows = refusals(events)
    out += ["", "## Refused", ""] + (["| times | longest run | by | first line |", "|---|---|---|---|"]
                                     + [f"| {times} | {longest}{', then passed' if passed else ''} | {by} | {line} |" for times, longest, passed, by, line in rows[:12]]
                                     if rows else ["None."])
    out += ["", "## Notes", ""]
    noted = [f"- {each['note']}: {each['what']}" + (f" ({each['why']})" if each.get("why") else "") for each in events if each["kind"] == "note"]
    records = build_records(events, project, slice_)
    if kind == "build" and not records:
        problems.append("the build's records")
    for kept in records:
        noted += [f"- build, {each.get('kind')}: {each.get('what', '')}" + (f" ({each['why']})" if each.get("why") else "")
                  for each in read_lines(kept / "notes.jsonl", problems) or [] if each.get("kind") in BUILD_NOTES]
        try:
            found = json.loads((kept / "gates.json").read_text(encoding="utf-8")).get("found") or {}
            noted += [f"- gate {name}: caught {each.get('caught')}" + (f" ({each['why']})" if each.get("why") else "")
                      for name, each in found.items() if each.get("caught") is not True]
        except (OSError, ValueError, AttributeError):
            pass
        findings = read_lines(kept / "read" / "findings.jsonl", problems)
        if findings:
            grave = [each for each in findings if each.get("grave")]
            noted.append(f"- the readers' findings: {len(grave)} grave, {len(findings) - len(grave)} other")
            noted += [f"  - {'[' + str(each['reader']) + '] ' if each.get('reader') else ''}{each.get('place', '')}: {str(each.get('meets', ''))[:160]}"
                      for each in grave[:8]]
        # A smoke test that failed at the live address (decision 162): `smoke` reports and ends 0, so no run of it reads as failed.
        noted += [f"- the smoke test failed at {each.get('address', '')}, of {str(each.get('commit', ''))[:7]}: {str(each.get('line', ''))[:160]}"
                  for each in read_lines(kept / "smoke.jsonl", problems) or [] if each.get("passed") is False]
    out += noted or ["None."]
    out += ["", "## Context", ""]
    compactions = [[each["at"], each.get("trigger", ""), None, stage_at[id(each)], each.get("session", "")] for each in events if each["kind"] == "compact"]
    for each in older + events:
        if each["kind"] != "session" or each.get("session") not in by_session:
            continue
        if not pathlib.Path(each.get("transcript", "")).is_file():
            problems.append("transcript")
            continue
        for at, trigger, tokens in transcript_compactions(each["transcript"], problems):
            if not events[0]["at"] <= at <= events[-1]["at"]:
                continue
            kept = next((seen for seen in compactions if seen[4] == each["session"] and abs((when(seen[0]) - when(at)).total_seconds()) < 180), None)
            if kept:
                kept[2] = tokens
            else:
                stage = next((stage_at[id(other)] for other in reversed(by_session[each["session"]]) if other["at"] <= at), NONE)
                compactions.append([at, trigger, tokens, stage, each["session"], "transcript"])
    out += [f"- {shown(at)}, {trigger}, in {stage}, {minutes((when(at) - when(began.get(session, at))).total_seconds())} minutes into the session"
            + (f", {tokens} tokens before" if tokens else "") + (" (from the transcript)" if len(rest) else "")
            for at, trigger, tokens, stage, session, *rest in sorted(compactions)] or ["No compaction."]
    out += ["", "## What the owner said after the first of each stage", ""]
    firsts, later = set(), []
    for each in events:
        if each["kind"] == "said":
            stage = opened.get(id(each), stage_at[id(each)])
            if stage not in firsts:
                firsts.add(stage)
                continue
            later.append(f"- {shown(each['at'])}, {stage}: {each.get('text', '')[:200]}")
    out += later or ["Nothing more."]
    red = [each for kept in records for each in read_lines(kept / "watched.jsonl", problems) or [] if each.get("result") != "green"]
    if red:
        out += ["", "## Red on the code host", ""]
        out += [f"- {str(each.get('head', ''))[:7]}, {each.get('result')}" + (f", round {each['round']}" if each.get("round") else "") + ": "
                + ", ".join(f"{check.get('name')} {check.get('bucket')}" for check in each.get("checks") or [] if check.get("bucket") not in ("pass", "skipping"))
                for each in red]
    unread = sorted(set(problems))
    count = problems.count("transcript")
    said = [f"the transcript of {count} session{'s' if count != 1 else ''}" if name == "transcript" else name for name in unread]
    out += ["", f"Could not read: {'; '.join(said)}." if said else "Everything recorded was read."]
    return "\n".join(out) + "\n"


def digest(project_given, slice_, environ, out, now):
    data = data_folder(environ)
    project = pathlib.Path(project_given).resolve()
    folder = folder_of(data, project)
    if not project.exists() and (data / "learned" / project_given).is_dir():
        folder = data / "learned" / project_given
    events, problems = read_lines(folder / "events.jsonl", []) or [], []
    try:
        project = pathlib.Path(json.loads((folder / "project.json").read_text(encoding="utf-8"))["project"])
    except (OSError, ValueError, KeyError):
        pass
    events = [each for each in events if isinstance(each.get("at"), str) and each.get("kind")]
    last = max((at for at, each in enumerate(events) if each["kind"] == "digest" and (not slice_ or each.get("slice") == slice_)), default=-1)
    older = events[:last + 1]
    window = [each for each in events[last + 1:] if each["kind"] != "digest" and (not slice_ or each.get("slice", "") in ("", slice_))]
    if not window:
        return 0
    slice_ = slice_ or next((each["slice"] for each in reversed(window) if each.get("slice")), "")
    kind = "build" if any(each.get("where") == "build" for each in window) else "plan"
    text = digest_text(project, folder, window, older, slice_, kind, problems)
    name = f"{window[-1]['at'][:10]}-{slice_ or 'all'}-{kind}"
    path, number = folder / "digests" / f"{name}.md", 1
    while path.exists():
        number += 1
        path = folder / "digests" / f"{name}-{number}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    with open(folder / "events.jsonl", "a", encoding="utf-8", newline="\n") as kept:
        kept.write(json.dumps({"at": now(), "kind": "digest", "slice": slice_, "path": path.as_posix()}) + "\n")
    print(path.as_posix(), file=out)
    return 0


def quietly(project, slice_, environ=None):
    """The digest of a run, for a script that ends one (`plan/open.sh`, `build.py deliver`): never fails it and prints nothing."""
    try:
        import io
        digest(project, slice_, os.environ if environ is None else environ, io.StringIO(), utc_now)
    except Exception:   # noqa: BLE001
        pass


# --- going through them ----------------------------------------------------------------------------------------------------------------

def listed(environ, since, every, out):
    learned = data_folder(environ) / "learned"
    seen = set(read_seen(learned))
    paths = sorted(learned.glob("*/digests/*.md"), key=lambda path: (path.name[:10], path.stat().st_mtime), reverse=True)
    for path in paths:
        if (since and path.name[:10] < since) or (path.as_posix() in seen and not every):
            continue
        lines = [line for line in path.read_text(encoding="utf-8").splitlines()[1:] if line.strip()][:3]
        print(path.as_posix() + "".join(f"\n  {line}" for line in lines), file=out)
    return 0


def read_seen(learned):
    try:
        return json.loads((learned / "seen.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []


def mark_seen(environ, paths, out):
    learned = data_folder(environ) / "learned"
    learned.mkdir(parents=True, exist_ok=True)
    seen = sorted(set(read_seen(learned)) | {pathlib.Path(path).resolve().as_posix() for path in paths})
    (learned / "seen.json").write_text(json.dumps(seen, indent=1) + "\n", encoding="utf-8")
    print(f"{len(paths)} marked as gone through.", file=out)
    return 0


def main(arguments, given=None, environ=None, out=sys.stdout, cwd=None, now=utc_now):
    environ = os.environ if environ is None else environ
    verb, rest = (arguments[0], arguments[1:]) if arguments else ("", [])
    if verb == "event":
        try:
            hooked(sys.stdin.read() if given is None else given, environ, now)
        except Exception:   # noqa: BLE001  a hook never breaks the session
            pass
        return 0
    if verb == "note" and len(rest) in (2, 3):
        if rest[0] not in NOTES or not rest[1].strip():
            print(f"A note is of one of these kinds, and says what: {', '.join(NOTES)}.", file=out)
            return 2
        kept = keep({}, {"kind": "note", "note": rest[0], "what": clean(rest[1], TOLD), "why": clean(rest[2] if len(rest) == 3 else "", TOLD)},
                    environ, now, cwd=cwd or os.getcwd())
        print("Kept, for whoever improves the plugin." if kept else "Not kept: this folder is no project the plugin is at work in.", file=out)
        return 0 if kept else 1
    if verb == "digest" and rest and (len(rest) == 1 or (len(rest) == 3 and rest[1] == "--slice")):
        try:
            return digest(rest[0], rest[2] if len(rest) == 3 else "", environ, out, now)
        except Exception as error:   # noqa: BLE001  never fails its caller
            print(f"No digest: {error}", file=sys.stderr)
            return 0
    since = rest[rest.index("--since") + 1] if "--since" in rest and rest.index("--since") + 1 < len(rest) else ""
    if verb == "list" and len(rest) == ("--all" in rest) + (2 if since else 0):
        return listed(environ, since, "--all" in rest, out)
    if verb == "seen" and rest:
        return mark_seen(environ, rest, out)
    print(__doc__, file=out)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
