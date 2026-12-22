#!/usr/bin/env python3
"""The answers to a slice's questions: what is still to settle, and the drawing once all are.

A session writes `NNN_answers.md` in the slice's folder: one block an answer, and an answer
settles as many of the drawn questions as it truly answers.

    ## A1: <a short title>
    Kind: fact | chosen | owner | test | not here | look up | later
    Says: <what holds, what is chosen, what is to decide, what is not known, or why it does not arise>
    Rests on: <fact: the document and its line, fact or criterion; chosen: the reason>
    Settles: <ids of questions.md, separated by commas; `L.entry.*` is every thing of that entry>
    Under: <the slice's item a criterion belongs to, or `new: a-name`>
    Weight: core | in mind                            (an answer that arises in the slice: not `later`, not `not here`)
    Because: on the path | cannot be undone           (core: which test it passes, and how)
    Serves: <the criterion of the slice it is needed for, `item / n`>   (an answer with a criterion, and a test)
    Slice: <the slice of the set that takes it, or `a new slice`>   (later)
    Usable without it: <what the person does meanwhile>         (later)
    Criterion: Given ..., when ..., then ...          (none, one or several)
    Options: <one> | <another>                        (owner)
    Recommended: <one of them, and why>               (owner)
    If left: <what happens while it is not decided>   (owner)
    Harm: high | medium | low                         (owner, test)
    Decided: <the choice> (the user, DATE: "their words")   (owner, once they have said)
    Test: <what would be run, against what>           (test)

Usage:
    python3 -I answers.py next SLICE [HOW-MANY]   the questions no answer settles yet, in the drawing's order
    python3 -I answers.py lookups SLICE           the answers that wait for research: what each needs to know
    python3 -I answers.py review SLICE            hand every answer not core to a second session, which argues each into core if it can;
                                                  its verdicts are kept beside the answers (NNN_reviewed.md)
    python3 -I answers.py draw SLICE              refuse what does not hold; else write NNN_answered.md beside it
    python3 -I answers.py state SLICE             none | written N of M | drawn | stale

A `look up` answer says what must be known of a thing the slice is committed to before its
questions can be settled (decision 54): research looks them up together, and each then becomes a
fact, a choice or a test. Nothing is drawn while one is left. An answer that speaks of such a
thing rests on a fact of its research document and on that document's own words, in quotes.

A user who says to skip the stage: the file is one line, `Skipped at the user's word, DATE: "their
words"`, and the drawing says that nothing is answered.

No model, no cost.
"""
import importlib.util
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

_spec = importlib.util.spec_from_file_location("questions", pathlib.Path(__file__).resolve().parent.parent / "questions" / "questions.py")
questions = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(questions)

KINDS = ("fact", "chosen", "owner", "test", "not here", "look up", "later")
HARMS = ("high", "medium", "low")
NEEDS = {"fact": ("Says", "Rests on"), "chosen": ("Says", "Rests on"), "owner": ("Says", "Options", "Recommended", "If left", "Harm"),
         "test": ("Says", "Test", "Harm"), "not here": ("Says",), "look up": ("Says",), "later": ("Says", "Slice", "Usable without it")}
FIELDS = ("Kind", "Says", "Rests on", "Settles", "Under", "Weight", "Because", "Serves", "Slice", "Usable without it", "Criterion", "Options", "Recommended", "If left", "Harm",
          "Test", "Decided", "Gap")
# The owner's word for 0.1.31 ("for a slice, the facts and requirements we need at that time"; met on their real plan: 6 criteria, 91 answers, 56 rows
# before the build began): what would carry a criterion or a test names the criterion of the slice it serves, and the rest is placed for a later slice.
# A drawing made under that rule says so; answers drawn before it are drawn again as they were.
SERVING = "<!-- each criterion and each test serves a criterion of the slice -->"
# The owner's design for 0.1.35 (met on their real plan: 75, 86 and 95 criteria in three runs, whatever the count of questions): an answer that
# arises in the slice is core where it is on a criterion's path or cannot be undone, and carries the criteria; else it is kept in mind, answered
# with no criterion. A second session argues every answer not core into core if it can (`review`). A drawing made under that rule says so.
WEIGHING = "<!-- only core answers carry criteria; the rest are kept in mind, each reviewed -->"
WEIGHTS = ("core", "in mind")
BECAUSE = ("on the path", "cannot be undone")
WEIGHED = ("fact", "chosen", "test", "owner")            # the kinds that arise in the slice and are weighed; `look up` is weighed once it is looked up
SKIPPED = re.compile(r"^skipped at the user's word", re.I | re.M)
STAMP = "<!-- drawn from: %s -->"
# A wait, a retry or a giving up with no number is a criterion nobody can check (kad's `numbers-on-waits`).
WAITS = re.compile(r"\b(retr(y|ies|ied)|waits?|waiting|times? out|timeout|polls?|gives? up|tries again|again after|too long|eventually|soon|promptly|quickly)\b", re.I)
UNBOUNDED = "unbounded, owner approved"


