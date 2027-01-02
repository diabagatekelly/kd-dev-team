#!/usr/bin/env python3
"""The core of a slice: the rules that make it right or wrong, the owner's tie-breakers, and the prototype they clicked through.

A session writes `NNN_core.md` in the slice's folder, and the prototype's pages in `NNN_core/` beside it:

    ## R1: <the rule, in one sentence a builder could build from>
    Wrong result: <what the person would get if it were wrong>
    From: <the criterion or requirement it serves, by its name>
    Worked: <what kind of row of the owner's data it was tried on, and what came out>   (or `No data: <why>`)
    Again: <what the person gets when the rule meets the same thing a second time>      (or `Again: once only: <why nothing reaches it twice>`)
    Read as: one reading

    ## Tie-breakers
    - <a sentence> (the user, DATE: "their words")         (or the one line `None (the user, DATE: "their words")`)

    ## Prototype
    - 01-start.html
    - 02-result.html
    Seen: (the user, DATE: "their words, naming what they looked at")

Usage:
    python3 -I core.py draw SLICE     refuse what does not hold; else write NNN_cored.md beside it
    python3 -I core.py state SLICE    none | written | drawn | stale

The pages are shown with `screens/show.py start SLICE`. Nothing here judges what a rule says: only that each rule has
its parts, that what it serves is named in the slice or the requirements, that the owner's words are theirs and dated,
and that the prototype is plain pages, each reached by a link.

No model, no cost.
"""
import datetime
import html.parser
import importlib.util
import pathlib
import re
import sys
import urllib.parse

_spec = importlib.util.spec_from_file_location("questions", pathlib.Path(__file__).resolve().parent.parent / "questions" / "questions.py")
questions = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(questions)

FIELDS = ("Wrong result", "From", "Worked", "No data", "Again", "Read as")
ONE = "one reading"
STAMP = "<!-- drawn from: %s -->"
# The owner's dated words, as every stage records them (`openfacts.BY_THE_USER`), with the date and the words taken out to be checked.
BY_THE_USER = re.compile(r"\(the user, ([^:]*): \"(.*)\"\)\s*$")
POSTS = re.compile(r"<form\b[^>]*\bmethod\s*=\s*[\"']?\s*post\b", re.I)
NONE = re.compile(r"^[-*]?\s*none\s*\(the user\b", re.I)
SAID = 'the owner\'s own dated words: (the user, YYYY-MM-DD: "their words")'


def find(folder):
    """The slice's core document, where its drawing goes and the prototype's folder, each a path or None."""
    folder = pathlib.Path(folder).resolve()
    written = sorted(folder.glob("[0-9]*_core.md"))
    if not written:
        return None, None, None
    number = written[-1].name.split("_")[0]
    return written[-1], written[-1].with_name(f"{number}_cored.md"), folder / f"{number}_core"


def pages_of(prototype):
    """The prototype's pages, by name, in the order the stage script reads them (`LC_ALL=C ls *.html`)."""
    return sorted(path.name for path in prototype.glob("*.html") if path.is_file()) if prototype is not None and prototype.is_dir() else []


def mark(document, prototype):
    """One mark of the core document and every page of the prototype as they stand: `cat` of them, through `cksum`."""
    data = document.read_bytes() if document is not None and document.is_file() else b""
    return str(questions.cksum(data + b"".join((prototype / name).read_bytes() for name in pages_of(prototype))))


def read(text):
    """(the rules as written: [{name, sentence, line, fields {name: value}}], {section heading in lower case: (its line, [its lines])})."""
    rules, sections, current, last, section = [], {}, None, None, None
    for number, line in enumerate(text.splitlines(), 1):
        head = re.match(r"##\s+(R\d+)\b\s*:?\s*(.*)$", line)
        if head:
            current = {"name": head.group(1), "sentence": head.group(2).strip(), "line": number, "fields": {}}
            rules.append(current)
            last, section = None, None
            continue
        if line.startswith("#"):
            other = re.match(r"##\s+(.*?)\s*$", line)
            current, last = None, None
            section = sections.setdefault(other.group(1).lower(), (number, [])) if other else None
            continue
        if current is None:
            if section is not None:
                section[1].append(line)
            continue
        field = re.match(r"(" + "|".join(FIELDS) + r")\s*:\s*(.*)$", line)
        if field:
            current["fields"][field.group(1)] = field.group(2).strip()
            last = field.group(1)
        elif line.strip() and last is not None and line[:1] in " \t":
            current["fields"][last] = (current["fields"][last] + " " + line.strip()).strip()   # a value carried on to the next line
    return rules, sections


