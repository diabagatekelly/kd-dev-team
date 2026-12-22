#!/usr/bin/env python3
"""Readiness: the plan of a slice read as a whole, before anything is built from it.

Every stage has drawn its own part. This script reads all the drawings together and says what does not hold
across them: a stage not drawn or drawn from documents that have changed, a question no answer settles, a fact
with no quotation, a quotation that is not on its page, a criterion with no home in the design or no state on
a screen, and everything a stage's own command refuses as the documents stand today. Each is named with the
stage whose it is. Readiness changes no document of an earlier stage: what does not hold there goes back.

What no script can tell is the session's, written in `NNN_readiness.md` in the slice's folder and checked here:

    ## P4                                        a block a pick of the stack, under the pick's own name
    Nearest: A931 "the answer's own words"       the earlier words that bind this pick most closely, in quotes as written there:
                                                 an answer (A931), a decision, a boundary or a part of the design (D2, B1, C4), a
                                                 criterion (renew-and-pay / 1), an open fact (T2), a limit of the requirements
                                                 (limit 1); a line each; or `none: <why nothing earlier speaks of it>`
    Holds: yes: <how the pick does what those words say> | no: <what the pick does differently>
    Installs: yes: <how it installs under the install command and its rule, as written> | no: <what stops it>     (a package)

    ## A28                                       a block a row the build is handed, under its own name (A28, renew-and-pay / 1): each
                                                 criterion of the slice, each answer with a criterion, each answer the design gives a home
    Given: <how what it starts from comes to be there with what this slice takes in: the state and the field where it is
           typed, or the part that holds it> | cannot: <what it starts from, and nothing in the slice puts there>
    Told: S8 "the state's own words that tell the person just this"     a line each thing the person is told or refused; a state
                                                 that shows the row, where one does; or `not shown: B2 "the design's own words that
                                                 say what a test asks and what it gets back"` (a part, a boundary, a decision, an
                                                 answer or an open fact, its words quoted as written there); or
                                                 `nothing: <what a person must be told, or a test must see, and nothing in the plan says>`
    Does: S34 "Correct"                          a line for each thing those words tell the person to do: the state, and the
                                                 button, link or field as its page names it; or `nothing: <the words ask nothing
                                                 of the person>`; or `cannot: <what the words tell the person to do, and no state lets them>`

    ## Check needs          a line for each tool the checks name, and anything else the one check command runs:
    - ruff 0.14.1: locked: <the lockfile holds it, and the install command installs what is locked>
    - a scanner 8.30.1: install: "<the words of the install command that install it>" | machine: "<the words of `## The machine` that do>" | nothing: <why>

    ## Goes back            `- stack | screens | design | open facts | answers | security | questions | research | approach | slice | requirements: <what>`
                            anything else found reading the plan as a whole; a pick that does not hold goes back by itself

Usage:
    python3 -I readiness.py next SLICE [HOW-MANY]   what does not hold across the plan, what each pick is still to be held against, the rows not walked
    python3 -I readiness.py draw SLICE              refuse what does not hold as written; else write NNN_ready.md beside it
    python3 -I readiness.py state SLICE             none | written N of M | drawn, N back | stale

The drawing says `Ready` only when nothing goes back. A user who says to skip the stage: the file is one line,
`Skipped at the user's word, DATE: "their words"`, above anything already written; what does not hold is drawn
all the same, as known and accepted, and nothing goes back.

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


stack = _load("stack", _HERE.parent / "stack" / "stack.py")
page, screens, design, answers, questions, openfacts = stack.page, stack.screens, stack.design, stack.answers, stack.questions, stack.openfacts

FIELDS = ("Nearest", "Holds", "Installs", "Given", "Told", "Does")
HEAD = re.compile(r"## (P\d+|A\d+|[a-z0-9]+(?:-[a-z0-9]+)*\s*/\s*\d+)\s*:?\s*(.*)$")
SAID = re.compile(r'(S\d+)\s+"([^"]+)"\s*\.?$')
FIELD = re.compile(r"(" + "|".join(FIELDS) + r")\s*:\s*(.*)$")
BACK = ("stack", "screens", "design", "open facts", "answers", "security", "questions", "research", "approach", "slice", "requirements")
STAMP = "<!-- drawn from: %s; back: %d -->"
HOWS = ("locked", "install", "machine", "nothing")
NAMED = re.compile(r"(A\d+|[BCDT]\d+|limit \d+|[a-z0-9]+(?:-[a-z0-9]+)* / \d+)\b")
TOOL = re.compile(r"(?<![\w.@/-])(@?[A-Za-z][\w.@/+-]*)\s+v?(\d+(?:\.\d+)+)")
TIMED = re.compile(r"\b\d+(?:\.\d+)?\s*(?:ms|milliseconds?|seconds?|minutes?)\b", re.I)
one = design.one


def find(folder):
    """The slice's readiness and where its drawing goes, each a path or None."""
    folder = pathlib.Path(folder).resolve()
    written = sorted(folder.glob("[0-9]*_readiness.md"))
    if not written:
        return None, None
    return written[-1], written[-1].with_name(written[-1].name.replace("_readiness.md", "_ready.md"))