def find(folder):
    """The slice's drawn questions, its answers and where the drawing goes, each a path or None."""
    folder = pathlib.Path(folder).resolve()   # asked from inside the slice's folder as `.`, its planning folder is still its parent
    drawn = sorted(folder.glob("[0-9]*_questions/questions.md"))
    answers = sorted(folder.glob("[0-9]*_answers.md"))
    answered = answers[-1].with_name(answers[-1].name.replace("_answers.md", "_answered.md")) if answers else None
    return (drawn[-1] if drawn else None), (answers[-1] if answers else None), answered


def asked(text):
    """{id: the question's words} for every line of a drawing, in its order."""
    return dict(re.findall(r"^- ([A-Z]\.[^\s:]+): (.*)$", text, re.M))


def read(text):
    """The answers as written: [{name, title, line, fields {name: [values]}, stray [lines]}]."""
    found, current, last = [], None, None
    for number, line in enumerate(text.splitlines(), 1):
        head = re.match(r"## (A\d+)\s*:?\s*(.*)$", line)
        if head:
            current = {"name": head.group(1), "title": head.group(2).strip(), "line": number, "fields": {}, "stray": []}
            found.append(current)
            last = None
            continue
        if current is None or line.startswith("#"):
            current = None if line.startswith("#") else current
            continue
        field = re.match(r"(" + "|".join(FIELDS) + r")\s*:\s*(.*)$", line)
        if field:
            last = current["fields"].setdefault(field.group(1), [])
            last.append(field.group(2).strip())
        elif line.strip() and last is not None and line[:1] in " \t":
            last[-1] = (last[-1] + " " + line.strip()).strip()   # a value carried on to the next line
        elif line.strip():
            current["stray"].append(f"line {number}")
    return found


def one(answer, field):
    return " ".join(answer["fields"].get(field, [])).strip()


def settles(answer, ids):
    """(the ids an answer settles, the ones it names that the drawing does not have)."""
    took, unknown = [], []
    for name in filter(None, (each.strip().strip("`") for each in re.split(r"[,;]", one(answer, "Settles")))):
        if name.endswith(".*"):
            under = [each for each in ids if each.startswith(name[:-1])]
            took += under
            if not under:
                unknown.append(name)
        elif name in ids:
            took.append(name)
        else:
            unknown.append(name)
    return took, unknown


def plain(text):
    """Words as they compare: one case, one kind of quote mark, one space."""
    for curly, straight in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u2013", "-"), ("\u2014", "-"), ("\u00a0", " ")):
        text = text.replace(curly, straight)
    return re.sub(r"\s+", " ", text).lower()


def said_by(slice_read):
    """{research document's stem: its words and those of the pages kept for the slice, as they compare}."""
    pages = " ".join(path.read_text(encoding="utf-8", errors="replace") for path in sorted(slice_read["folder"].glob("pages/*.txt")))
    return {name[:-3].lower(): plain(text + " " + pages) for name, text in slice_read["research"].items()}


def sources(slice_read):
    """What a fact may rest on: a criterion, a research document, a document of the planning folder."""
    names = set(questions.criteria(slice_read["slice"])) | {name[:-3] for name in slice_read["research"]}
    names |= {name for name in slice_read["research"]}
    folder = pathlib.Path(slice_read["folder"]).resolve()
    for path in [*folder.glob("*.md"), *folder.parent.glob("*.md"), *folder.glob("[0-9]*_questions/*.md")]:
        names |= {path.name, re.sub(r"^\d+_", "", path.name)}
    return names


def weight(answer):
    """`core`, `in mind`, or '' where the answer names none."""
    said = one(answer, "Weight").lower()
    return next((each for each in WEIGHTS if said.startswith(each)), "")


