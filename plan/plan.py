#!/usr/bin/env python3
"""The plan of a slice, as its owner is given it: the story, what is left open, and the text of its pull request.

Readiness has said the plan holds as a whole. This script gathers, from the drawings, what the plan still leaves
open (what readiness drew as known and left open, and what the design leans on and does not know), what the
owner decided on the way and what was chosen without asking, and draws them as the text of the plan's pull
request. It changes no document of an earlier stage.

What no script can tell is the session's, written in `NNN_owner-list.md` in the slice's folder and checked here:

    ## Story
    Who: <who is better off, as the slice and the requirements name them>
    Can: <what they can do once the slice is built, that they cannot do now>
    So that: <why it matters to them>
    From: slice "<its own words>"          the words the story is taken from, in quotes as written there: the slice,
                                           the requirements or the problem; a line each, at least one

    ## L2                                  a block each thing left open, under the name `next` gives it
    Left: <what happens if it stays as it is, in plain words: who meets it, and when>
    Harm: high | medium | low

Usage:
    python3 -I plan.py next SLICE     the things left open that have no block yet, and what does not hold as written
    python3 -I plan.py draw SLICE     refuse what does not hold as written; else write NNN_plan.md beside it
    python3 -I plan.py state SLICE    none | written N of M | drawn, N left open | stale

The pull request itself is opened by `open.sh`, beside this script, from the drawing. A user who wants no pull
request for the plan: the first line of the file is `Skipped at the user's word, DATE: "their words"`; the plan
is drawn all the same, with what was written, and goes with the build's pull request.

No model, no cost.
"""
import importlib.util
import pathlib
import re
import sys

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


readiness = _load("readiness", _HERE.parent / "readiness" / "readiness.py")
stack, design, answers, questions, screens = readiness.stack, readiness.design, readiness.answers, readiness.questions, readiness.screens

STORY = ("Who", "Can", "So that")
FIELD = re.compile(r"(Who|Can|So that|From|Left|Harm)\s*:\s*(.*)$")
SOURCES = ("slice", "requirements", "problem")
STAMP = "<!-- drawn from: %s; left: %d%s -->"
NO_PULL = "; no pull request"
MOST_WORDS = 45        # a story says who, what and why: longer than this it is a list of tasks
one = design.one


def find(folder):
    """The slice's own list and where its drawing goes, each a path or None."""
    folder = pathlib.Path(folder).resolve()
    written = sorted(folder.glob("[0-9]*_owner-list.md"))
    if not written:
        return None, None
    return written[-1], written[-1].with_name(written[-1].name.replace("_owner-list.md", "_plan.md"))


def read(text):
    """(the story: {field: [lines]}, the blocks as written: [{name, line, fields}])."""
    story, blocks, current, last = {}, [], None, None
    for number, line in enumerate(text.splitlines(), 1):
        head = re.match(r"## (L\d+)\b", line)
        if head:
            current = {"name": head.group(1), "line": number, "fields": {}}
            blocks.append(current)
            last = None
        elif re.match(r"## Story\b", line, re.I):
            current, last = story, None
        elif line.startswith("#"):
            current, last = None, None
        elif current is not None:
            field = FIELD.match(line)
            fields = current if current is story else current["fields"]
            if field:
                last = fields.setdefault(field.group(1), [])
                last.append(field.group(2).strip())
            elif line.strip() and last is not None and line[:1] in " \t":
                last[-1] = (last[-1] + " " + line.strip()).strip()
    return story, blocks


def listed(text, heading):
    """The lines of a list under one heading of a drawing, without their marks; none where it says `Nothing.`."""
    return [line.strip()[2:].strip() for line in under(text, heading) if line.strip().startswith(("- ", "* "))]


def text_of(path):
    return path.read_text(encoding="utf-8") if path is not None and path.is_file() else ""


def load(folder):
    folder = pathlib.Path(folder).resolve()
    read_ = readiness.load(folder)
    document, plan = find(folder)
    text = text_of(document)
    story, blocks = read(text)
    problem = sorted(folder.parent.glob("[0-9]*_problem.md"))
    named = {"slice": sorted(folder.glob("[0-9]*_slice.md")), "requirements": sorted(folder.parent.glob("[0-9]*_requirements.md")), "problem": problem}
    ready = text_of(read_["ready"])
    drawn = [read_["ready"], document]
    return {"folder": folder, "readiness": read_, "document": document, "plan": plan, "text": text, "story": story, "blocks": blocks,
            "ready": ready, "designed": text_of(read_["stacked"]["designed"]), "screened": text_of(read_["stacked"]["screened"]),
            "answered": text_of(read_["facts"]["answered"]), "stacked": text_of(read_["stacked"]["stacked"]),
            "sources": {"slice": read_["slice"]["slice"], "requirements": read_["requirements"], "problem": text_of(problem[-1]) if problem else ""},
            "named": {name: found[-1].name if found else "" for name, found in named.items()},
            "skipped": bool(answers.SKIPPED.search(text)),
            "mark": str(questions.cksum(b"".join(path.read_bytes() for path in drawn if path is not None and path.is_file())))}