def owners_words(text, today):
    """Why the text is not the owner's dated words, or None where it is: `(the user, YYYY-MM-DD: "...")` at its end."""
    found = BY_THE_USER.search(text)
    if not found:
        return f"it does not end in {SAID}"
    try:
        date = datetime.date.fromisoformat(found.group(1).strip())
    except ValueError:
        return f"'{found.group(1)}' is no date: it is written YYYY-MM-DD, the day the owner said it"
    if date > today:
        return f"{date.isoformat()} is after today ({today.isoformat()}): it is the day the owner said it"
    if not found.group(2).strip():
        return "the quoted words are empty: they are the owner's own words, as they said them"
    return None


def names(slice_read):
    """What a rule may serve: the slice's criteria (`item / n`), its items, and the requirements by their names, in lower case."""
    own = questions.criteria(slice_read["slice"])
    found = {name.lower() for name in own} | {name.split(" / ")[0].lower() for name in own}
    requirements = sorted(pathlib.Path(slice_read["folder"]).resolve().parent.glob("[0-9]*_requirements.md"))
    if requirements:
        text = requirements[-1].read_text(encoding="utf-8", errors="replace")
        found |= {name.strip().lower() for name in re.findall(r"^\s*[-*]\s+(?:\[[ xX]\]\s+)?\*\*([^*]+)\*\*", text, re.M)}
    return found


class Links(html.parser.HTMLParser):
    """The places a page's `<a href>` points to."""

    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attributes):
        if tag == "a":
            self.found += [value for name, value in attributes if name == "href" and value]


def reached(page_name, text):
    """The pages of the same folder a page links to, by name."""
    parser = Links()
    try:
        parser.feed(text)
    except Exception:   # a page the parser cannot read links nothing: what it fails on is the page's to put right, and is said as unreached
        return set()
    found = set()
    for href in parser.found:
        parts = urllib.parse.urlsplit(href)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        path = pathlib.PurePosixPath(urllib.parse.unquote(parts.path))
        if len(path.parts) == 1 or (len(path.parts) == 2 and path.parts[0] == "."):
            found.add(path.name)
    return found - {page_name}