def problems(answers, ids, slice_read, serving=False, weighing=False):
    """Every reason the answers cannot be drawn from, a line each; none when they hold. `serving`: the rule of 0.1.31 holds (`SERVING`);
    `weighing`: that of 0.1.35 (`WEIGHING`)."""
    found, seen, taken = [], set(), {}
    own = questions.criteria(slice_read["slice"])
    items = {name.split(" / ")[0] for name in own}
    known = sources(slice_read)
    # What the slice is committed to and has a research document for: an answer that speaks of one
    # rests on a fact that document holds (met on the real plans: one answer in five did not).
    facts = {name[:-3].lower(): set(re.findall(r"^- ([FOS]\d+)\b", text, re.M)) for name, text in slice_read["research"].items()}
    outside = {questions.slug(name): name for name in questions.committed(slice_read["approach"]) if questions.slug(name) in facts}
    words = said_by(slice_read)
    cut = cut_out(slice_read["slice"])
    for answer in answers:
        name, kind = answer["name"], one(answer, "Kind").lower()
        say = lambda words: found.append(f"{name} (line {answer['line']}): {words}")   # noqa: E731
        if name in seen:
            say("this name is used twice")
        seen.add(name)
        if answer["stray"]:
            say(f"words that belong to no field ({', '.join(answer['stray'])}): a value goes on after its field's name, or indented under it")
        if kind not in KINDS:
            say(f"Kind is one of {', '.join(KINDS)}; it says '{one(answer, 'Kind')}'")
            continue
        for field in NEEDS[kind]:
            if not one(answer, field):
                say(f"a {kind} answer says its `{field}`")
        took, unknown = settles(answer, ids)
        # An answer the plan's planner gave a gap a builder met (`Gap: ROW`): it answers no question the drawing asked, and rests on the gap itself,
        # the builder's question, as its ground (met in the 0.1.27 smoke run: such an answer could pass no honest way). Every other rule holds for it.
        gap = one(answer, "Gap")
        if gap and not re.search(r"\bgap\b", one(answer, "Rests on"), re.I):
            say(f"a gap's answer rests on the gap it answers: `Rests on: the gap {gap} met during the build`")
        if unknown:
            say(f"settles what the drawing does not ask: {', '.join(unknown)}")
        if not took and not gap:
            say("settles no question: every answer names the questions it settles")
        for each in took:
            if each in taken and taken[each] != name:
                say(f"{each} is already settled by {taken[each]}: one answer a question")
            taken.setdefault(each, name)
        if kind == "fact" and one(answer, "Rests on") and not any(source.lower() in one(answer, "Rests on").lower() for source in known):
            say("a fact rests on a document of the slice, by its name: a criterion (`item / n`), a research document, a planning document")
        # A research fact is named with its document: "provider F6" names none (met in the three runs).
        stems = {name[:-3].lower() for name in slice_read["research"]}
        for word in re.findall(r"([A-Za-z][\w.-]*),? (?:fact )?[FOS]\d+\b", one(answer, "Rests on")) if kind == "fact" and stems else []:
            if re.sub(r"\.md$", "", word).lower() not in stems | {"and", "or", "to", "through", "with", "also", "see", "fact", "facts"}:
                say(f"'{word}' is no research document of the slice ({', '.join(sorted(stems))}): a research fact is named with its document")
        if kind in ("fact", "chosen"):
            rests, speaks = one(answer, "Rests on"), " ".join([one(answer, "Says"), *answer["fields"].get("Criterion", [])])
            cited = {(stem.lower().removesuffix(".md"), mark) for stem, marks in re.findall(r"([A-Za-z][\w.-]*),? (?:fact )?((?:[FOS]\d+(?:,? (?:and |or )?)?)+)", rests)
                     for mark in re.findall(r"[FOS]\d+", marks)}
            for stem, mark in sorted(cited):
                if stem in facts and mark not in facts[stem]:
                    say(f"{stem} has no {mark}: a research fact is named as its document has it")
                elif stem in facts and mark.startswith("O"):
                    say(f"{stem} {mark} is an open point of the research: what rests on it is a `test`, or is chosen so as to hold either way")
            for stem, thing in ({} if gap else outside).items():
                if re.search(r"\b" + re.escape(thing) + r"\b", speaks, re.I) and not any(doc == stem and mark[0] in "FS" for doc, mark in cited):
                    say(f"it speaks of {thing} and rests on no fact of {stem}.md (`{stem} F1`): name the fact, or make it a `look up`")
                elif re.search(r"\b" + re.escape(thing) + r"\b", speaks, re.I):
                    # Quote marks are taken in pairs: the words between one quotation's end and the next one's start are not a quotation.
                    quoted = [each for each in re.findall(r'"([^"]*)"', plain(rests)) if len(each) >= 12]
                    if not quoted:
                        say(f"it speaks of {thing}: `Rests on` gives the words of {stem}.md it rests on, in quotes (twelve letters or more)")
                    for each in quoted:
                        if each.strip(" .,;") not in words[stem]:
                            say(f"\"{each[:50]}\" is not in {stem}.md or a page kept for the slice: quote its own words, or make it a `look up`")
        owed = [each for each in took if each in ("W.target", "W.obligations")]
        if owed and kind not in ("fact", "owner"):
            say(f"{', '.join(owed)}: a target and an obligation are what the documents say (`fact`) or the owner's (`owner`), never chosen for them")
        if kind in ("owner", "test") and one(answer, "Harm") and one(answer, "Harm").lower().split()[0].strip(".,:;") not in HARMS:
            say(f"Harm is one of {', '.join(HARMS)}")
        if kind == "owner" and one(answer, "Options") and len([each for each in one(answer, "Options").split("|") if each.strip()]) < 2:
            say("a decision for the owner has at least two options, separated by `|`: with one, it is chosen and recorded")
        written = answer["fields"].get("Criterion", [])
        serves = one(answer, "Serves").strip("`* ")
        if weighing:
            if kind in ("later", "not here") and one(answer, "Weight"):
                say(f"a {kind} answer has no weight: it is not in this slice")
            elif kind in WEIGHED and not weight(answer):
                say(f"a {kind} answer that arises in the slice is `Weight: core` or `Weight: in mind`")
            elif weight(answer) == "core" and not any(plain(one(answer, "Because")).startswith(each) for each in BECAUSE):
                say("a core answer says which test it passes: `Because: on the path` or `Because: cannot be undone`, and how")
            elif weight(answer) == "in mind":
                if written:
                    say("a criterion is written of a core answer alone: one kept in mind says in `Says` what the product does, in a line or two")
                if not one(answer, "Under"):
                    say("an answer kept in mind says which item of the slice it is under (`Under:`)")
        if kind == "later" and (written or one(answer, "Under") or serves):
            say("a placed answer carries no criterion, no `Under` and no `Serves`: it is built by the slice it names, and nothing of it here")
        elif serving and (written or kind == "test") and not serves:
            say(("an answer to test names the criterion of the slice it serves" if kind == "test" and not written else "an answer with a criterion names the criterion of the slice it serves")
                + f" (`Serves: {own[0] if own else 'item / 1'}`): what no criterion of the slice needs now is placed (`Kind: later`)")
        elif serves and serves not in own:
            say(f"'{serves}' is no criterion of the slice ({', '.join(own) or 'it has none'})")
        if kind == "look up" and (written or one(answer, "Under")):
            say("a `look up` answer waits for research: it has no criterion yet")
        elif written and kind not in ("fact", "chosen") and not (kind == "owner" and one(answer, "Decided")):
            say(f"a criterion is written from a fact, a choice or a decision the owner has taken (`Decided:`); from a {kind} answer it waits")
        if one(answer, "Decided") and kind != "owner":
            say("only a decision for the owner is `Decided:`, and by them")
        if one(answer, "Decided") and not re.search(r"\(the user, \d{4}-\d\d-\d\d: \".+\"\)", one(answer, "Decided")):
            say('Decided ends with who said it, when and in which words: (the user, YYYY-MM-DD: "their words")')
        if written and not one(answer, "Under"):
            say("a criterion says which item of the slice it is under (`Under:`), or `new: a-name`")
        under = one(answer, "Under")
        if under and not under.startswith("new:") and under.strip("`* ") not in items:
            say(f"Under names an item of the slice ({', '.join(sorted(items)) or 'it has none yet'}) or `new: a-name`; it says '{under}'")
        if written and under.strip("`* ").startswith("new:") and under.strip("`* ")[4:].strip().lower() in cut:
            say(f"its criteria are under `{under.strip('`* ')}`, which the slice cut out to another slice (its `## Left for later`): it is `not here`, "
                "saying which slice takes it, with no criterion")
        for criterion in written:
            if not re.search(r"\bgiven\b.*\bwhen\b.*\bthen\b", criterion, re.I):
                say(f"a criterion is one Given, when, then: '{criterion[:60]}'")
            elif WAITS.search(criterion) and not re.search(r"\d", criterion) and UNBOUNDED not in criterion.lower():
                say(f"a wait, a retry or a giving up has its number, or says `{UNBOUNDED}`: '{criterion[:60]}'")
    return found, taken