def title(read_):
    """The slice's own title, as its document heads it."""
    head = re.search(r"^# (.+)$", read_["sources"]["slice"], re.M)
    return re.sub(r"\s+", " ", head.group(1)).strip() if head else read_["folder"].name


# What readiness draws as known that asks nothing of the owner: it is carried into the plan as a note, and no block is written for it.
NOTES = ("a pick nothing earlier speaks of", "on the machine and not installed by the install command")


def known(read_):
    return listed(read_["ready"], "Known and left open")


def left_open(read_):
    """[(its name, what is left open, as its stage drew it)]: what readiness drew as known and left open, then what the design leans on and does not know."""
    found = [line for line in known(read_) if not line.startswith(NOTES)]
    found += [f"leaned on by the design and not known: {line}" for line in listed(read_["designed"], "Leaned on and not known")]
    # What an answer already counts on and the stack has not picked: decided in kind, with no candidate read and no limit of the
    # problem held against one (the owner's own plan, 2026-12-03: a hosting service was chosen, none was ever compared against
    # the free limit, and the plan said nothing was left of it).
    found += [f"counted on by an answer and not picked: {line}" for line in listed(read_["stacked"], "Not picked") if re.search(r"\bA\d+\b", line)]
    return [(f"L{number}", line) for number, line in enumerate(found, 1)]


def notes(read_):
    return [line for line in known(read_) if line.startswith(NOTES)]


def harm(block):
    said = one(block, "Harm").lower().split()
    return said[0].strip(".,:;") if said else ""


def problems(read_):
    """(every reason the list cannot be drawn from as written, a line each; the things left open with no block)."""
    found, seen = [], set()
    story = read_["story"]
    for field in STORY:
        said = " ".join(story.get(field, [])).strip()
        if not said:
            found.append(f"`## Story` says `{field}:` ({'who is better off' if field == 'Who' else 'what they can do once the slice is built' if field == 'Can' else 'why it matters to them'}), "
                         "in a line of its own")
        elif len(said.split()) > MOST_WORDS:
            found.append(f"`{field}:` is {len(said.split())} words: a story says who, what and why in a sentence each ({MOST_WORDS} words at most); the criteria are drawn "
                         "below it by the command, and are not written again here")
    given = story.get("From", [])
    if not given:
        found.append("`## Story` gives the words it is taken from: `From: slice \"<its own words>\"` (or `requirements`, or `problem`), a line each, at least one; "
                     "a story is taken from what was agreed, not written anew")
    for line in given:
        source = line.strip("`* ").partition(" ")[0].lower().rstrip(":")
        quotes = readiness.quoted(line)
        if source not in SOURCES:
            found.append(f"`From:` begins with the document the words are in ({', '.join(SOURCES)}): '{line[:60]}'")
        elif not quotes:
            found.append(f"`From: {source}` gives its own words, in quotes (twelve letters or more)")
        else:
            for quote in quotes:
                if quote not in answers.plain(read_["sources"][source]):
                    found.append(f"\"{quote[:50]}\" is not in the {source} as written: quote its own words")
    wanted = dict(left_open(read_))
    for block in read_["blocks"]:
        name = block["name"]
        say = lambda text: found.append(f"{name} (line {block['line']}): {text}")   # noqa: E731
        if name in seen:
            say("this name is used twice: one block a thing left open")
        seen.add(name)
        if name not in wanted:
            say(f"nothing left open has that name ({', '.join(wanted) or 'nothing is left open'}): a block is headed by the name `next` gives")
            continue
        if not one(block, "Left"):
            say("`Left:` says what happens if it stays as it is, in plain words: who meets it, and when")
        elif answers.plain(one(block, "Left")) in answers.plain(wanted[name]):
            say("`Left:` says what happens if it stays as it is, not the thing again")
        if harm(block) not in answers.HARMS:
            say(f"`Harm:` is one of {', '.join(answers.HARMS)}")
    return found, [name for name in wanted if name not in seen]