def read(text):
    """(the blocks as written: [{name, kind, title, line, fields}], a pick's or a criterion's; the other sections: {heading in lower case: its lines})."""
    blocks, sections, current, last, section = [], {}, None, None, None
    for number, line in enumerate(text.splitlines(), 1):
        head = HEAD.match(line)
        if head:
            name = re.sub(r"\s*/\s*", " / ", head.group(1))
            current = {"name": name, "kind": "pick" if name.startswith("P") else "criterion", "title": head.group(2).strip(), "line": number, "fields": {}}
            blocks.append(current)
            last, section = None, None
        elif line.startswith("## "):
            current, last, section = None, None, sections.setdefault(line[3:].strip().lower(), [])
        elif line.startswith("#"):
            current, last, section = None, None, None
        elif section is not None:
            if line.strip():
                section.append(line.strip())
        elif current is not None:
            field = FIELD.match(line)
            if field:
                last = current["fields"].setdefault(field.group(1), [])
                last.append(field.group(2).strip())
            elif line.strip() and last is not None and line[:1] in " \t":
                last[-1] = (last[-1] + " " + line.strip()).strip()
    return blocks, sections


def kept_pages(folder):
    """{address: the page as it compares} for the pages kept for the slice, where the page command keeps them."""
    kept = page.pages_in(folder / "pages") if (folder / "pages").is_dir() else {}
    if page.ELSEWHERE().is_dir() and not stack.writable(folder):
        kept = {**page.pages_in(page.ELSEWHERE()), **kept}
    return kept


def load(folder):
    folder = pathlib.Path(folder).resolve()
    stacked = stack.load(folder)
    document, ready = find(folder)
    text = document.read_text(encoding="utf-8") if document else ""
    blocks, sections = read(text)
    walks = [block for block in blocks if block["kind"] == "criterion"]
    blocks = [block for block in blocks if block["kind"] == "pick"]
    asked = stacked["slice"]["questions"] / "questions.md" if stacked["slice"]["questions"] else None
    facts = stacked["facts"]
    drawn = [asked, facts["answered"], facts["tested"] if facts["document"] else None, stacked["designed"], stacked["screened"], stacked["stacked"], document]
    requirements = sorted(folder.parent.glob("[0-9]*_requirements.md"))
    return {"folder": folder, "stacked": stacked, "screened": screens.load(folder), "designed": design.load(folder), "facts": facts, "slice": stacked["slice"],
            "document": document, "ready": ready, "text": text, "blocks": blocks, "walks": walks, "sections": sections,
            "requirements": requirements[-1].read_text(encoding="utf-8") if requirements else "",
            "skipped": bool(answers.SKIPPED.search(text)),
            "mark": str(questions.cksum(b"".join(path.read_bytes() for path in drawn if path is not None and path.is_file())))}


def stages(read_):
    """[(the stage, its state as its own command says it, whether it is done)] in their order, from the questions on."""
    folder, facts = read_["folder"], read_["facts"]
    left = [answer for answer in facts["answers"] if one(answer, "Kind").lower() == "test"] + openfacts.waiting_owner(facts["answers"])
    found = [("questions", questions.state(folder)), ("answers", answers.state(folder))]
    said = openfacts.state(folder)
    found.append(("open facts", "not needed: the answers leave nothing to test and nothing to decide" if said == "none" and not left else said))
    found += [("design", design.state(folder)), ("screens", screens.state(folder)), ("stack", stack.state(folder))]
    done = re.compile(r"(drawn|skipped|not needed)(?!.*\b[1-9]\d* (waiting|back))")
    return [(name, said, bool(done.match(said))) for name, said in found]


def skips(read_):
    """The stages skipped at the user's word, by name."""
    kept = read_["slice"]["questions"]
    files = {"questions": kept / "skipped.md" if kept and not (kept / "kept.md").is_file() else None, "security": kept / "security.md" if kept else None, "answers": read_["facts"]["answers_file"],
             "open facts": read_["facts"]["document"], "design": read_["designed"]["document"], "screens": read_["screened"]["document"], "stack": read_["stacked"]["document"]}
    found = []
    for name, path in files.items():
        if path is not None and path.is_file() and (name == "questions" or answers.SKIPPED.match(path.read_text(encoding="utf-8", errors="replace").lstrip())):
            found.append(name)
    return found


def broken(read_):
    """[(the stage whose it is, what does not hold)] for everything a script can tell of the plan as it stands today."""
    folder, found = read_["folder"], []
    say = lambda stage, lines: found.extend((stage, line) for line in lines)   # noqa: E731
    kept = kept_pages(folder)
    # Every fact sourced, every quotation on its page. What a test showed rests on what the test printed: the open facts' command holds that.
    for name, text in sorted(read_["slice"]["research"].items()):
        say("research", page.check({name: openfacts.SHOWN.split(text, 1)[0]}, kept))
    skipped = skips(read_)
    _drawn, written, _answered, ids, given, _mark = answers.load(folder)
    if written is not None and "answers" not in skipped:
        wrong, taken = answers.problems(given, ids, questions.read_slice(folder))
        left = [name for name in ids if name not in taken]
        waits = [answer["name"] for answer in given if one(answer, "Kind").lower() == "look up"]
        say("answers", wrong + ([f"{len(left)} questions are settled by no answer (the first: {', '.join(left[:5])})"] if left else [])
            + ([f"{len(waits)} answers are still to look up ({', '.join(waits)})"] if waits else []))
    if read_["facts"]["document"] is not None and "open facts" not in skipped:
        say("open facts", openfacts.problems(read_["facts"]))
    if read_["designed"]["document"] is not None and "design" not in skipped:
        wrong, left, _unknown = design.problems(read_["designed"])
        say("design", wrong + ([f"{len(left)} things settled before have no home in the design ({', '.join(list(left)[:5])})"] if left and not wrong else []))
    if read_["screened"]["document"] is not None and "screens" not in skipped and not screens.NO_SCREEN.search(read_["screened"]["document"].read_text(encoding="utf-8")):
        wrong, left = screens.problems(read_["screened"], None)
        say("screens", wrong + ([f"{len(left)} things a person is shown have no state of a screen ({', '.join(list(left)[:5])})"] if left and not wrong else []))
    if read_["stacked"]["document"] is not None and "stack" not in skipped:
        say("stack", stack.problems(read_["stacked"])[0])
    return found