def listed(slice_text, heading):
    """The names a section of the slice's document gives at the start of its lines (`- keep-it-safe: ...`), in lower case."""
    return {line.strip()[2:].split(":")[0].strip(" `*").lower()
            for name, lines in questions.sections(slice_text).items() if name.lower().startswith(heading)
            for line in lines if line.strip().startswith(("- ", "* "))}


def cut_out(slice_text):
    """The names sent back that the slice cut out to another slice: its `## Left for later` begins a line with each, letter for letter."""
    return listed(slice_text, "left for later")


def sizes(answers, slice_text):
    """The slice's size by group, in criteria: {its item, or `new: a-name`: [all, the slice's own]}, the slice's items first."""
    found = {}
    for name in questions.criteria(slice_text):
        entry = found.setdefault(name.split(" / ")[0], [0, 0])
        entry[0] += 1
        entry[1] += 1
    for answer in answers:
        under, count = one(answer, "Under").strip("`* "), len(answer["fields"].get("Criterion", []))
        if count and under:
            found.setdefault("new: " + under[4:].strip() if under.startswith("new:") else under, [0, 0])[0] += count
    return found


def size_lines(answers, slice_text):
    """What `next` and `draw` say of the slice's size every time: each group with its count, and, where the slice has grown, the slice stage's
    question. Grown is any `new:` group, taken in or not, or the answers adding more criteria than the slice has of its own: on the owner's real
    plan a slice of 4 reached 64, a whole group taken in, and nothing asked whether it could be a slice of its own."""
    groups = sizes(answers, slice_text)
    if not any(each[0] for each in groups.values()):
        return []
    taken, cut = listed(slice_text, "taken in"), cut_out(slice_text)
    own, total = sum(each[1] for each in groups.values()), sum(each[0] for each in groups.values())
    said = lambda name: " (taken in)" if name[5:].lower() in taken else " (cut out)" if name[5:].lower() in cut else ""   # noqa: E731
    lines = ["size by group, in criteria (the slice's own in brackets): " + ", ".join(
        f"{name} {count}" + (f" ({mine})" if not name.startswith("new: ") else said(name)) for name, (count, mine) in groups.items())
        + f"; {total} in all, {own} the slice's own"]
    if any(name.startswith("new: ") for name in groups) or total - own > own:
        lines.append(f"the slice has grown from {own} to {total} criteria: ask whether any group could be a slice of its own that a person can use and see "
                     "working by itself, built before or after this one; where one can, propose that cut to the user at once, as the slice stage's text says")
    return lines


