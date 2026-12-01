#!/usr/bin/env python3
"""What an audit record holds: for each kept conversation, when it ran, on which model, how much
was asked and done, which of the plugin's scripts were run, and what it cost where that is known.

Read from the conversations themselves, by script: nothing is written by a session to be
believed afterwards. A line that cannot be read is counted, not guessed at.

Usage: python3 -I audit_read.py FOLDER     every *.jsonl under FOLDER, a session a block
"""
import collections
import json
import pathlib
import re
import sys

# A script of the plugin as a session runs it: its folder, its name and its first word.
SCRIPT = re.compile(r"(?:startup|plan|research|questions|answers|openfacts|designing|screens|stack|readiness)"
                    r"/(\w+\.(?:sh|py))\\?\"?\s+([a-z][\w-]*)")


def read(path):
    """One conversation's facts. Each of the model's messages is counted once, however many lines carry it."""
    facts = {"file": path.name, "session": "", "first": "", "last": "", "prompts": 0, "unread": 0, "cost": None,
             "models": collections.Counter(), "tools": collections.Counter(), "scripts": collections.Counter(),
             "tokens": collections.Counter()}
    seen = set()
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except ValueError:
            facts["unread"] += 1
            continue
        if not isinstance(entry, dict):
            facts["unread"] += 1
            continue
        facts["session"] = facts["session"] or str(entry.get("sessionId") or entry.get("session_id") or "")
        stamp = entry.get("timestamp")
        if isinstance(stamp, str):
            facts["first"] = facts["first"] or stamp
            facts["last"] = stamp
        for key in ("totalCostUSD", "total_cost_usd"):
            if isinstance(entry.get(key), (int, float)):
                facts["cost"] = entry[key]
        message = entry.get("message") if isinstance(entry.get("message"), dict) else {}
        content = message.get("content")
        if entry.get("type") == "user" and not entry.get("isSidechain"):
            # What a person typed, not what a tool answered.
            if isinstance(content, str) or (isinstance(content, list) and not any(
                    isinstance(block, dict) and block.get("type") == "tool_result" for block in content)):
                facts["prompts"] += 1
        if entry.get("type") != "assistant":
            continue
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict) or block.get("type") != "tool_use" or block.get("id") in seen:
                continue
            seen.add(block.get("id"))
            facts["tools"][str(block.get("name"))] += 1
            if block.get("name") == "Bash":
                given = json.dumps(block.get("input", {}))
                for script, word in SCRIPT.findall(given):
                    facts["scripts"][f"{script} {word}"] += 1
        identity = message.get("id")
        usage = message.get("usage")
        if isinstance(usage, dict) and identity not in seen:
            seen.add(identity)
            facts["models"][str(message.get("model"))] += 1
            facts["tokens"]["in"] += sum(usage.get(key) or 0 for key in
                                         ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
            facts["tokens"]["out"] += usage.get("output_tokens") or 0
    return facts


def most(counter, limit=8):
    return ", ".join(f"{name} {count}" for name, count in counter.most_common(limit)) or "none"


def drawn(facts):
    lines = [f"{facts['file']}",
             f"  from {facts['first'] or 'no time recorded'} to {facts['last'] or 'no time recorded'}",
             f"  asked {facts['prompts']} times; the model answered {sum(facts['models'].values())} times"
             f" ({most(facts['models'])})",
             f"  tools: {most(facts['tools'])}",
             f"  the plugin's scripts: {most(facts['scripts'], 12)}",
             f"  tokens: {facts['tokens']['in']} read, {facts['tokens']['out']} written"
             + (f"; cost recorded: ${facts['cost']:.2f}" if facts["cost"] is not None else "; no cost recorded")]
    if facts["unread"]:
        lines.append(f"  {facts['unread']} lines could not be read")
    return "\n".join(lines)


def main(folder):
    folder = pathlib.Path(folder)
    if not folder.is_dir():
        print(f"- REFUSED: there is no folder {folder}")
        return 3
    # A session's own conversations; what it handed to others sits in folders beside them and is counted with none.
    files = sorted(path for path in folder.rglob("*.jsonl") if "subagents" not in path.parts)
    if not files:
        print(f"no conversation is kept under {folder}")
        return 0
    every = sorted((read(path) for path in files), key=lambda facts: (facts["first"], facts["file"]))
    print(f"{len(every)} conversations under {folder}")
    for facts in every:
        print(drawn(facts))
    known = [facts["cost"] for facts in every if facts["cost"] is not None]
    print(f"in all: asked {sum(facts['prompts'] for facts in every)} times; "
          f"{sum(facts['tokens']['in'] for facts in every)} tokens read, "
          f"{sum(facts['tokens']['out'] for facts in every)} written"
          + (f"; cost recorded in {len(known)} of {len(every)}: ${sum(known):.2f}" if known else "; no cost recorded"))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