RUNNING = re.compile(r"\b(integration|parser|journeys)\b")      # the stack's picks for the tests through the running product (0.1.27)


def picks(read_, running=False):
    """The stack's picks a readiness block holds against what was settled before them. Not the running product's client, parser and journey tool
    (`For: integration`, `parser`, `journeys`; with `running`, those too): what they serve is the tests that prove the criteria, which nothing
    earlier in the plan speaks of, and they are proven by running at step 0 (met when they came, 2026-12-19: every plan's readiness refused them
    as held against nothing)."""
    if "stack" in skips(read_):
        return []
    return [block for block in read_["stacked"]["blocks"] if block["letter"] == "P" and (running or not RUNNING.search(one(block, "For")))]


def limits(read_):
    """The limits the requirements state, a line each."""
    lines = next((lines for heading, lines in questions.sections(read_["requirements"]).items() if "limit" in heading.lower()), [])
    return [line.strip()[2:].strip() for line in lines if line.strip().startswith(("- ", "* "))]


def texts(read_):
    """{name: the words of everything a pick can be held against}: answers, the design's blocks, open facts, criteria, the requirements' limits."""
    found = {}
    for answer in read_["facts"]["answers"]:
        found[answer["name"]] = design.whole(answer)
    for block in read_["facts"]["blocks"]:
        found[block["name"]] = design.whole(block)
    for block in read_["stacked"]["design"]:
        found[block["name"]] = design.whole(block)
    for name, words in re.findall(r"^\s*[-*] \*\*([a-z0-9-]+ / \d+)\*\*:?\s*(.*)$", read_["slice"]["slice"], re.M):
        found[name] = words
    for number, line in enumerate(limits(read_), 1):
        found[f"limit {number}"] = line
    return found


def timed(read_):
    """The answers whose criteria give a wait its number: what a time limit on a test is set against."""
    return [answer["name"] for answer in read_["facts"]["answers"] if any(TIMED.search(each) for each in answer["fields"].get("Criterion", []))]


def against(read_, block):
    """The names of what a pick is held against, in the order it is read: what forces it, the parts behind that, what has its home there, the decisions that name them."""
    blocks = {each["name"]: each for each in read_["stacked"]["design"]}
    known, found = texts(read_), []
    for name in re.findall(r"\b(language|tests|packages|[BC]\d+)\b", one(block, "For")):
        if name == "tests":
            found += timed(read_)
        if name not in blocks:
            continue
        parts = [name]
        if name.startswith("B"):
            parts += [each for each, part in blocks.items() if each.startswith("C") and name in re.findall(r"\bB\d+\b", one(part, "Implements"))]
            parts += re.findall(r"\bC\d+\b", one(blocks[name], "Owned by"))
        for part in parts:
            found.append(part)
            found += [each for each in design.named(one(blocks.get(part, {"fields": {}}), "Home of")) if each in known]
        found += [each for each, decision in blocks.items() if each.startswith("D")
                  and any(re.search(rf"\b{part}\b", design.whole(decision)) or re.search(rf"\b{each}\b", design.whole(blocks[part])) for part in parts if part in blocks)]
    return list(dict.fromkeys(found))


def tools(read_):
    """{name in lower case: as the checks name it} for each tool a check's row names with a version, that no pick already installs or is."""
    if "stack" in skips(read_):
        return {}
    # A pick that is only a tool of the checks (`For: checks`) is still asked what installs it: being picked put it on no machine.
    picked = " ".join(one(block, "Pick") for block in picks(read_, running=True) if not re.fullmatch(r"\W*checks\W*", one(block, "For"), re.I)).lower()
    found = {}
    for with_, _command, _limit in stack.checks(read_["stacked"]).values():
        if re.match(r"not picked\b", with_, re.I):
            continue
        for name, version in TOOL.findall(with_):
            if not re.search(r"(?<![\w-])" + re.escape(name.lower()) + r"(?![\w-])", picked):
                found.setdefault(name.lower(), f"{name} {version}")
    return found


def needs(read_):
    """{name in lower case: (how it gets onto the machine, the words given, the line as written)} from `## Check needs`."""
    found = {}
    for line in read_["sections"].get("check needs", []):
        name, colon, rest = line.lstrip("-* ").partition(":")
        how, _, words = rest.strip().partition(":")
        if colon:
            found[name.strip().strip("`").lower()] = (how.strip().lower(), words.strip(), line)
    return found


def quoted(text):
    return [each.strip(" .,;") for each in re.findall(r'"([^"]*)"', answers.plain(text)) if len(each.strip(" .,;")) >= 12]


def held(read_, block):
    """What a block's `Nearest:` lines name: [(the name or None, its quotations, the line)]; `none: why` is (None, [], line)."""
    found = []
    for line in block["fields"].get("Nearest", []):
        name = NAMED.match(line.strip("`* "))
        found.append((re.sub(r"\s*/\s*", " / ", name.group(1)) if name and not re.match(r"none\b", line, re.I) else None, quoted(line), line))
    return found


def written_back(read_):
    return [line.lstrip("-* ") for line in read_["sections"].get("goes back", []) if not re.match(r"[-* ]*(none|nothing)\b", line, re.I)]