def grown(answers, slice_text):
    """What the answers add that no item of the slice holds: [(name, criteria, answers)], the largest first; and the names "Taken in" has that the answers do not.

    A criterion under `new: a-name` is behaviour the slice was not cut to hold (on the plans read, three
    criteria in five). Each name goes back to the slice stage, once, until the slice's own document
    takes it in under "Taken in" or the answers no longer carry it."""
    taken_in, cut = listed(slice_text, "taken in"), cut_out(slice_text)
    found = {}
    for answer in answers:
        under, written = one(answer, "Under").strip("`* "), answer["fields"].get("Criterion", [])
        if not written or not under.startswith("new:"):
            continue
        name = under[4:].strip()
        if name.lower() not in taken_in | cut:
            entry = found.setdefault(name, [0, []])
            entry[0] += len(written)
            entry[1].append(answer["name"])
    carried = {one(answer, "Under").strip("`* ")[4:].strip().lower() for answer in answers if one(answer, "Under").strip("`* ").startswith("new:")}
    return sorted(((name, count, names) for name, (count, names) in found.items()), key=lambda each: -each[1]), sorted(taken_in - carried)


def drawing(answers, ids, taken, mark, slice_text="", serving=False, weighing=False, moved=(), unreviewed=""):
    """The text of NNN_answered.md: the criteria, the owner's list, what to test, what was chosen, what was placed for later."""
    by_kind = {kind: [answer for answer in answers if one(answer, "Kind").lower() == kind] for kind in KINDS}
    rank = lambda answer: HARMS.index(one(answer, "Harm").lower().split()[0].strip(".,:;"))   # noqa: E731
    count = lambda answer: sum(1 for owner in taken.values() if owner == answer["name"])   # noqa: E731
    lines = ["# Answered", "", STAMP % mark, *([SERVING] if serving else []), *([WEIGHING] if weighing else []), "",
             "Drawn by script from the answers. Nothing here is written by hand: change the answers and draw again.", ""]
    lines += ["## Criteria", ""]
    number = 0
    for answer in answers:
        for criterion in answer["fields"].get("Criterion", []):
            number += 1
            lines.append(f"- **{one(answer, 'Under')} / {answer['name']}.{number}**: {criterion}")
    lines += [""] if number else ["None.", ""]
    lines += ["## For the owner, by harm", ""]
    waiting = [answer for answer in by_kind["owner"] if not one(answer, "Decided")]
    for answer in sorted(waiting, key=rank):
        lines += [f"### {answer['name']}: {answer['title']} ({one(answer, 'Harm')})", one(answer, "Says"), "",
                  *[f"- {each.strip()}" for each in one(answer, "Options").split("|") if each.strip()], "",
                  f"Recommended: {one(answer, 'Recommended')}", f"If left: {one(answer, 'If left')}",
                  f"Questions waiting on it: {count(answer)}", ""]
    lines += [] if waiting else ["Nothing.", ""]
    lines += ["## Decided by the owner", ""]
    for answer in by_kind["owner"]:
        if one(answer, "Decided"):
            lines.append(f"- {answer['name']}: {answer['title']}: {one(answer, 'Decided')}")
    lines += [""] if len(waiting) < len(by_kind["owner"]) else ["Nothing.", ""]
    lines += ["## To test, by harm", ""]
    for answer in sorted(by_kind["test"], key=rank):
        lines.append(f"- {answer['name']} ({one(answer, 'Harm')}): {one(answer, 'Says')} Test: {one(answer, 'Test')}")
    lines += [""] if by_kind["test"] else ["Nothing.", ""]
    lines += ["## Chosen without asking; the owner can overturn any of these", ""]
    for answer in by_kind["chosen"]:
        lines.append(f"- {answer['name']}: {one(answer, 'Says')} Because: {one(answer, 'Rests on')}")
    lines += [""] if by_kind["chosen"] else ["Nothing.", ""]
    minded = [answer for answer in answers if weight(answer) == "in mind"]
    if weighing:
        lines += ["## Kept in mind", ""]
        lines += [f"- {one(answer, 'Under')}: {answer['name']}: {answer['title']}: {one(answer, 'Says')}" for answer in minded] or ["Nothing."]
        lines += ["", f"Moved to core by the review: {len(moved)}" + (f" ({', '.join(moved)})." if moved else ".") + (f" {unreviewed}" if unreviewed else ""), ""]
    placed = placed_of(answers)
    if placed:
        lines += ["## Placed for later, by slice", ""]
        lines += [f"- {where}: {answer['name']}: {answer['title']} (usable without it: {one(answer, 'Usable without it')})" for where, answer in placed]
        lines += [""]
    (back, unknown), own = grown(answers, slice_text), len(questions.criteria(slice_text))
    lines += ["## Goes back", ""]
    for name, count, names in back:
        lines.append(f"- slice: {name}: {count} criteria the slice was not cut to hold, where it has {own} of its own "
                     f"({', '.join(names)}): it rides with this slice, said so there under \"Taken in\", or is cut to a slice of its own")
    if back and unknown:
        # Met in the pilot: a name taken in as "Keeping secrets out" where it was sent back as `keep-secrets-out`.
        lines.append(f"- slice: \"Taken in\" there names {', '.join(unknown)}, and the answers carry nothing under that name: "
                     f"a thing is taken in by the name it was sent back under, letter for letter ({', '.join(each[0] for each in back)})")
    lines += [""] if back else ["Nothing.", ""]
    said = (f"{len(answers)} answers settle {len(ids)} questions: {len(by_kind['fact'])} facts, {len(by_kind['chosen'])} chosen, "
            f"{len(waiting)} for the owner, {len(by_kind['owner']) - len(waiting)} decided by the owner, {len(by_kind['test'])} to test, {len(by_kind['not here'])} not here"
            + (f", {len(placed)} placed for later" if placed else "") + f"; {number} criteria"
            + (f"; {number} core criteria, {len(minded)} kept in mind, {len(placed)} placed for later, {len(moved)} moved to core by the review"
               + (f"; not reviewed: {unreviewed}" if unreviewed else "") if weighing else "")
            + (f"; {len(back)} things go back to the slice, with {sum(each[1] for each in back)} criteria" if back else ""))
    return "\n".join(lines), said