def decided(read_):
    """What the owner decided on the way, a line each as its stage drew it, with the stage."""
    found = []
    for stage, text in (("answers", read_["answered"]), ("screens", read_["screened"]), ("stack", read_["stacked"])):
        found += [f"{stage}: {line}" for line in listed(text, "Decided by the owner")]
    for block in read_["readiness"]["designed"]["blocks"]:
        if one(block, "Decided") and block.get("letter") == "D":
            found.append(f"design: {block['name']}: {block['title']}: {one(block, 'Decided')}")
    return found


def under(text, heading):
    """The lines under one heading of a drawing."""
    return next((lines for name, lines in questions.sections(text).items() if name.strip().lower() == heading.lower()), [])


def records(read_):
    """The design's decisions that earn a record, by name and title."""
    return [line[4:].strip() for line in under(read_["designed"], "Decisions that earn a record") if line.startswith("### ")]


def picked(read_):
    """The picks of the stack as drawn: what each is for, and the pick."""
    return [f"{row[0]}: {row[1]}" for row in questions.rows(under(read_["stacked"], "Picked")) if len(row) > 1]


def criteria(read_):
    """(the slice's criteria as written, the criteria the answers add as drawn)."""
    own = re.findall(r"^\s*[-*] (\*\*[a-z0-9-]+ / \d+\*\*.*)$", read_["sources"]["slice"], re.M)
    return own, listed(read_["answered"], "Criteria")


SPLIT_AT = 40      # rows past which a plan is larger than one slice: the examples hold 6, the protocol's two real plans 126 and 160 (0.1.30)


def placed(answered):
    """{the slice that takes it: how many} of what the answers placed for later (`## Placed for later, by slice` of their drawing, 0.1.31)."""
    found = {}
    for line in under(answered or "", "Placed for later, by slice"):
        hit = re.match(r"^\s*[-*] (.+?): A\d+: ", line)
        if hit:
            found[hit.group(1)] = found.get(hit.group(1), 0) + 1
    return found


def minded(answered):
    """How many answers are kept in mind, from the answers' drawing (0.1.35); 0 for one drawn before. What a review once moved to core is not counted."""
    return len([line for line in under(answered or "", "Kept in mind") if re.match(r"^\s*[-*] .+?: A\d+: ", line)])


# Which document wins where two disagree, as the page every session that builds or mends is given says it (`shared/how-a-question-is-handled.md`):
# the plan says it, so that a builder finds it in the plan, with what is decided and what was chosen without asking.
WINS = ["## Which document wins", "",
        "Where two documents of this plan disagree, this order holds: a decision the owner made; a criterion; the approved screens, for what a person "
        "sees; the design; the stack.", "",
        "What the owner decided is not reopened by whoever builds it. What was chosen without asking may be overturned by the owner alone."]


def parts(read_):
    """The parts of the design (its `C` blocks), by name."""
    return [block["name"] for block in read_["readiness"]["designed"]["blocks"] if block.get("letter") == "C"]


def ground(read_):
    """What the build makes in the owner's accounts, as the stack drew it (`## Ground`), a line a service: none where the stack was drawn before it
    was asked (decision 162)."""
    lines = [line.strip() for line in under(read_["stacked"], "Ground") if line.strip()]
    held = stack.ground_of({stack.GROUND: lines}) if lines else None
    if held is None:
        return []
    if held["none"] is not None:
        return [f"- Nothing is made in an account of yours: {held['none'].rstrip('.')}."]
    said = []
    for each in held["services"]:
        guard = each["guard"] if not re.match(r"no guard\b", each["guard"], re.I) else each["guard"].replace("no guard:", "no guard, as", 1)
        up = {"before the merge": " The product goes up there before the merge, and the build tries it at its address.",
              "at the merge": " The product goes live there when the build's pull request is merged, and is tried at its address after."}.get(each["up"], "")
        said.append(f"- In your account at {each['title']}, made by the build once you say yes to it by name, all of it asked once: "
                    f"{' and '.join([', '.join(each['makes'][:-1]), each['makes'][-1]] if len(each['makes']) > 1 else each['makes'])}, each named {each['name']}; "
                    f"up to {each['costs'].rstrip('.')}; first, the guard: {guard.rstrip('.')}; all of it removed with `{each['remove']}`.{up}")
    return said