def criteria(read_):
    """{name: its words} for each criterion of the slice and each answer that carries one, in that order."""
    found = dict(re.findall(r"^\s*[-*] \*\*([a-z0-9-]+ / \d+)\*\*:?\s*(.*)$", read_["slice"]["slice"], re.M))
    return {**{name: found.get(name, "") for name in questions.criteria(read_["slice"]["slice"])},
            **{answer["name"]: one(answer, "Criterion") for answer in read_["facts"]["answers"] if answer["fields"].get("Criterion")}}


def states(read_):
    """{name: block} of the screens' states; none where the slice has no screen or its screens were skipped."""
    document = read_["screened"]["document"]
    if document is None or "screens" in skips(read_) or screens.NO_SCREEN.search(document.read_text(encoding="utf-8")):
        return {}
    return {block["name"]: block for block in read_["screened"]["blocks"] if block["letter"] == "S"}


def handed(read_):
    """{name: (its words, the parts that are its home)} for each row the build is handed: the criteria, then the answers the design gives a home."""
    homes = design.homes(read_["designed"])[0]
    given, built = design.rows(read_["slice"]["slice"], read_["facts"]["answers"], homes)
    return {name: (words.strip(), homes.get(name, [])) for name, words, *_rest in given + built}


def walked(read_):
    """{row: the states that show it, none where no state does}, for each row the build is handed: each is walked as its test would be written.
    None where the slice has no screen or its screens were skipped."""
    if not states(read_):
        return {}
    shows = screens.shown(read_["screened"])[0]
    return {name: list(dict.fromkeys(shows.get(name, []))) for name in handed(read_)}


def actions(page):
    """The words a person acts on, on a page: each button's and link's, as it shows them or as it is named, and each field's label."""
    found = set()
    for each, (kind, first, after, words) in zip(page.held, screens.holders(page)):
        if kind in ("button", "link"):
            found |= {words if words is not None else screens.plain(page.visible[first:after]), each.get("name", "")}
    return sorted((found | {control["label"] for control in page.controls}) - {""})


def page_of(read_, block):
    path = read_["screened"]["files"].get(one(block, "Mockup").strip("` "))
    return screens.Page(path.read_text(encoding="utf-8", errors="replace")) if path else None


def said(line):
    """(the state, the words in quotes) of a line `S8 "words"`; None for any other."""
    found = SAID.fullmatch(screens.plain_marks(line).strip())
    return (found.group(1), found.group(2)) if found else None


TOLD = ("`Told:` is a line for each thing the person is told or refused: the state and its own words that tell them just this (`S8 \"...\"`); "
        "or `not shown: B2 \"...\"`, where the design says how a test sees it, its own words quoted; "
        "or `nothing: <what a person must be told, or a test must see, and nothing in the plan says>`")
DOES = ("`Does:` is a line for each thing those words tell the person to do: the state, and the button, link or field as its page names it (`S34 \"Correct\"`); "
        "or `nothing: <the words ask nothing of the person>`; or `cannot: <what the words tell the person to do, and no state lets them>`")


NOT_SHOWN = ("`Told: not shown:` names where the design says how a test sees it (a part `C4`, a boundary `B2`, a decision `D3`, an answer or an open fact) "
             "and quotes its own words, twelve letters or more: `not shown: B2 \"...\"`. Where the design says nothing of how a test sees it, the line is "
             "`nothing: <what a test must see, and nothing in the plan says>`")


def unseen(read_, words):
    """Every reason a `Told: not shown:` line, given the words after its colon, does not hold: [] where it names a block of the plan and quotes it."""
    known, rest = texts(read_), words.strip("`* ")
    name = NAMED.match(rest)
    thing = re.sub(r"\s*/\s*", " / ", name.group(1)) if name else None
    if thing is None or not quoted(rest):
        return [f"{NOT_SHOWN}; it says '{words[:60]}'"]
    if thing not in known:
        return [f"`Told: not shown:` names {thing}, and the plan has nothing of that name"]
    return [f"\"{quote[:50]}\" is not in {thing} as written: quote its own words" for quote in quoted(rest) if quote not in answers.plain(known[thing])]


def walk_problems(read_):
    """(every reason a row's block cannot be drawn from as written, a line each; the rows the build is handed with no block)."""
    found, seen, wanted, drawn = [], set(), walked(read_), states(read_)
    for block in read_["walks"]:
        name = block["name"]
        say = lambda text: found.append(f"{name} (line {block['line']}): {text}")   # noqa: E731
        if name in seen:
            say("this name is used twice: one block a row")
        seen.add(name)
        if name not in wanted:
            say(f"no criterion or answer of that name is a row the build is handed ({', '.join(wanted) or 'none is walked: the slice has no screen'}): a block is headed "
                "by the name of a criterion, or of an answer the design gives a home")
            continue
        given = one(block, "Given")
        if not given:
            say("`Given:` says how what it starts from comes to be there with what this slice takes in: the state and the field where it is typed, "
                "or the part that holds it; or `cannot: <what it starts from, and nothing in the slice puts there>`")
        elif re.fullmatch(r"cannot\s*:\s*", given, re.I):
            say("`Given: cannot:` says what it starts from that nothing in the slice puts there")
        told = block["fields"].get("Told", [])
        if not told:
            say(TOLD)
        for line in told:
            state = said(line)
            if state is None:
                hidden = re.match(r"not shown\s*:\s*(.*)$", line, re.I)
                if hidden:
                    for each in unseen(read_, hidden.group(1)):
                        say(each)
                elif not re.match(r"nothing\s*:\s*\S", line, re.I):
                    say(f"{TOLD}; it says '{line[:60]}'")
            elif state[0] not in drawn:
                say(f"`Told:` names {state[0]}, and the screens have no such state")
            elif wanted[name] and state[0] not in wanted[name]:
                say(f"`Told:` names {state[0]}, which does not show {name} (shown by {', '.join(wanted[name])}): the words are a state's that shows it")
            elif not any(screens.plain(state[1]) in sentence for sentence in screens.sentences(drawn[state[0]])):
                say(f"\"{state[1][:50]}\" is not in what {state[0]} says (its `Says:`): quote the state's own words")
        does = block["fields"].get("Does", [])
        if not does:
            say(DOES)
        for line in does:
            state = said(line)
            if state is None:
                if not re.match(r"(nothing|cannot)\s*:\s*\S", line, re.I):
                    say(f"{DOES}; it says '{line[:60]}'")
                continue
            page = page_of(read_, drawn[state[0]]) if state[0] in drawn else None
            if page is None:
                say(f"`Does:` names {state[0]}, and " + ("it has no page drawn" if state[0] in drawn else "the screens have no such state"))
            elif screens.plain(state[1]) not in actions(page):
                say(f"\"{state[1][:50]}\" is no button, link or field's label on the page of {state[0]}: name it as the page does "
                    f"({'; '.join(f'{each}' for each in actions(page)[:8]) or 'it has none'})")
    return found, [name for name in wanted if name not in seen]