def placed_of(answers):
    """[(the slice that takes it, the answer)] of each answer placed for later, by slice and in the answers' order."""
    found = [(one(answer, "Slice").strip(), answer) for answer in answers if one(answer, "Kind").lower() == "later"]
    order = list(dict.fromkeys(where for where, _answer in found))
    return sorted(found, key=lambda each: order.index(each[0]))


REVIEWER = pathlib.Path(__file__).resolve().parent / "reviewer.md"
REVIEW_STAMP = "<!-- reviewed by a second session: %s -->"
VERDICT = re.compile(r"^[^\w\n]*(A\d+)[^\w\n]*:[^\w\n]*(stands|core)\b[,;: \t]*(?:because[ \t]*)?(.*)$", re.M | re.I)
REVIEW_SESSION = {"KD_READER_SESSION": "1"}     # a session of its own, not the user's: this plugin's hooks do nothing in it, as for the open facts' reader


def not_core(answers):
    """The answers the review is handed: every one kept in mind or placed for later."""
    return [answer for answer in answers if weight(answer) == "in mind" or one(answer, "Kind").lower() == "later"]


def mark_of(answer):
    """What an answer's verdict was given of: its own lines, as they compare."""
    return str(questions.cksum(plain(" ".join(f"{name}: {one(answer, name)}" for name in FIELDS if one(answer, name))).encode("utf-8")))


def review_file(written):
    return written.with_name(written.name.replace("_answers.md", "_reviewed.md")) if written else None


def verdicts(written):
    """({answer: (its mark, `stands` or `core`, why)}, why the review was not run or '') as the review left them."""
    path = review_file(written)
    if path is None or not path.is_file():
        return {}, ""
    text = path.read_text(encoding="utf-8")
    failed = re.search(r"^Not reviewed: (.*)$", text, re.M)
    return ({name: (mark, verdict, why.strip()) for name, mark, verdict, why in re.findall(r"^- (A\d+) \[(\d+)\]: (stands|core):?(.*)$", text, re.M)},
            failed.group(1).strip() if failed else "")


def reviewed_problems(written, answers):
    """(why the drawing waits on the review, the answers it moved to core and that are core now, why it was not run or ''). Only the answers not core
    whose lines changed since their verdict are reviewed again."""
    seen, failed = verdicts(written)
    found, waiting = [], []
    for answer in not_core(answers):
        mark, verdict, why = seen.get(answer["name"], ("", "", ""))
        if verdict == "core":
            found.append(f"{answer['name']}: the review moved it to core ({why}): make it core, with its `Because`, `Serves` and criterion")
        elif mark != mark_of(answer) and not failed:
            waiting.append(answer["name"])
    if waiting:
        found.insert(0, f"{len(waiting)} answers not core have no verdict of the review as they stand ({', '.join(waiting)}): `answers.py review` hands them to it")
    moved = [answer["name"] for answer in answers if weight(answer) == "core" and seen.get(answer["name"], ("", ""))[1] == "core"]
    return found, moved, (f"the review could not be run ({failed})" if failed else "")