def drawing(read_):
    """The text of NNN_plan.md, which is the text of the plan's pull request, and the line said of it."""
    story, blocks = read_["story"], {block["name"]: block for block in read_["blocks"]}
    things = left_open(read_)
    rank = lambda thing: answers.HARMS.index(harm(blocks[thing[0]])) if thing[0] in blocks and harm(blocks[thing[0]]) in answers.HARMS else len(answers.HARMS)   # noqa: E731
    own, added = criteria(read_)
    skipped_readiness = read_["ready"].startswith("# Skipped")
    lines = [f"# Plan: {title(read_)}", "", STAMP % (read_["mark"], len(things), NO_PULL if read_["skipped"] else ""), ""]
    if read_["skipped"]:
        lines += [next(line for line in read_["text"].splitlines() if answers.SKIPPED.match(line)), "",
                  "No pull request is opened for this plan: it goes with the pull request of what is built from it.", ""]
    if skipped_readiness:
        lines += ["**Readiness was skipped at the user's word: nobody has read this plan as a whole.** What its script found is under what is left open.", ""]
    if all(story.get(field) for field in STORY):
        lines += [f"**{' '.join(story['Who']).rstrip(' .')}** can {' '.join(story['Can']).rstrip(' .')}, so that {' '.join(story['So that']).rstrip(' .')}.", ""]
    lines += ["This pull request is merged by the planning session once its checks have passed, and the build starts from it. What is left open below is taken "
              "as written; a word from the owner overturns any line of it, and the plan is changed at the stage whose it is.", ""]
    path = [line for line in under(read_["sources"]["slice"], "Thin path") if line.strip()]
    size = f"Size: {len(own)} criteria of the slice, {len(added)} rows the answers add, {len(parts(read_))} parts of the design."    # its true size (0.1.30)
    later = placed(read_["answered"])
    kept_in_mind = minded(read_["answered"])
    if "## Kept in mind" in (read_["answered"] or "") or kept_in_mind:        # and what is kept in mind (0.1.35)
        size += f" Kept in mind: {kept_in_mind}."
    if later:                    # and what the answers placed for a later slice, by slice (0.1.31)
        size += f" Placed for later: {sum(later.values())} (" + ", ".join(f"{where} {count}" for where, count in later.items()) + ")."
    lines += ["## What is built", "", *path, "", size, ""]
    # What must exist outside before a step of the build needs it (0.1.34): the owner sees it here, before merging, and not first at the build.
    setup = [f"- {line}" for line in listed(read_["stacked"], "Set up outside")] + ground(read_)
    if setup:
        lines += ["## Yours to set up before the build", "", *setup, ""]
    lines += [f"## Left open, by harm ({len(things)})", ""]
    # A real plan leaves twenty or more things open (the two read before the pilot: 23 and 26), most of them met and put right by whoever builds it:
    # those of low harm are one line of names, so that what the owner must read stays what could hurt someone.
    low = [name for name, _text in things if name in blocks and harm(blocks[name]) == "low"]
    for name, text in sorted(things, key=rank):
        block = blocks.get(name, {"fields": {}})
        if name in low:
            continue
        if harm(block) == "medium":   # what happens if it is left, and its name; the thing in its stage's own words is in the list
            lines.append(f"- **medium** ({name}): {one(block, 'Left')}")
        else:
            lines.append(f"- **{harm(block) or 'not said'}** ({name}): {text} If left: {one(block, 'Left') or 'not said'}")
    if low:
        lines.append(f"- **low** ({len(low)}): {', '.join(low)}: each with what happens if it is left, in `{read_['document'].name}`")
    lines += [] if things else ["Nothing."]
    chosen = listed(read_["answered"], "Chosen without asking; the owner can overturn any of these")
    picks = picked(read_)
    earned = records(read_)
    lines += ["", *WINS]
    lines += ["", "## Decided by the owner", "", *([f"- {line}" for line in decided(read_)] or ["Nothing."])]
    lines += ["", "## Chosen without asking; the owner can overturn any of these", "",
              f"- {len(chosen)} answers, each with what it rests on: `{read_['readiness']['facts']['answered'].name if read_['readiness']['facts']['answered'] else 'the answers'}`",
              *[f"- a decision of the design that earns a record: {each}" for each in earned],
              *[f"- a pick of the stack: {each}" for each in picks]]
    kept = [line for line in under(read_["screened"], "Not checked here") if line.strip()]
    if kept or notes(read_):
        lines += ["", "## For the build to know", "", *[f"- {line}" for line in notes(read_)], *kept]
    # The slice's own criteria in full; those the answers add (123 and 154 on the two real plans of the pilot) as a count, with the file that holds them.
    body = [f"## Criteria ({len(own) + len(added)})", "", *[f"- {line}" for line in own]]
    if added:
        body.append(f"- and {len(added)} from the answers, each under the criterion it belongs to: `{read_['readiness']['facts']['answered'].name}`")
    lines += ["", *body]
    high = sum(1 for name, _text in things if name in blocks and harm(blocks[name]) == "high")
    said = (f"the plan of {title(read_)}: {len(own) + len(added)} criteria; {len(things)} things left open, {high} of high harm and {len(low)} of low; {len(decided(read_))} decided by the owner; "
            f"{len(chosen)} answers, {len(earned)} decisions and {len(picks)} picks chosen without asking"
            + ("; no pull request, at the user's word" if read_["skipped"] else "; its pull request is opened from this drawing by the open command, never by hand")
            + (f"; it is larger than a slice is meant to be ({len(own) + len(added)} rows, over {SPLIT_AT}): propose once, to the owner, a split into a first "
               "slice and what follows; the choice is theirs" if len(own) + len(added) > SPLIT_AT else ""))
    return "\n".join(lines) + "\n", said