def problems(read_):
    """(every reason the readiness cannot be drawn from as written, a line each; the picks with no block; the tools with no line)."""
    found, seen = [], set()
    known, stacked = texts(read_), {block["name"]: block for block in picks(read_)}
    for block in read_["blocks"]:
        name = block["name"]
        say = lambda text: found.append(f"{name} (line {block['line']}): {text}")   # noqa: E731
        if name in seen:
            say("this name is used twice: one block a pick")
        seen.add(name)
        if name not in stacked:
            say(f"the stack has no pick of that name ({', '.join(stacked) or 'it has none'}): a block is headed by the pick's own name")
            continue
        nearest = held(read_, block)
        if not nearest:
            say("`Nearest:` gives the earlier words that bind this pick most closely, in quotes as written there, after the name of what says them "
                "(`A12 \"...\"`, `D2 \"...\"`, `limit 1 \"...\"`), a line each; or `none: <why nothing earlier speaks of it>`. `next` lists what the pick is held against")
        for thing, quotes, line in nearest:
            if thing is None:
                if not re.match(r"none\s*:\s*\S", line, re.I):
                    say(f"`Nearest:` begins with the name of what says the words (an answer, a block of the design, a criterion, an open fact, `limit 1`) "
                        f"or is `none: <why>`; it says '{line[:60]}'")
            elif thing not in known:
                say(f"`Nearest:` names {thing}, and the plan has nothing of that name")
            elif not quotes:
                say(f"`Nearest: {thing}` gives its own words, in quotes (twelve letters or more): the pick is held against what was written, not against a summary")
            else:
                for quote in quotes:
                    if quote not in answers.plain(known[thing]):
                        say(f"\"{quote[:50]}\" is not in {thing} as written: quote its own words")
        if not re.match(r"(yes|no)\s*:\s*\S", one(block, "Holds"), re.I):
            say("`Holds:` is `yes: <how the pick does what those words say>` or `no: <what the pick does differently>`; a pick that does not hold goes back "
                "to the stack by the drawing, and is not changed here"
                + ("" if any(thing for thing, _quotes, _line in nearest) or not nearest else ". With `Nearest: none` it is still said, with its reason: "
                   "`Holds: yes: nothing earlier speaks of it`"))
        if one(stacked[name], "Kind").lower().startswith("package") and not re.match(r"(yes|no)\s*:\s*\S", one(block, "Installs"), re.I):
            say("a package says `Installs:` `yes: <how it installs under the install command and its rule, as the stack writes them: a built file for each "
                "system named, or a build from source the rule allows>` or `no: <what stops it>`")
    left = [name for name in stacked if name not in seen]
    wanted, given = tools(read_), needs(read_)
    install = answers.plain(stack.lines_of(read_["stacked"]["sections"].get("commands", []), "install"))
    machine = answers.plain(" ".join(read_["stacked"]["sections"].get(stack.MACHINE, [])))
    for name, (how, words, line) in given.items():
        if how not in HOWS or not words:
            found.append(f"`## Check needs`: '{line[:60]}' says how it gets onto the machine: `locked: <why>`, `install: \"<the install command's words>\"`, "
                         "`machine: \"<the words of ## The machine>\"` or `nothing: <why nothing installs it>`")
        elif how in ("install", "machine") and not any(quote in (install if how == "install" else machine) for quote in quoted(words)):
            found.append(f"`## Check needs`: {name} is said installed by {'the install command' if how == 'install' else '`## The machine`'}, and its words in quotes "
                         f"are not there as the stack writes it: quote them, or say `nothing:`")
    lacking = [said for name, said in wanted.items() if not any(name in each or each in name for each in given)]
    found += walk_problems(read_)[0]
    for line in written_back(read_):
        if line.partition(":")[0].strip().lower() not in BACK or not line.partition(":")[2].strip():
            found.append(f"`## Goes back` names the stage whose it is ({', '.join(BACK)}), then what: '{line[:60]}'")
    return found, left, lacking