def review(folder, out=sys.stdout, command=None, model=None):
    """Hand every answer not core whose lines have no verdict yet to a fresh session, with the slice's criteria and the two tests, and keep what it
    says of each. It never goes to the owner, and is one round: what it moves to core is made core by the answering session, with no argument."""
    _drawn, written, _answered, _ids, answers, _mark = load(folder)
    if written is None:
        print("no answers yet: there is nothing to review", file=out)
        return 1
    slice_text = questions.read_slice(folder)["slice"]
    seen, _failed = verdicts(written)
    kept = {answer["name"]: seen[answer["name"]] for answer in not_core(answers) if answer["name"] in seen and seen[answer["name"]][0] == mark_of(answer)}
    handed = [answer for answer in not_core(answers) if answer["name"] not in kept]
    command = command or (os.environ.get("KD_REVIEWER") or "claude").split()
    model = model or os.environ.get("KD_REVIEWER_MODEL") or "claude-sonnet-5-5"
    cost, failed = 0.0, ""
    if handed:
        criteria = "\n".join(line for line in slice_text.splitlines() if re.match(r"^\s*[-*] \*\*[a-z0-9-]+ / \d+\*\*", line))
        given = "\n\n".join(f"### {answer['name']}: {answer['title']}\n" + "\n".join(f"{name}: {one(answer, name)}" for name in ("Kind", "Weight", "Under", "Says", "Slice", "Usable without it")
                                                                                         if one(answer, name)) for answer in handed)
        prompt = REVIEWER.read_text(encoding="utf-8") + "\n\nThe slice's criteria:\n\n" + criteria + "\n\nThe answers:\n\n" + given
        try:
            if shutil.which(command[0]) is None:
                raise OSError(f"{command[0]} is not on this machine")
            with tempfile.TemporaryDirectory() as nowhere:          # a session of its own, with no document to look at
                done = subprocess.run([*command, "-p", prompt, "--model", model, "--output-format", "json", "--max-turns", "1"], cwd=nowhere, capture_output=True,
                                      text=True, encoding="utf-8", errors="replace", timeout=900, env={**os.environ, **REVIEW_SESSION})
            said = json.loads(done.stdout)
            text, cost = said.get("result") or "", said.get("total_cost_usd") or 0.0
            if said.get("is_error") or not VERDICT.search(text):
                failed = f"it answered with no verdict: {text[:120] or done.stderr[:120]}"
            for name, verdict, why in VERDICT.findall(text):
                if name in {answer["name"] for answer in handed}:
                    kept[name] = (mark_of(next(answer for answer in handed if answer["name"] == name)), verdict.lower(), why.strip())
        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            failed = f"{type(error).__name__}: {str(error)[:120]}"
    order = [answer["name"] for answer in answers]
    lines = ["# Reviewed", "", REVIEW_STAMP % model, "", "Kept by script from what a second session said of each answer not core. Never written by hand.", ""]
    lines += [f"- {name} [{mark}]: {verdict}{': ' + why if why else ''}" for name, (mark, verdict, why) in sorted(kept.items(), key=lambda each: order.index(each[0]) if each[0] in order else 0)]
    if failed:
        lines += ["", f"Not reviewed: {failed}"]
    path = review_file(written)
    try:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        where = f"kept in {path}"
    except OSError as error:
        where = f"not kept ({path}: {error.strerror}): say so; it is never written by hand"
    moved = sorted(name for name, (_mark, verdict, _why) in kept.items() if verdict == "core")
    print(f"- reviewed: {len(handed)} answers handed to a second session ({model}); {len(kept)} have a verdict, {len(moved)} moved to core; {where}", file=out)
    if failed:
        print(f"- NOT REVIEWED: {failed}: say so; the drawing says it", file=out)
    for name in moved:
        print(f"- {name}: core, because {kept[name][2]}: make it core, with its `Because`, `Serves` and criterion, without arguing back", file=out)
    return 0


def weighing_for(answered, answers=(), folder=None):
    """Whether the rule of 0.1.35 holds: answers that weigh any answer (`Weight:`), a drawing made under it, or a slice whose questions were kept in
    0.1.32's form (`## States reached` in kept.md), as every plan made since is. Answers written before them weigh none, and are drawn as they were."""
    kept = sorted(pathlib.Path(folder).glob("[0-9]*_questions/kept.md")) if folder is not None else []
    return (any(one(answer, "Weight") for answer in answers) or (answered is not None and answered.is_file() and WEIGHING in answered.read_text(encoding="utf-8"))
            or bool(kept and re.search(r"^## States reached", kept[-1].read_text(encoding="utf-8"), re.M)))