def problems(rules, sections, slice_read, prototype, today):
    """Every reason the core cannot be drawn, a line each; none when it holds."""
    found = []
    known = names(slice_read)
    if not rules:
        found.append("no rule: each is a block `## R1: <the rule, in one sentence a builder could build from>`, with `Wrong result:`, `From:`, "
                     "`Worked:` (or `No data: <why>`), `Again:` and `Read as:` under it")
    seen = set()
    for rule in rules:
        name, fields = rule["name"], rule["fields"]
        say = lambda words: found.append(f"{name} (line {rule['line']}): {words}")   # noqa: E731
        if name in seen:
            say("this name is used twice: each rule has its own number")
        seen.add(name)
        if not rule["sentence"]:
            say(f"the rule has no sentence: `## {name}: <the rule, in one sentence a builder could build from>`")
        for field, what in (("Wrong result", "what the person would get if it were wrong"), ("From", "the criterion or requirement it serves, by its name"),
                            ("Read as", f"`{ONE}`, once a reader who has seen nothing else could build only one thing from the sentence")):
            if not fields.get(field):
                say(f"no `{field}:`: it says {what}")
        if not fields.get("Worked") and "No data" not in fields:
            say("neither `Worked:` nor `No data:`: where the owner has real data the rule is tried on it now, and what kind of row was tried and what came out "
                "is written (never a real value); where there is none, `No data: <why>`")
        elif "No data" in fields and not fields.get("Worked") and not fields["No data"]:
            say("`No data:` says why there is none")
        if not fields.get("Again"):
            # Two audits, 29 and 31 December 2026: every rule had been worked once, from nothing. The three gravest bugs found after delivery, and
            # three more, were of a rule meeting the same thing a second time; two were rules built as the plan wrote them.
            say("no `Again:`: the rule is worked a second time, as it was worked the first. Where something outside the product feeds what the rule reads, "
                "say what the person gets in each of these that can happen: the thing is made again (joined again, fetched again, sent twice); it was "
                "changed outside since, or by the person here; it was made outside and not kept here; the reply was lost. Where the person would get a "
                "wrong result as the sentence stands, the sentence changes or a rule is added. Where nothing can reach the rule twice: "
                "`Again: once only: <why>`")
        elif re.fullmatch(r"once only[.: ]*", fields["Again"].strip("`* ").lower()):
            say("`Again: once only:` says why nothing reaches the rule twice")
        said = fields.get("Read as", "")
        if said and said.strip(" .`*").lower() != ONE:
            say(f"`Read as:` gives a second reading ('{said[:80]}'): it still stands, so choose, and rewrite the sentence until only one is left; then it is "
                f"`Read as: {ONE}`. Where the choice is the owner's, ask them that one thing")
        source = fields.get("From", "").strip("`* ").lower()
        if source and not any(each in source for each in known):
            say(f"`From:` names nothing of the slice or the requirements ('{fields['From'][:60]}'): it names the criterion (`item / n`) or the requirement it serves, "
                f"by its name ({', '.join(sorted(known)) or 'the slice and the requirements name none yet'})")
    ties = sections.get("tie-breakers")
    if ties is None:
        found.append('no `## Tie-breakers`: the owner is asked once what wins when this slice\'s rules pull apart, and each answer is a line '
                     '`- <a sentence> (the user, YYYY-MM-DD: "their words")`; where they say nothing does, the one line `None (the user, YYYY-MM-DD: "their words")`')
    else:
        lines = [(ties[0] + place, line.strip()) for place, line in enumerate(ties[1], 1) if line.strip()]
        if not lines:
            found.append(f"Tie-breakers (line {ties[0]}): no line: each is `- <a sentence> (the user, YYYY-MM-DD: \"their words\")`, or the one line "
                         "`None (the user, YYYY-MM-DD: \"their words\")`")
        nones = [number for number, line in lines if NONE.match(line)]
        if nones and len(lines) > 1:
            found.append(f"Tie-breakers (line {nones[0]}): `None` is the one line of the section, or there are tie-breakers and no `None`")
        for number, line in lines:
            why = owners_words(line, today)
            if why:
                found.append(f"Tie-breakers (line {number}): {why}. A tie-breaker is the owner's answer, never one written for them")
    found += prototype_problems(sections.get("prototype"), prototype, today)
    return found


def prototype_problems(section, prototype, today):
    """What does not hold in the prototype's list, its pages and the record of the owner's look."""
    folder = f"{prototype.name}/" if prototype is not None else "the folder beside the document"
    if section is None:
        return [f"no `## Prototype`: the core flow as plain pages in {folder}, listed a line each (`- 01-start.html`), and the owner's look recorded under them: "
                f"`Seen: (the user, YYYY-MM-DD: \"their words, naming what they looked at\")`"]
    at, lines = section
    found = []
    listed = [re.sub(r"^[-*]\s+", "", line.strip()).strip("`* ") for line in lines if re.match(r"^\s*[-*]\s+\S", line)]
    seen = [line.strip()[5:].strip() for line in lines if line.strip().lower().startswith("seen:")]
    there = pages_of(prototype)
    if not listed:
        found.append(f"Prototype (line {at}): no page is listed: each page of {folder} the flow starts from is a line `- 01-start.html`")
    for name in listed:
        if name not in there:
            found.append(f"Prototype (line {at}): '{name}' is not a page in {folder}: a page is a file of HTML there, listed by its name")
    linked = set(listed)
    for name in there:
        text = (prototype / name).read_text(encoding="utf-8", errors="replace")
        linked |= reached(name, text)
        if "<script" in text.lower():
            found.append(f"{folder}{name}: it holds a script: a page of the prototype is plain, linked to the next by ordinary links, and runs nothing")
        if POSTS.search(text):
            found.append(f"{folder}{name}: it holds a form that posts: a page of the prototype goes to the next by an ordinary link, and sends nothing")
    for name in there:
        if name not in linked:
            found.append(f"{folder}{name}: no page and no line of the list reaches it by a link (`<a href=\"{name}\">`): link it from the step before it, or take it out")
    if not seen:
        found.append(f"Prototype (line {at}): no `Seen:`: the record that the owner looked is {SAID}. Your own look is no record")
    elif not seen[-1].lower().startswith("(the user"):
        found.append(f"Prototype (line {at}): `Seen:` is not {SAID}. The record of a look is the owner's words only: your own look is no record")
    else:
        why = owners_words(seen[-1], today)
        if why:
            found.append(f"Prototype (line {at}): `Seen:`: {why}. The record of a look is the owner's words only, naming what they looked at")
    return found