def waits(folder):
    """Why the plan cannot be gathered yet: readiness as its own command says it, where that is not drawn with nothing going back."""
    said = readiness.state(folder)
    return None if said == "drawn, 0 back" else said


def state(folder):
    read_ = load(folder)
    if read_["document"] is None:
        return "none"
    text = text_of(read_["plan"])
    match = re.search(r"<!-- drawn from: " + read_["mark"] + r"; left: (\d+)", text)
    first = waits(folder)
    if first and text:
        return f"stale: readiness comes first ({first})"
    if match:
        return f"drawn, {match.group(1)} left open"
    if text:
        return "stale: readiness, or the list, changed after it was drawn"
    wanted = [name for name, _text in left_open(read_)]
    return f"written {len([name for name in wanted if name in {block['name'] for block in read_['blocks']}])} of {len(wanted)}"


def keep(read_, text, said, out):
    # Drawn already, and nothing changed: it is not written again. Met in the pilot: told the plan was drawn, a session drew it again where the folder
    # could not be written, was told "not written", and rightly opened nothing.
    if text_of(read_["plan"]) == text:
        print(f"drawn: {read_['plan']}: as it stands: {said}", file=out)
        return 0
    try:
        read_["plan"].write_text(text, encoding="utf-8", newline="\n")
    except OSError as error:
        print(f"drawn, and not written ({read_['plan']}: {error.strerror}): {said}. Say so; do not write it by hand, and open no pull request.", file=out)
        return 0
    print(f"drawn: {read_['plan']}: {said}", file=out)
    return 0


def main(arguments, out=sys.stdout):
    if len(arguments) < 2 or arguments[0] not in ("next", "draw", "state"):
        print(__doc__, file=out)
        return 2
    command, folder = arguments[0], arguments[1]
    if questions.absent(folder):
        print(questions.absent(folder), file=out)
        return 1
    if command == "state":
        print(state(folder), file=out)
        return 0
    first = waits(folder)
    if first:
        print(f"The plan is not given to its owner before readiness has drawn it with nothing going back. First: readiness: {first}", file=out)
        return 1
    read_ = load(folder)
    if command == "next":
        found, left = problems(read_)
        things = left_open(read_)
        print(f"Readiness is drawn with nothing going back. The plan of {title(read_)}.", file=out)
        if read_["ready"].startswith("# Skipped"):
            print("Readiness was skipped at the user's word: the plan was not read as a whole, and the pull request says so first.", file=out)
        if not all(read_["story"].get(field) for field in STORY) or not read_["story"].get("From"):
            print("\nThe story is not written yet. It is taken from these, quoted, and from no other:", file=out)
            for name in SOURCES:
                if read_["sources"][name]:
                    print(f"- {name}: {read_['named'][name]}", file=out)
        own, added = criteria(read_)
        print(f"\n{len(own) + len(added)} criteria are drawn into the plan by the command, as written: none is written again, widened or narrowed here.", file=out)
        print(f"\n{len(things) - len(left)} of {len(things)} things the plan leaves open say what happens if they are left; {len(left)} are left.", file=out)
        for name, text in things:
            if name in left:
                print(f"- {name}: {text}", file=out)
        if found:
            print("\nNot holding in the list as written:\n" + "\n".join(found), file=out)
        return 0
    if read_["document"] is None:
        print("no list yet: write NNN_owner-list.md in the slice's folder, NNN the next number there", file=out)
        return 1
    found, left = problems(read_) if not read_["skipped"] else ([], [])
    if left:
        found.append(f"{len(left)} things left open do not say what happens if they are left ({', '.join(left)}): `next` lists them")
    if found:
        print("\n".join(found), file=out)
        return 1
    text, said = drawing(read_)
    return keep(read_, text, said, out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