def back(read_):
    """[(the stage, what goes back to it)]: what the script finds of the plan, what the session found does not hold, and what it wrote besides."""
    found = list(dict.fromkeys(broken(read_)))
    stacked = {block["name"]: block for block in picks(read_)}
    alone = {}   # what goes back by itself, by its stage and each name a line written besides could call it: where it stands in `found`
    for block in read_["blocks"]:
        if block["name"] not in stacked:
            continue
        pick = one(stacked[block["name"]], "Pick")
        if re.match(r"no\b", one(block, "Holds"), re.I):
            names = ", ".join(thing for thing, _quotes, _line in held(read_, block) if thing)
            found.append(("stack", f"{block['name']} ({pick}) does not hold against {names or 'what was settled before'}: {one(block, 'Holds').partition(':')[2].strip()} "
                                   f"Said there: {'; '.join(line for _thing, _quotes, line in held(read_, block))}"))
            alone.setdefault(("stack", block["name"]), len(found) - 1), alone.setdefault(("stack", pick), len(found) - 1)
        if re.match(r"no\b", one(block, "Installs"), re.I):
            found.append(("stack", f"{block['name']} ({pick}) does not install under the install command as written: {one(block, 'Installs').partition(':')[2].strip()}"))
            alone.setdefault(("stack", block["name"]), len(found) - 1), alone.setdefault(("stack", pick), len(found) - 1)
    for name, (how, words, _line) in needs(read_).items():
        if how == "nothing":
            found.append(("stack", f"the check command needs {name} and nothing installs it: {words}"))
            alone.setdefault(("stack", re.sub(r"\s+v?\d[\w.+-]*$", "", name)), len(found) - 1)
    wanted = walked(read_)
    for block in read_["walks"]:
        if block["name"] not in wanted:
            continue
        cannot = re.match(r"cannot\s*:\s*(\S.*)$", one(block, "Given"), re.I)
        lines = [("slice", f"{block['name']}: what it starts from, nothing in the slice puts there: {cannot.group(1)}")] if cannot else []
        lines += [("screens", f"{block['name']}: nothing in the plan says what a person must be told, or a test must see: {line.partition(':')[2].strip()}")
                  for line in block["fields"].get("Told", []) if re.match(r"nothing\s*:\s*\S", line, re.I)]
        lines += [("screens", f"{block['name']}: no state lets the person do what the words tell them: {line.partition(':')[2].strip()}")
                  for line in block["fields"].get("Does", []) if re.match(r"cannot\s*:\s*\S", line, re.I)]
        for stage, text in lines:
            found.append((stage, text))
            alone.setdefault((stage, block["name"]), len(found) - 1)
    # One thing is counted once. A pick that does not hold, a package that does not install, a tool nothing installs and what a criterion's walk
    # cannot find go back by themselves; written under `## Goes back` as well (sessions with no text did), each was drawn and counted as two things. The line
    # written is kept, with the one it says again.
    for line in written_back(read_):
        stage, words = line.partition(":")[0].strip().lower(), line.partition(":")[2].strip()
        same = next((at for (where, name), at in alone.items() if where == stage and len(name) > 1 and re.search(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])", words, re.I)), None)
        if same is None:
            found.append((stage, words))
        else:
            found[same] = (found[same][0], f"{found[same][1]} Written besides: {words}")
    return found


def cell(text):
    return re.sub(r"\s+", " ", text).replace("|", "/").strip() or "-"


def drawing(read_):
    """The text of NNN_ready.md and the line said of it."""
    goes, found_stages, skipped = back(read_), stages(read_), skips(read_)
    facts, stacked = read_["facts"], {block["name"]: block for block in picks(read_)}
    given, none = design.homes(read_["designed"])
    shows, hidden = screens.shown(read_["screened"])
    ready = not goes or read_["skipped"]
    lines = ["# Skipped at the user's word" if read_["skipped"] else "# Ready" if ready else "# Not ready", "", STAMP % (read_["mark"], 0 if read_["skipped"] else len(goes)), "",
             "Drawn by script from every stage's drawing and the readiness. Nothing here is written by hand: what does not hold is changed at its own stage, and drawn again.", ""]
    if read_["skipped"]:
        lines += [next(line for line in read_["text"].splitlines() if answers.SKIPPED.match(line)), "",
                  "The plan was not read to its end. What follows is what the script finds by itself, and what was held before the skip.", ""]
    lines += ["## The stages", "", "| Stage | As it stands |", "|---|---|", *[f"| {name} | {cell(said)} |" for name, said, _done in found_stages], ""]
    every, wanted, walks = list(criteria(read_)), walked(read_), {block["name"]: block for block in read_["walks"]}
    lines += ["## Each criterion, its home and where it is shown", "", "| Criterion | Home | Shown by |", "|---|---|---|"]
    for name in every:
        lines.append(f"| {name} | {', '.join(given.get(name, [])) or cell('none: ' + none.get(name, 'not said'))} | "
                     f"{', '.join(shows.get(name, [])) or cell('not shown: ' + hidden.get(name, 'not said'))} |")
    lines += ["", "## Each pick, and the earlier words it is held against", ""]
    blocks = {block["name"]: block for block in read_["blocks"]}
    if stacked and read_["blocks"]:
        lines += ["| Pick | For | Nearest | Holds | Installs |", "|---|---|---|---|---|"]
        for name, pick in stacked.items():
            block = blocks.get(name, {"fields": {}})
            lines.append(f"| {name}: {cell(one(pick, 'Pick'))} | {cell(one(pick, 'For'))} | {cell('; '.join(block['fields'].get('Nearest', [])))} | "
                         f"{cell(one(block, 'Holds'))} | {cell(one(block, 'Installs'))} |")
    else:
        lines.append("None held." if stacked else "The stack has no pick.")
    lines += ["", "## Each row the build is handed, walked as its test would be written", ""]
    if wanted:
        lines += ["| Row | Given | Told | Does |", "|---|---|---|---|"]
        for name in wanted:
            block = walks.get(name, {"fields": {}})
            lines.append(f"| {name} | {cell(one(block, 'Given'))} | {cell('; '.join(block['fields'].get('Told', [])))} | {cell('; '.join(block['fields'].get('Does', [])))} |")
    else:
        lines.append("None walked: the slice has no screen, or its screens were skipped.")
    lines += ["", "## What the check command needs, and what installs it", ""]
    lines += [f"- {line.lstrip('-* ')}" for _how, _words, line in needs(read_).values()] or ["Nothing named."]
    lines += ["", "## Known and left open", ""]
    known = [f"- skipped at the user's word: {name}" for name in skipped]
    known += [f"- an open fact, left open: {block['name']} ({block['title']}): {openfacts.one(block, 'Either way')}" for block in facts["blocks"] if openfacts.one(block, "Result").lower() == "open"]
    known += [f"- a version no page says: {block['name']} ({one(block, 'Pick')} {one(block, 'Version')})" for block in stack.not_read(read_["stacked"]) if block["name"] in stacked]
    known += [f"- assumed of a pick and not known: {name} ({one(pick, 'Pick')}): {one(pick, 'Either way')}" for name, pick in stacked.items() if re.search(r"\bunknown\s*:", one(pick, "Meets"), re.I)]
    known += [f"- a pick nothing earlier speaks of: {name}: {line}" for name in stacked for thing, _quotes, line in held(read_, blocks.get(name, {"fields": {}})) if thing is None]
    known += [f"- on the machine and not installed by the install command, so CI installs it too: {name}" for name, (how, _words, _line) in needs(read_).items() if how == "machine"]
    if read_["skipped"]:
        known += [f"- does not hold, and accepted with the skip: {stage}: {text}" for stage, text in goes]
    lines += known or ["Nothing."]
    lines += ["", "## Goes back", ""]
    lines += ["Nothing."] if ready else [f"- {stage}: {text}" for stage in BACK for each, text in goes if each == stage]
    ids = answers.load(read_["folder"])[3]
    settled = len({name for answer in facts["answers"] for name in answers.settles(answer, ids)[0]})
    said = (f"{'ready' if ready else 'NOT READY'}: {len(found_stages)} stages drawn as they stand, {len(skipped)} skipped; {settled} questions settled by {len(facts['answers'])} answers; "
            f"{len(every)} criteria, each with its home and where it is shown, {len([name for name in wanted if name in walks])} rows walked as their test would be written; {len(stacked)} picks held against what was settled before, "
            f"{sum(1 for block in read_['blocks'] if re.match(r'no', one(block, 'Holds'), re.I))} not holding; {len(needs(read_))} things the check command needs; "
            f"{0 if read_['skipped'] else len(goes)} go back to an earlier stage" + (f" ({', '.join(dict.fromkeys(stage for stage, _text in goes))})" if goes and not read_["skipped"] else ""))
    if read_["skipped"]:
        said = (f"skipped at the user's word: {len([name for name in stacked if name in blocks])} of {len(stacked)} picks were held against what was settled before; "
                f"{len(goes)} things do not hold, and are drawn as known and accepted; {len([name for name in wanted if name in walks])} of {len(wanted)} rows were walked")
    return "\n".join(lines) + "\n", said


def state(folder):
    read_ = load(folder)
    if read_["document"] is None:
        return "none"
    text = read_["ready"].read_text(encoding="utf-8") if read_["ready"].is_file() else ""
    match = re.search(r"<!-- drawn from: " + read_["mark"] + r"; back: (\d+) -->", text)
    if match:
        return f"drawn, {match.group(1)} back"
    if text:
        return "stale: a drawing of an earlier stage, or the readiness, changed after it was drawn"
    wanted = [block["name"] for block in picks(read_)] + list(walked(read_))
    written = {block["name"] for block in read_["blocks"] + read_["walks"]}
    given, tools_ = needs(read_), tools(read_)
    installed = [name for name in tools_ if any(name in each or each in name for each in given)]
    return f"written {len([name for name in wanted if name in written]) + len(installed)} of {len(wanted) + len(tools_)}"


def keep(read_, text, said, out):
    try:
        read_["ready"].write_text(text, encoding="utf-8", newline="\n")
    except OSError as error:
        print(f"drawn, and not written ({read_['ready']}: {error.strerror}): {said}. Say so; do not write it by hand.", file=out)
        return 0
    print(f"drawn: {read_['ready']}: {said}", file=out)
    return 0


def short(text, most=170):
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= most else text[:most].rstrip() + "..."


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
    read_ = load(folder)
    found_stages = stages(read_)
    waits = [(name, said) for name, said, done in found_stages if not done]
    if waits:
        print("The plan is not read as a whole while a stage is not drawn as its documents stand, or still has something waiting or going back. First:", file=out)
        for name, said in waits:
            print(f"- {name}: {said}", file=out)
        return 1
    if command == "next":
        many = int(arguments[2]) if len(arguments) > 2 else 60
        wrong = list(dict.fromkeys(broken(read_)))
        print("Every stage is drawn as its documents stand: " + "; ".join(f"{name}: {said}" for name, said, _done in found_stages), file=out)
        if skips(read_):
            print("Skipped at the user's word, and not read here: " + ", ".join(skips(read_)), file=out)
        print(f"\n{len(wrong)} things do not hold in the plan as it stands. Each goes back to the stage whose it is, by the drawing; none is changed from here:", file=out)
        for stage, text in wrong:
            print(f"- {stage}: {text}", file=out)
        found, left, lacking = problems(read_) if read_["document"] and not read_["skipped"] else ([], [block["name"] for block in picks(read_)], list(tools(read_).values()))
        known, stacked = texts(read_), {block["name"]: block for block in picks(read_)}
        print(f"\n{len(stacked) - len(left)} of {len(stacked)} picks of the stack are held against what was settled before them; {len(left)} are left.", file=out)
        if left:
            listed = limits(read_)
            print("Every pick is held against the requirements' limits: " + ("; ".join(f"limit {number}: {short(line, 120)}" for number, line in enumerate(listed, 1)) if listed else "none is stated"), file=out)
            decided = [f"{block['name']}: {short(block['title'] + ': ' + one(block, 'Says'), 150)}" for block in read_["stacked"]["design"] if block["letter"] == "D"]
            print("And against the design's decisions, listed again under a pick where one names what the pick is for: " + ("; ".join(decided) if decided else "it has none"), file=out)
        # A pick last said not to hold is listed again: its stage may have changed it since, and nothing else says which picks did (the pilot's case of
        # the return: with every pick held, `next` listed none, and the block that said `no` of a pick since put right was drawn again as it was).
        again = [block["name"] for block in read_["blocks"] if block["name"] in stacked and block["name"] not in left
                 and (re.match(r"no\b", one(block, "Holds"), re.I) or re.match(r"no\b", one(block, "Installs"), re.I))] if not read_["skipped"] else []
        if again:
            print(f"\nSaid not to hold when the readiness was last written: {', '.join(again)}. Each is held again from the pick as the stack has it now: where the "
                  "stack was changed since, its block here is written again; where it was not, it stands and goes back.", file=out)
        shown = 0
        for name in [*again, *left]:
            if shown >= many and name in left:
                print(f"and {len(left) - left.index(name)} more picks: hold these, then ask again.", file=out)
                break
            pick = stacked[name]
            print(f"- {name}: {one(pick, 'Pick')} ({one(pick, 'Kind')}, for {one(pick, 'For')}). {short(pick['title'], 120)}. "
                  + (f"Because: {short(one(pick, 'Because'), 300)} " if name in again else "") + f"Gives up: {short(one(pick, 'Gives up'), 160)}", file=out)
            says = {answer["name"]: f"{answer['title']}: {one(answer, 'Says')}" for answer in read_["facts"]["answers"]}
            for each in against(read_, pick):
                print(f"    {each}: {short(says.get(each) or known.get(each, ''))}", file=out)
                shown += 1
            if one(pick, "Kind").lower().startswith("package"):
                rule = next((one(block, "Safe by default") for block in stacked.values() if "packages" in one(block, "For")), "")
                print(f"    installs under: {stack.lines_of(read_['stacked']['sections'].get('commands', []), 'install')}; the rule: {short(rule, 260)}", file=out)
        if lacking:
            print("\nNamed by the checks, with no line under `## Check needs` (what installs each; and add anything else the check command runs: a browser's "
                  "libraries, a scanner): " + ", ".join(lacking), file=out)
            print("    install: " + stack.lines_of(read_["stacked"]["sections"].get("commands", []), "install"), file=out)
            print("    check: " + stack.lines_of(read_["stacked"]["sections"].get("commands", []), "check"), file=out)
            print("    the machine: " + " ".join(read_["stacked"]["sections"].get(stack.MACHINE, [])), file=out)
        wanted = walked(read_)
        unwalked = walk_problems(read_)[1] if read_["document"] and not read_["skipped"] else list(wanted)
        if wanted:
            words, drawn, hidden = handed(read_), states(read_), screens.shown(read_["screened"])[1]
            print(f"\n{len(wanted) - len(unwalked)} of {len(wanted)} rows the build is handed (each criterion, and each answer the design gives a home) are walked "
                  f"as their test would be written; {len(unwalked)} are left. For each: how what it starts from comes to be there, the words that tell the person "
                  "(or how a test sees it where no state shows it), and what those words tell them to do:", file=out)
            for name in unwalked[:many]:
                print(f"- {name}: {short(words[name][0], 200)}", file=out)
                print(f"    home: {', '.join(words[name][1]) or 'none'}", file=out)
                if not wanted[name]:
                    print("    no state shows it" + (f" (the screens say: {short(hidden[name], 160)})" if hidden.get(name) else ""), file=out)
                for at in wanted[name]:
                    page = page_of(read_, drawn[at])
                    print(f"    shown by {at} ({short(drawn[at]['title'], 60)}): says " + ("; ".join(f'"{each}"' for each in screens.sentences(drawn[at])) or "nothing")
                          + (f"; on its page: " + ("; ".join(f'"{each}"' for each in actions(page)) or "nothing to press or fill") if page else ""), file=out)
            if len(unwalked) > many:
                print(f"and {len(unwalked) - many} more rows: walk these, then ask again.", file=out)
        if found:
            print("\nNot holding in the readiness as written:\n" + "\n".join(found), file=out)
        return 0
    if read_["document"] is None:
        print("no readiness yet: write NNN_readiness.md in the slice's folder, NNN the next number there", file=out)
        return 1
    if not read_["skipped"]:
        found, left, lacking = problems(read_)
        if left:
            found.append(f"{len(left)} picks of the stack are held against nothing yet ({', '.join(left)}): `next` lists what each is held against")
        unwalked = walk_problems(read_)[1]
        if unwalked:
            found.append(f"{len(unwalked)} rows the build is handed are walked by no block yet ({', '.join(unwalked)}): `next` lists each with its home and the states that show it")
        if lacking:
            found.append(f"`## Check needs` has no line for {', '.join(lacking)}: what the one check command needs is installed by the install command, or is said not to be")
        if found:
            print("\n".join(found), file=out)
            return 1
    text, said = drawing(read_)
    return keep(read_, text, said, out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