def drawing(rules, sections, prototype, stamp):
    """The text of NNN_cored.md: the rules, the tie-breakers and the prototype, as the builder is given them."""
    lines = ["# The core", "", STAMP % stamp, "", "Drawn by script from the core document and the prototype's pages. Nothing here is written by hand: "
             "change them and draw again.", "", "## Rules", ""]
    for rule in rules:
        fields = rule["fields"]
        lines += [f"- {rule['name']}: {rule['sentence']}", f"  Wrong result: {fields.get('Wrong result', '')}", f"  From: {fields.get('From', '')}",
                  f"  Worked: {fields['Worked']}" if fields.get("Worked") else f"  No data: {fields.get('No data', '')}", f"  Again: {fields.get('Again', '')}"]
    lines += ["", "## Tie-breakers", ""]
    lines += [line.strip() if line.strip().startswith(("- ", "* ")) else f"- {line.strip()}" for line in sections["tie-breakers"][1] if line.strip()]
    lines += ["", "## Prototype", ""]
    lines += [f"- {prototype.name}/{name}" for name in pages_of(prototype)]
    lines += [next(line.strip() for line in reversed(sections["prototype"][1]) if line.strip().lower().startswith("seen:")), ""]
    return "\n".join(lines)


def load(folder):
    document, cored, prototype = find(folder)
    rules, sections = read(document.read_text(encoding="utf-8")) if document else ([], {})
    return document, cored, prototype, rules, sections, mark(document, prototype)


def state(folder):
    document, cored, _prototype, _rules, _sections, stamp = load(folder)
    if document is None:
        return "none"
    if not cored.is_file():
        return "written"
    if (STAMP % stamp) in cored.read_text(encoding="utf-8"):
        return "drawn"
    return "stale: the core or a page of its prototype changed after the core was drawn"


def main(arguments, out=sys.stdout, today=None):
    if len(arguments) < 2 or arguments[0] not in ("draw", "state"):
        print(__doc__, file=out)
        return 2
    command, folder = arguments[0], arguments[1]
    if questions.absent(folder):
        print(questions.absent(folder), file=out)
        return 1
    if command == "state":
        print(state(folder), file=out)
        return 0
    document, cored, prototype, rules, sections, stamp = load(folder)
    if document is None:
        print("no core yet: write NNN_core.md in the slice's folder, NNN the next number there, and the prototype's pages in NNN_core/ beside it", file=out)
        return 1
    found = problems(rules, sections, questions.read_slice(folder), prototype, today or datetime.date.today())
    if found:
        print("\n".join(found), file=out)
        return 1
    text = drawing(rules, sections, prototype, stamp)
    ties = [line for line in sections["tie-breakers"][1] if line.strip()]
    said = (f"{len(rules)} rules, " + ("no tie-breaker, at the owner's word" if len(ties) == 1 and NONE.match(ties[0].strip())
                                       else f"{len(ties)} tie-breakers") + f", a prototype of {len(pages_of(prototype))} pages seen by the owner")
    try:
        cored.write_text(text, encoding="utf-8", newline="\n")
    except OSError as error:
        # A shell that may not write the project: the drawing is right, and is said not to be kept.
        print(f"drawn, and not written ({cored}: {error.strerror}): {said}. Say so; do not write it by hand.", file=out)
        return 0
    print(f"drawn: {cored}: {said}", file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