def serving_for(answered):
    """Whether the rule of 0.1.31 holds for a drawing: a new one, or one drawn under it; not answers drawn before it, drawn again as they were."""
    return answered is None or not answered.is_file() or SERVING in answered.read_text(encoding="utf-8")


def keep(answered, text, said, out):
    try:
        answered.write_text(text, encoding="utf-8", newline="\n")
    except OSError as error:
        # A shell that may not write the project: the drawing is right, and is said not to be kept.
        print(f"drawn, and not written ({answered}: {error.strerror}): {said}. Say so; do not write it by hand.", file=out)
        return 0
    print(f"drawn: {answered}: {said}", file=out)
    return 0


def load(folder):
    drawn, written, answered = find(folder)
    ids = asked(drawn.read_text(encoding="utf-8")) if drawn else {}
    answers = read(written.read_text(encoding="utf-8")) if written else []
    mark = str(questions.cksum((drawn.read_bytes() if drawn else b"") + (written.read_bytes() if written else b"")))
    return drawn, written, answered, ids, answers, mark


def state(folder):
    drawn, written, answered, ids, answers, mark = load(folder)
    if written is None:
        return "none"
    if answered.is_file() and (STAMP % mark) in answered.read_text(encoding="utf-8"):
        return "drawn"
    settled = set()
    for answer in answers:
        settled |= set(settles(answer, ids)[0])
    if answered.is_file():
        return "stale: the questions or the answers changed after the answers were drawn"
    return f"written {len(settled)} of {len(ids)}"


def main(arguments, out=sys.stdout):
    if len(arguments) < 2 or arguments[0] not in ("next", "lookups", "review", "draw", "state"):
        print(__doc__, file=out)
        return 2
    command, folder = arguments[0], arguments[1]
    if questions.absent(folder):
        print(questions.absent(folder), file=out)
        return 1
    if command == "state":
        print(state(folder), file=out)
        return 0
    if command == "review":
        return review(folder, out)
    drawn, written, answered, ids, answers, mark = load(folder)
    if drawn is None:
        print("no questions.md in the slice's questions folder: there is nothing to answer yet", file=out)
        return 1
    serving, weighing = serving_for(answered), weighing_for(answered, answers, folder)
    found, taken = problems(answers, ids, questions.read_slice(folder), serving, weighing) if answers else ([], {})
    left = [name for name in ids if name not in taken]
    waiting = [answer for answer in answers if one(answer, "Kind").lower() == "look up"]
    if command == "lookups":
        print(f"{len(waiting)} answers wait for research. For each, what must be known:", file=out)
        for answer in waiting:
            print(f"- {answer['name']}: {answer['title']}: {one(answer, 'Says')}", file=out)
        return 0
    if command == "next":
        many = int(arguments[2]) if len(arguments) > 2 else 60
        print(f"{len(ids) - len(left)} of {len(ids)} questions are settled by {len(answers)} answers; {len(left)} are left.", file=out)
        for name in left[:many]:
            print(f"- {name}: {ids[name]}", file=out)
        if len(left) > many:
            print(f"and {len(left) - many} more: answer these, then ask again.", file=out)
        if not left and waiting:
            print(f"{len(waiting)} answers are still to look up ({', '.join(answer['name'] for answer in waiting)}): `lookups` lists what each needs.", file=out)
        for line in size_lines(answers, questions.read_slice(folder)["slice"]):
            print(line, file=out)
        if found:
            print("\nNot holding in the answers as written:\n" + "\n".join(found), file=out)
        return 0
    if written is None:
        print("no answers yet: write NNN_answers.md in the slice's folder, NNN the next number there", file=out)
        return 1
    skipped = SKIPPED.search(written.read_text(encoding="utf-8"))
    if skipped and not answers:
        text = "\n".join(["# Answered", "", STAMP % mark, "", written.read_text(encoding="utf-8").strip(), "",
                          f"None of the {len(ids)} questions is answered, and the slice has no criteria from them: a risk accepted, for the owner's list.", ""])
        said = f"skipped at the user's word: none of the {len(ids)} questions is answered"
        return keep(answered, text, said, out)
    if waiting:
        found.append(f"{len(waiting)} answers are still to look up ({', '.join(answer['name'] for answer in waiting)}): research looks them up "
                     "together, and each then becomes a fact, a choice or a test")
    if left:
        found.append(f"{len(left)} questions are settled by no answer (the first: {', '.join(left[:5])}): `next` lists them")
    sized = size_lines(answers, questions.read_slice(folder)["slice"])
    if found:
        print("\n".join(found + sized), file=out)
        return 1
    moved, unreviewed = [], ""
    if weighing:
        found, moved, unreviewed = reviewed_problems(written, answers)
        if found:
            print("\n".join(found + sized), file=out)
            return 1
    text, said = drawing(answers, ids, taken, mark, questions.read_slice(folder)["slice"], serving, weighing, moved, unreviewed)
    code = keep(answered, text, said, out)
    for line in sized:
        print(line, file=out)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
