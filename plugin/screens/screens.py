#!/usr/bin/env python3
"""The screens of a slice: what no state shows yet, what does not hold, and the drawing once all does.

Once for the project, a session writes `design-system.md` in the planning folder, with its page
`design-system.html` beside it there, and the user approves its direction:

    # Design system
    Platform: <where it runs and is used: a browser on a desk, a phone, both>
    Direction: <what it is meant to feel like>
    Not: <what it deliberately is not>
    Approved: <what they approved> (the user, DATE: "their words")

    ## Tokens
    | Token | Value | For |
    | colour-ink | #1a1a1a | body text |          a name begins with its kind: colour, type, space, radius, shadow, motion
    ## Pairs
    | Text | On | Use |
    | colour-ink | colour-paper | body |          body: 4.5 to 1 or more; large and non-text: 3 to 1 or more (computed here)
    ## Patterns
    - button: <how one is made of the tokens, and its states>          three or more
    ## None, deliberately
    - shadow: <why the product has none>           a kind with no token

For each slice, `NNN_screens.md` in its folder, and one page of HTML a state in the folder `NNN_screens/`:

    Part: C7                                        the design's part for what the person sees
    Own number: "24": <why this figure is the page's own words, the same whatever the data>     a line a figure, if any
    ## S1: <the state, as the person would say it>
    Screen: <the screen it is a state of>
    Shows: connection.pending, A12, T2, renew / 2   what settled before it shows: states, answers with a criterion, open facts, criteria
    Mockup: connecting.html
    Enters by: <what the person did, or what happened>
    Says: "<the words on the screen, as written there>"            one line a sentence that matters
    Announced: polite | assertive | no: <why nothing needs saying>
    Focus: <where the keyboard is once the state is entered>
    Leaves by: Try again -> S2; Close -> S1 | nothing: <why this is an end>
    Never empty: <why what can grow is never shown with nothing in it>      (on one state of a screen, if so)

    ## O1: <a decision of taste or of what the person is offered>
    Says: ...   Options: <one> | <another>   Recommended: ...   If left: ...   Harm: high | medium | low
    Decided: <the choice> (the user, DATE: "their words")

    ## Not shown        `- A14, renewal-payment.lost: <why no state of this slice shows it>`
    ## Goes back        `- design | answers | research | requirements | slice: <what the screens found that is theirs>`

A word of a page that is the product's data and not the page's own (a name, an amount, a day) is an example, marked
where it stands on the page and nowhere else: `<span data-example="the subscriber's name">Ada Reyes</span>`. `Says:`
gives the words as the page shows them. Every figure of a page's text is inside an example or declared the page's own
by its `Own number:` line. The drawing lists the examples, and the build hands each sentence to the tests with a place
for each.

A slice with nothing for a person to see: the file is one line, `No screen: <why>`.
A user who says to skip the stage: one line, `Skipped at the user's word, DATE: "their words"`.

Usage:
    python3 -I screens.py next SLICE [HOW-MANY]   what no state shows yet (sixty at a time), and what does not hold as written
    python3 -I screens.py draw SLICE     refuse what does not hold; else write NNN_screened.md beside it, and keep pictures of each page
    python3 -I screens.py look SLICE     keep pictures of each page, before the screens hold: changes nothing of the plan
    python3 -I screens.py state SLICE    none | written N of M | drawn, N waiting, N back | stale

A page is read as written, and at `draw` opened in this machine's own browser, 360 across, and measured as
drawn: what falls off the screen, text under the contrast it needs, text cut, a control too small to
press. Where the eye is when a message appears, and whether it looks right, nothing here checks: the
user sees the pages themselves (`show.py` beside this file). Once drawn, and at `look`, each page is
kept as two pictures for the session to look at, in no commit and among no planning document: the
whole page 360 across, and the same at twice the pixel density (720 across), where a small mark and
what is laid over it can be seen. They count nothing.

No model, no cost.
"""
import html.parser
import importlib.util
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

_spec = importlib.util.spec_from_file_location("design", pathlib.Path(__file__).resolve().parent.parent / "designing" / "design.py")
design = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(design)
openfacts, answers, questions = design.openfacts, design.answers, design.questions

KINDS = ("colour", "type", "space", "radius", "shadow", "motion")
USES = {"body": 4.5, "large": 3.0, "non-text": 3.0}
FIELDS = ("Screen", "Shows", "Mockup", "Enters by", "Says", "Announced", "Focus", "Leaves by", "Never empty",
          "Options", "Recommended", "If left", "Harm", "Decided")
FIELD = re.compile(r"(" + "|".join(sorted(FIELDS, key=len, reverse=True)) + r")\s*:\s*(.*)$")
BACK = ("design", "answers", "research", "requirements", "slice")
STAMP = "<!-- drawn from: %s; waiting: %d; back: %d -->"
NO_SCREEN = re.compile(r"^no screen\s*:\s*\S", re.I | re.M)
NARROW, MANY = 360, 20
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")
# A colour given by name or by function is one no token declares.
LOOSE = re.compile(r"\b(?:rgba?|hsla?)\([^)]*\)|(?<![-\w])(?:background(?:-color)?|color|border(?:-[a-z]+)*|outline(?:-color)?|fill|stroke)\s*:[^;}]*?"
                   r"\b(white|black|red|green|blue|gr[ae]y|yellow|orange|purple|pink|silver|navy|teal|maroon)\b", re.I)
CONTROLS = ("input", "select", "textarea")
UNLABELLED = ("hidden", "submit", "button", "reset", "image")
# Elements that sit inside a line of text: their words join the words beside them, as a browser draws them.
INLINE = {"a", "abbr", "b", "bdi", "bdo", "cite", "code", "data", "dfn", "em", "i", "kbd", "mark", "q", "s", "samp", "small", "span", "strong",
          "sub", "sup", "time", "u", "var"}
EXAMPLE = "data-example"
# What holds a sentence on a page, by the element it stands in: a test finds a heading, presses a button and follows a link. Words in no one of these are text.
HOLDERS = {**dict.fromkeys(("h1", "h2", "h3", "h4", "h5", "h6"), "heading"), "button": "button", "a": "link"}
OWN = re.compile(r'^Own number[ \t]*:[ \t]*"([^"\n]+)"[ \t]*:?[ \t]*(.*)$', re.M)
PURPOSE = "so that a test can put its own data in its place and no built file carries the example"
EXAMPLES_HEADING = "Examples on the pages"
EXAMPLES_SAID = "with each example as its place"


def kind_of(token):
    return "colour" if token.lower().startswith("color") else token.lower().split("-")[0]


def system(planning):
    """The project's design system as written: its lines above the first heading, its tokens, pairs and other sections; None with no file."""
    path = pathlib.Path(planning) / "design-system.md"
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    head, sections, current = {}, {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            current = sections.setdefault(line[3:].strip().lower(), [])
        elif current is not None:
            if line.strip():
                current.append(line.strip())
        elif re.match(r"[A-Z][a-z]+\s*:", line):
            head[line.partition(":")[0].strip()] = line.partition(":")[2].strip()
    rows = lambda name: [cells for cells in (questions.cells_of(line) for line in sections.get(name, []) if line.startswith("|"))   # noqa: E731
                         if cells and not set("".join(cells)) <= set("-: ")][1:]
    tokens = {cells[0].strip("` "): cells[1].strip("` ") for cells in rows("tokens") if len(cells) >= 2}
    pairs = [(cells[0].strip("` "), cells[1].strip("` "), cells[2].strip("` ").lower()) for cells in rows("pairs") if len(cells) >= 3]
    page = path.with_suffix(".html")
    return {"path": path, "bytes": path.read_bytes() + (page.read_bytes() if page.is_file() else b""), "head": head, "sections": sections, "tokens": tokens, "pairs": pairs}


def rgb(value):
    """(r, g, b) of a colour written #rgb or #rrggbb (a fourth pair, its opacity, is not read); None otherwise."""
    match = re.fullmatch(r"#([0-9a-fA-F]{3,8})", value.strip())
    if not match or len(match.group(1)) not in (3, 4, 6, 8):
        return None
    digits = match.group(1)
    if len(digits) in (3, 4):
        digits = "".join(each * 2 for each in digits)
    return tuple(int(digits[at:at + 2], 16) for at in (0, 2, 4))


def ratio(one_, other):
    """The contrast of two colours as the accessibility guidelines compute it, 1 to 21."""
    def light(colour):
        parts = [each / 255 for each in colour]
        r, g, b = (each / 12.92 if each <= 0.03928 else ((each + 0.055) / 1.055) ** 2.4 for each in parts)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    high, low = sorted((light(one_), light(other)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def system_problems(found_system):
    """Every reason the design system does not hold as written, a line each."""
    if found_system is None:
        return ["the project has no design system yet (`design-system.md` in the planning folder): it comes before any screen, once, and its direction is the user's to approve"]
    found, head, tokens = [], found_system["head"], found_system["tokens"]
    for field in ("Platform", "Direction", "Not"):
        if not head.get(field):
            found.append(f"the design system says its `{field}:`")
    kinds = {kind_of(name) for name in tokens}
    none = {kind_of(line.lstrip("-* ").partition(":")[0].strip()) for line in found_system["sections"].get("none, deliberately", []) if line.partition(":")[2].strip()}
    for name in tokens:
        if kind_of(name) not in KINDS:
            found.append(f"token '{name}' begins with its kind ({', '.join(KINDS)})")
    for kind in KINDS:
        if kind not in kinds and kind not in none:
            found.append(f"no token of kind {kind}: give one, or say under `## None, deliberately` why the product has none (`- {kind}: <why>`)")
    for name, value in tokens.items():
        if kind_of(name) == "colour" and rgb(value) is None:
            found.append(f"{name} is '{value}': a colour is written #rrggbb, so that its contrast can be computed")
    if not found_system["pairs"]:
        found.append("`## Pairs` names every colour of text with the colour it is read on (`| colour-ink | colour-paper | body |`): its contrast is computed from the tokens")
    for text, on, use in found_system["pairs"]:
        if text not in tokens or on not in tokens:
            found.append(f"the pair {text} on {on} names a token the system does not have")
        elif use not in USES:
            found.append(f"the pair {text} on {on} is for one of {', '.join(USES)}; it says '{use}'")
        elif rgb(tokens[text]) and rgb(tokens[on]) and ratio(rgb(tokens[text]), rgb(tokens[on])) < USES[use]:
            found.append(f"{text} on {on} is {ratio(rgb(tokens[text]), rgb(tokens[on])):.2f} to 1, under the {USES[use]:g} to 1 that {use} needs: change a colour, never the need")
    if len([line for line in found_system["sections"].get("patterns", []) if re.match(r"[-*]\s*\S+.*:\s*\S", line)]) < 3:
        found.append("`## Patterns` says how the things every screen is made of are made of the tokens (`- button: ...`), three or more, each with its states")
    shown = found_system["path"].with_suffix(".html")
    if not shown.is_file():
        found.append(f"`{shown.name}` beside the system is the page the user approves: the direction applied to this product's own things")
    else:
        page = Page(shown.read_text(encoding="utf-8", errors="replace"))
        lacks = [what for what, there in (("a button", page.buttons), ("a field with its label", page.controls), ("a message of something done (`role=\"status\"`)", "status" in page.roles),
                                          ("a message of a failure (`role=\"alert\"`)", "alert" in page.roles),
                                          # Two audits, 29 and 31 December 2026: a button at work drawn as one that works, on every page, as the system had it.
                                          ("a button that is at work or cannot be pressed yet (`aria-busy=\"true\"`, `aria-disabled=\"true\"` or `disabled`), beside "
                                           "one that works", page.waiting)) if not there]
        if lacks:
            found.append(f"`{shown.name}`, the page the user approves, shows no {', no '.join(lacks)}: what they have not seen they have not approved, "
                         "and every screen is made of these. Add them, show the page again, and ask")
    if not head.get("Approved"):
        found.append("the direction is the user's: show it to them (the page beside the system, opened in their own browser), ask once, and record "
                     '`Approved: <what> (the user, YYYY-MM-DD: "their words")`')
    elif not openfacts.BY_THE_USER.search(head["Approved"]):
        found.append('Approved ends with who said it, when and in which words: (the user, YYYY-MM-DD: "their words")')
    return found


class Page(html.parser.HTMLParser):
    """A page of HTML as written: what a reader of the markup can tell of it."""
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.lang = self.viewport = self.title = False
        self.headings, self.styles, self.words, self.outside, self.unnamed, self.pictures, self.disabled, self.order, self.dressed = [], [], [], [], [], [], [], [], []
        self.controls, self.labels_for, self.live, self.growing, self.labels, self._groups = [], set(), [], [], {}, 0
        self.first, self.header, self.buttons, self.roles, self.waiting = None, None, 0, set(), 0
        self.examples, self.nested, self._shown, self._example = [], False, [], None
        self.held = []          # each heading, button and link: {kind, first, after} where its words stand in `visible`, or {kind, words} of a button's value
        self._stack, self._skip = [], 0
        self.feed(text)
        self.close()
        if self._example is not None:
            self._marked()
        self.text = " ".join("".join(self.words).split())
        self.visible, self.spans = self._drawn()
        for control in self.controls:
            control["label"] = control["label"] or self.labels.get(control["id"]) or (plain("".join(control["in"]["words"])) if control["in"] else "") or control["title"]

    def _apart(self):
        """What a browser does at an element that is not inside a line: the words before and after it are apart."""
        self.words.append(" ")
        for entry in self._stack:
            entry["text"].append(" ")
        if self._example is not None:
            self._example["text"].append(" ")
        else:
            self._shown.append(("text", " "))

    def _marked(self):
        """An example closed: its words, as the page shows them, and what it stands for."""
        value = plain("".join(self._example["text"]))
        self._shown.append(("example", len(self.examples)))
        self.examples.append({"value": value, "stands for": plain(self._example["stands for"])})
        self._example = None

    def _drawn(self):
        """(the page's text as a person reads it, attributes left out; [(start, end, the example's number)] where each example stands in it)."""
        out, spans = "", []
        for kind, what in self._shown:
            if kind in ("open", "close"):
                self.held[what]["first" if kind == "open" else "after"] = len(out)
                continue
            if kind == "example":
                value = self.examples[what]["value"]
                spans.append((len(out), len(out) + len(value), what))
                out += value
                continue
            words = re.sub(r"\s+", " ", plain_marks(what))
            out += words.lstrip(" ") if not out or out.endswith(" ") else words
        return out.rstrip(" "), spans

    def handle_starttag(self, tag, attributes):
        given = {name: (value or "") for name, value in attributes}
        entry = {"tag": tag, "given": given, "text": [], "rows": 0}
        if tag not in INLINE:
            self._apart()
        if EXAMPLE in given and tag not in self.VOID:
            if self._example is not None:
                self.nested = True
            else:
                self._example = entry["example"] = {"stands for": given[EXAMPLE], "text": []}
        kind = HOLDERS.get(tag) or ("button" if tag == "input" and given.get("type", "").lower() in ("submit", "button", "reset") and given.get("value") else None)
        if kind:
            entry["held"] = len(self.held)
            self.held.append({"kind": kind, **({"words": plain(given["value"])} if tag == "input" else {}), **({"name": plain(given["aria-label"])} if given.get("aria-label") else {})})
            self._shown.append(("open", entry["held"]))
            if tag == "input":
                self._shown.append(("close", entry["held"]))
        hidden = "hidden" in given or re.search(r"display\s*:\s*none|visibility\s*:\s*hidden", given.get("style", ""))
        if tag == "html" and given.get("lang"):
            self.lang = True
        if tag == "meta" and given.get("name", "").lower() == "viewport":
            self.viewport = True
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        if given.get("style"):
            self.styles.append(given["style"])
        for name in ("src", "href"):
            if re.match(r"(https?:)?//", given.get(name, "")) and tag in ("script", "link", "img", "iframe", "source", "video", "audio"):
                self.outside.append(given[name])
        if tag == "img" and "alt" not in given:
            self.pictures.append(given.get("src", "an image"))
        if tag == "label" and given.get("for"):
            self.labels_for.add(given["for"])
        if tag == "label":
            entry["words"] = []
        if tag == "fieldset":
            self._groups += 1
            entry["group"] = self._groups
        if tag in CONTROLS and given.get("type", "").lower() not in UNLABELLED:
            wrapping = [each for each in self._stack if each["tag"] == "label"]
            self.controls.append({"id": given.get("id"), "named": bool(given.get("aria-label") or given.get("aria-labelledby") or given.get("title")),
                                  "wrapped": bool(wrapping), "what": given.get("name") or given.get("id") or tag, "label": plain(given.get("aria-label", "")),
                                  "title": plain(given.get("title", "")), "in": wrapping[-1] if wrapping else None,
                                  "group": next((each["group"] for each in reversed(self._stack) if "group" in each), 0)})
        if ("onclick" in given or given.get("role") in ("button", "link")) and tag not in ("button", "a", "input", "select", "textarea", "summary"):
            self.dressed.append(tag)
        if "disabled" in given:
            self.disabled.append(given.get("id") or given.get("name") or tag)
        if given.get("tabindex", "").lstrip("-").isdigit() and int(given["tabindex"]) > 0:
            self.order.append(given["tabindex"])
        if given.get("role") in ("status", "alert", "log") or given.get("aria-live") in ("polite", "assertive"):
            entry["live"] = {"hidden": bool(hidden), "text": entry["text"]}
            self.live.append(entry["live"])
        if tag == "table" or "data-many" in given:
            entry["grows"] = True
        for each in self._stack:
            if each.get("grows") and (tag == "tr" and any(inner["tag"] == "tbody" for inner in self._stack) or "data-row" in given
                                      or (tag == "li" and each is self._stack[-1])):
                each["rows"] += 1
                break
        for name in ("aria-label", "alt", "placeholder", "value", "title"):
            if given.get(name) and tag != "meta":
                self.words.append(f" {given[name]} ")
        if tag in ("script", "style"):
            self._skip += 1
        if tag not in self.VOID:
            self._stack.append(entry)
        elif tag == "input" and given.get("type", "").lower() in ("submit", "button", "reset") and not (given.get("value") or given.get("aria-label")):
            self.unnamed.append("a button")

    def handle_endtag(self, tag):
        if tag not in INLINE:
            self._apart()
        while self._stack:
            entry = self._stack.pop()
            if entry["tag"] in ("script", "style"):
                self._skip -= 1
            if entry.get("example") is not None and entry["example"] is self._example:
                self._marked()
            if "held" in entry:
                self._shown.append(("close", entry["held"]))
            said = " ".join("".join(entry["text"]).split())
            if entry["tag"] in ("button", "a") and not (said or entry["given"].get("aria-label") or entry["given"].get("aria-labelledby") or entry["given"].get("title")):
                self.unnamed.append("a link" if entry["tag"] == "a" else "a button")
            if entry["tag"] == "label" and entry["given"].get("for"):
                self.labels.setdefault(entry["given"]["for"], plain("".join(entry["words"])))
            if entry["tag"] == "title" and said:
                self.title = True
            if entry["tag"] == "h1" and self.first is None:
                self.first = said
            if entry["tag"] == "header" and self.header is None:
                self.header = said
            if entry["tag"] == "button" or (entry["tag"] == "a" and "button" in entry["given"].get("class", "")):
                self.buttons += 1
                given_ = entry["given"]
                self.waiting += "disabled" in given_ or given_.get("aria-busy", "").lower() == "true" or given_.get("aria-disabled", "").lower() == "true"
            if entry["given"].get("role"):
                self.roles.add(entry["given"]["role"])
            if entry.get("grows"):
                self.growing.append(entry["rows"])
            if entry["tag"] == tag:
                break

    def handle_data(self, data):
        if self._stack and self._stack[-1]["tag"] == "style":
            self.styles.append(data)
        if self._skip:
            return
        data = data if data.strip() else " "       # a space between two words inside a line keeps them apart
        self.words.append(data)
        for entry in self._stack:
            entry["text"].append(data)
        inside = False      # a label's words are its own, not those of the field inside it (a list's options)
        for entry in reversed(self._stack):
            inside = inside or entry["tag"] in ("select", "textarea")
            if entry["tag"] == "label" and not inside:
                entry["words"].append(data)
        if self._example is not None:
            self._example["text"].append(data)
        else:
            self._shown.append(("text", data))


def plain_marks(text):
    return text.replace("’", "'").replace("“", '"').replace("”", '"')


def plain(text):
    return " ".join(plain_marks(text).split())


def page_problems(page, colours):
    """Every reason a page does not hold as written; `colours` the values of the system's colour tokens, in lower case."""
    found = []
    style = "\n".join(page.styles)
    if not page.lang:
        found.append("`<html lang=...>` says which language it is in: a screen reader reads it in the wrong voice otherwise")
    if not page.viewport:
        found.append("no `<meta name=\"viewport\" ...>`: on a phone the page is drawn as a desk's and shrunk")
    if not page.title:
        found.append("no `<title>`: it is what a person hears first and sees on the tab")
    if page.headings.count(1) != 1:
        found.append(f"{page.headings.count(1)} first headings (`<h1>`): a page has one, saying where the person is")
    for before, after in zip(page.headings, page.headings[1:]):
        if after > before + 1:
            found.append(f"a heading of level {after} follows one of level {before}: no level is passed over")
            break
    for control in page.controls:
        if not (control["named"] or control["wrapped"] or (control["id"] and control["id"] in page.labels_for)):
            found.append(f"'{control['what']}' has no label: a `<label for=...>` in words, never a placeholder alone")
    labelled = {}
    for control in page.controls:
        if control["label"]:
            labelled.setdefault((control["group"], control["label"]), []).append(control)
    for (_group, label), these in labelled.items():
        if len(these) > 1:
            found.append(f"{'two' if len(these) == 2 else len(these)} fields are labelled '{label}': a person and a test cannot tell them apart; each has its own label")
    for each in dict.fromkeys(page.unnamed):
        found.append(f"{each} has no words: a picture alone says nothing to someone who cannot see it (`aria-label`, or words)")
    for each in page.pictures:
        found.append(f"'{each}' has no `alt`: what it shows in words, or `alt=\"\"` when it is decoration")
    for each in page.disabled:
        found.append(f"'{each}' is `disabled`: the keyboard cannot reach it and nothing says why. `aria-disabled=\"true\"`, with the reason in words beside it")
    for each in dict.fromkeys(page.dressed):
        found.append(f"a `<{each}>` is made to act as a button or a link: the keyboard never reaches it. What can be pressed is a `<button>`; what leads somewhere is an `<a href>`")
    if page.order:
        found.append(f"`tabindex=\"{page.order[0]}\"`: the keyboard follows the order of the page; a number above 0 breaks it")
    if re.search(r"outline\s*:\s*(none|0)\b", style) and not re.search(r":focus(-visible)?[^{]*\{[^}]*(outline|box-shadow|border)[^}]*\}", style.replace("outline: none", "").replace("outline:none", "")):
        found.append("`outline: none` with nothing in its place: where the keyboard is must be seen (`:focus-visible` with an outline of the system's)")
    for each in page.outside[:1]:
        found.append(f"it loads {each[:60]}: a page of the plan stands alone, fonts and styles inside it, and nothing is fetched")
    wide = [int(each) for each in re.findall(r"(?<![-\w])(?:min-)?width\s*:\s*(\d+)px", re.sub(r"@media[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", style)) if int(each) > NARROW]
    if wide:
        found.append(f"a width of {wide[0]}px is fixed: at {NARROW}px across it falls off the screen. A most (`max-width`), or a share of the space")
    used = {each.lower() for each in HEX.findall(style)}
    full = {("#" + "".join(digit * 2 for digit in each[1:])) if len(each) in (4, 5) else each for each in used}
    stray = sorted(each for each in full if each[:7] not in colours)
    if stray:
        found.append(f"{', '.join(stray[:4])} {'is' if len(stray) == 1 else 'are'} no colour of the design system: a page uses its tokens, or the system gains one, with its pair")
    loose = LOOSE.search(style)
    if loose:
        found.append(f"'{loose.group(0)[:40]}': a colour is a token of the design system, written as its value (#rrggbb), never a name or a formula")
    return found


# Run inside the page once it is drawn 360 across; what it finds is handed to the page around it, which the browser prints.
MEASURE = r"""(function () {
  var out = [], W = window.innerWidth;
  function name(e) { return (e.tagName || "").toLowerCase() + (e.id ? "#" + e.id : "") + " '" + (e.textContent || e.value || "").trim().slice(0, 30) + "'"; }
  function rgb(s) { var m = s.match(/[\d.]+/g) || []; return m.map(Number); }
  function lum(c) { var p = c.slice(0, 3).map(function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]; }
  function back(e) { for (; e; e = e.parentElement) { var c = rgb(getComputedStyle(e).backgroundColor); if (c.length < 4 || c[3] > 0.99) return c; } return [255, 255, 255]; }
  function scrolls(e) { for (e = e.parentElement; e; e = e.parentElement) { var o = getComputedStyle(e).overflowX; if (o === "auto" || o === "scroll") return true; } return false; }
  var all = document.body.querySelectorAll("*");
  for (var i = 0; i < all.length; i++) {
    var e = all[i], s = getComputedStyle(e), r = e.getBoundingClientRect();
    if (s.display === "none" || s.visibility === "hidden" || !r.width) continue;
    if (r.right > W + 1 && !scrolls(e)) out.push("off|" + name(e) + "|" + Math.round(r.right));
    var own = Array.prototype.some.call(e.childNodes, function (n) { return n.nodeType === 3 && n.textContent.trim(); });
    if (own) {
      var f = rgb(s.color), b = back(e), hi = Math.max(lum(f), lum(b)), lo = Math.min(lum(f), lum(b)), ratio = (hi + 0.05) / (lo + 0.05);
      var size = parseFloat(s.fontSize), large = size >= 24 || (size >= 18.66 && parseInt(s.fontWeight, 10) >= 700);
      if (ratio < (large ? 3 : 4.5) || parseFloat(s.opacity) < 1) out.push("contrast|" + name(e) + "|" + ratio.toFixed(2) + (parseFloat(s.opacity) < 1 ? " dimmed to " + s.opacity : ""));
      if (e.scrollWidth > e.clientWidth + 1 && (s.overflowX === "hidden" || s.textOverflow === "ellipsis")) out.push("cut|" + name(e) + "|");
      out.push("size|" + name(e) + "|" + size);
    }
    if ((e.tagName === "INPUT" || e.tagName === "TEXTAREA") && e.value && e.type !== "hidden" && e.scrollWidth > e.clientWidth + 1) out.push("value|" + name(e) + "|" + e.value.length);
  }
  var can = document.body.querySelectorAll("button, a[href], input:not([type=hidden]), select, textarea, [tabindex]");
  for (var j = 0; j < can.length; j++) {
    var c = can[j], cs = getComputedStyle(c), cr = c.getBoundingClientRect();
    if (cs.display === "none" || !cr.width) continue;
    if (c.tagName !== "A" && (cr.height < 24 || cr.width < 24)) out.push("small|" + name(c) + "|" + Math.round(cr.width) + "x" + Math.round(cr.height));
  }
  var press = document.body.querySelectorAll("button, a.button, input[type=submit], input[type=button]"), works = {}, waits = [];
  for (var k = 0; k < press.length; k++) {
    var b = press[k], bs = getComputedStyle(b);
    if (bs.display === "none" || bs.visibility === "hidden" || !b.getBoundingClientRect().width) continue;
    var look = [bs.backgroundColor, bs.color, bs.borderTopColor, bs.borderTopStyle, bs.opacity, bs.textDecorationLine, bs.fontStyle].join(" ");
    var held = b.disabled || b.getAttribute("aria-busy") === "true" || b.getAttribute("aria-disabled") === "true";
    if (held) waits.push([b, look]); else works[look] = works[look] || b;
    var said = (b.textContent || b.value || "").trim();
    if (!/[A-Za-z0-9\u00C0-\uFFFF]{2}/.test(said.replace(/[\u2190-\u2BFF\u2700-\u27BF]/g, ""))) out.push("wordless|" + name(b) + "|");
  }
  for (var w = 0; w < waits.length; w++) if (works[waits[w][1]]) out.push("alike|" + name(waits[w][0]) + "|" + name(works[waits[w][1]]));
  parent.postMessage("KD-MEASURED " + W + " " + Math.ceil(document.documentElement.scrollHeight) + "|" + out.join("\n") + "\nKD-END", "*");
})();
"""
WRAP = ('<!doctype html><html><body style="margin:0"><iframe src="%s" style="width:360px;height:800px;border:0"></iframe>'
        '<script>addEventListener("message",function(e){var p=document.createElement("pre");p.textContent=e.data;document.body.appendChild(p);});</script></body></html>')
BROWSERS = ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome", "msedge", "microsoft-edge", "brave-browser",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
            "/Applications/Chromium.app/Contents/MacOS/Chromium", "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
            *(os.path.join(os.environ.get(root, ""), *where) for root in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")
              for where in (("Google", "Chrome", "Application", "chrome.exe"), ("Microsoft", "Edge", "Application", "msedge.exe")) if os.environ.get(root)))
MEASURED = {"off": "at 360 across {what} runs to {detail}: it falls off the screen, with nothing to scroll it by. A most (`max-width`), or a box of its own that scrolls",
            "contrast": "{what} is {detail} to 1 as drawn: text needs 4.5 (3 when large). Dimming a thing dims its words too",
            "cut": "{what} is cut where it does not fit: it wraps, or the box scrolls",
            "small": "{what} is {detail} as drawn: under 24 by 24, too small to press",
            "value": "{what} is drawn with a value of {detail} letters that its field cuts: the field holds the longest value it must take, or wraps",
            "alike": "{what}, which is at work or cannot be pressed, is drawn exactly as {detail}, which works: a person cannot tell which one answers. The "
                     "design system says how a button at work differs, and the page draws it so",
            "wordless": "{what} is a button with a mark and no word: a button says what it does in a word a person reads (a mark may stand beside it)"}
# Two products graded after delivery, 29 and 31 December 2026: of 55 bugs traced to the plan, 15 were built as the approved pages drew them,
# and the commonest were of a page enlarged: a field that cut a real value, sizes the browser's larger text did not grow, a list that ran
# sideways. Every reader of five slices saw one of them, and no build mended it, since the build matched its approved page.
TWICE = "--blink-settings=defaultFontSize=32,defaultFixedFontSize=26"
ENLARGED = {"off": "with the browser's text set twice as large, at 360 across {what} runs to {detail}: it falls off the screen. It wraps, or a box of its own scrolls",
            "cut": "with the browser's text set twice as large {what} is cut where it does not fit: it wraps, or the box scrolls",
            "value": "with the browser's text set twice as large {what} is drawn with a value of {detail} letters that its field cuts: the field grows with its text"}


def unmoved(normal, enlarged):
    """The text that stays the size it was when the browser's text is set twice as large: (how many, of how many, the first), from two measures of a page."""
    one_, two = ([each for each in measured if each[0] == "size"] for measured in (normal, enlarged))
    if len(one_) != len(two) or not one_:
        return None
    same = [before for before, after in zip(one_, two) if float(after[2] or 0) <= float(before[2] or 0) * 1.01]
    return (len(same), len(one_), same[0][1]) if same else None


def browser():
    """The browser pages are opened with: a command, None where there is none, or "none" where the user of this script says to open nothing."""
    named = os.environ.get("KD_BROWSER", "")
    if named:
        return named
    return next((found for found in (shutil.which(each) or (each if os.path.isfile(each) else None) for each in BROWSERS) if found), None)


def opened(path, command):
    """What a page shows once drawn 360 across: [(kind, what, detail)], or, when the browser did not open it, its last words."""
    return opened_long(path, command)[0]


def opened_long(path, command, twice=False):
    """(what `opened` gives, how long the page is drawn 360 across, or None where the browser did not say); `twice`, with the browser's own
    text size set twice as large, as a person who needs larger text sets it."""
    text = path.read_text(encoding="utf-8", errors="replace")
    script = "<script>" + MEASURE + "</script>"
    inner = text.replace("</body>", script + "</body>") if "</body>" in text else text + script
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        (folder / "page.html").write_text(inner, encoding="utf-8")
        (folder / "around.html").write_text(WRAP % "page.html", encoding="utf-8")
        try:
            said = subprocess.run([command, "--headless", "--disable-gpu", "--no-sandbox", "--virtual-time-budget=3000", "--window-size=800,900",
                                   *([TWICE] if twice else []), f"--user-data-dir={folder / 'profile'}", "--dump-dom", (folder / "around.html").as_uri()],
                                  capture_output=True, text=True, timeout=90, errors="replace")
        except (OSError, subprocess.SubprocessError) as error:
            return f"{type(error).__name__}: {error}"[:200], None
    found = re.search(r"KD-MEASURED \d+(?: (\d+))?\|([\s\S]*?)\n?KD-END", said.stdout)
    if not found:
        # Its own last words, so that whoever reads the refusal can tell a browser that cannot start from a page that cannot be read.
        last = [line.strip() for line in said.stderr.splitlines() if line.strip()]
        return (last[-1] if last else f"it ended with {said.returncode} and said nothing")[:200], None
    return ([tuple((line.split("|") + ["", ""])[:3]) for line in found.group(2).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").splitlines() if line.strip()],
            int(found.group(1)) if found.group(1) else None)


LOOKS, CLOSE = "looks", "-close"     # where the pictures of a slice's pages are kept (building/SLICE/looks/), and the close one's ending
AT_ONCE, SHOT_FOR = 4, 90            # how many pictures are drawn at a time, and the seconds all of them are given


def looks_folder(folder):
    """Where the pictures of a slice's pages are kept, in no commit and among no planning document: `building/SLICE/looks/` at the top of
    the planning folder's repository, which the repository's own list of what it leaves out keeps out (as a build keeps its records; never the
    project's `.gitignore`), else this plugin's data folder where the planning folder is in no repository."""
    folder = pathlib.Path(folder).resolve()
    try:
        said = subprocess.run(["git", "-C", str(folder), "rev-parse", "--show-toplevel", "--git-path", "info/exclude"], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        said = None
    lines = said.stdout.splitlines() if said and said.returncode == 0 else []
    if len(lines) == 2:
        top, exclude = pathlib.Path(lines[0]), pathlib.Path(lines[1])
        exclude = exclude if exclude.is_absolute() else folder / exclude
        try:
            text = exclude.read_text(encoding="utf-8") if exclude.is_file() else ""
            if "/building/" not in text.splitlines():
                exclude.parent.mkdir(parents=True, exist_ok=True)
                exclude.write_text(text + ("" if not text or text.endswith("\n") else "\n") + "/building/\n", encoding="utf-8", newline="\n")
            return top / "building" / folder.name / LOOKS
        except OSError:
            pass
    allow = _load_allow()
    return allow.build_folder(allow.data_folder(), folder) / LOOKS


def _load_allow():
    spec = importlib.util.spec_from_file_location("allow", pathlib.Path(__file__).resolve().parent.parent / "startup" / "allow.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def width_of(path):
    """How many pixels across a PNG is, by its header; 0 where it is none."""
    try:
        head = pathlib.Path(path).read_bytes()[:24]
    except OSError:
        return 0
    return int.from_bytes(head[16:20], "big") if head[:8] == b"\x89PNG\r\n\x1a\n" else 0


def shoot(command, shots):
    """Each (page, how long it is, scale, picture) drawn by the browser, a few at a time and all within SHOT_FOR seconds: what is not drawn by
    then is not. Nothing is returned: a picture is there or not."""
    with tempfile.TemporaryDirectory() as folder:
        waiting, running, began = list(enumerate(shots)), [], time.monotonic()
        while waiting or running:
            while waiting and len(running) < AT_ONCE:
                number, (page, long, scale, into) = waiting.pop(0)
                pathlib.Path(into).unlink(missing_ok=True)
                try:
                    running.append(subprocess.Popen([command, "--headless", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", f"--window-size={NARROW},{long}",
                                                     f"--force-device-scale-factor={scale}", f"--user-data-dir={pathlib.Path(folder) / str(number)}",
                                                     f"--screenshot={into}", pathlib.Path(page).resolve().as_uri()],
                                                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
                except OSError:
                    continue
            for process in list(running):
                if process.poll() is not None:
                    running.remove(process)
                elif time.monotonic() - began > SHOT_FOR:
                    process.kill()
                    process.wait()
                    running.remove(process)
            if running:
                time.sleep(0.05)


def pictures(read_, command, longs, out):
    """Each page of the slice kept as two pictures, said on `out` with what to look for: the whole page NARROW across, and the same at twice
    the pixel density. A real build, 2026-12-26: an approved page laid an opaque shade over a small mark beside a word, and the session that
    judged the page from its source did not see it; three builds took it. They count nothing, and the drawing never waits on them."""
    if not command:
        print("\nNo picture of a page was made: no page was opened.", file=out)
        return
    where = looks_folder(read_["folder"])
    where.mkdir(parents=True, exist_ok=True)
    named = {}
    for block in read_["blocks"]:
        if block["letter"] == "S" and one(block, "Mockup").strip("` "):
            named.setdefault(one(block, "Mockup").strip("` "), []).append(block["name"])
    shots = [(path, longs.get(name) or 800, scale, where / f"{path.stem}{ending}.png")
             for name, path in read_["files"].items() for scale, ending in ((1, ""), (2, CLOSE))]
    shoot(command, shots)
    print(f"\nPictures of each page, kept in no commit ({where.as_posix()}): it counts nothing: look at each.", file=out)
    for name, path in read_["files"].items():
        said = []
        for scale, ending, what in ((1, "", "the whole page"), (2, CLOSE, "the same at twice the pixel density")):
            shot = where / f"{path.stem}{ending}.png"
            wide = width_of(shot)
            said.append(f"{shot.as_posix()}: not made (the browser drew nothing)" if not wide else
                        f"{shot.as_posix()}, {what}, {wide} across" + ("" if wide == NARROW * scale else f" and not {NARROW * scale}: this browser goes no narrower"))
        print(f"- {', '.join(named.get(name, [])) or 'no state'} ({name}): " + "; ".join(said), file=out)
    print(f"What to look for: in the whole page, a part missing or one too many, the order, a space, a word broken across two lines, what the page's "
          f"source does not show; in the one at twice the pixel density ({NARROW * 2} across), small type, a mark above or beside a letter, and whatever is "
          "laid over or under text (a shade, a line, a badge): a mark cut, covered or touched by it is a fault, and is looked for in every place of its kind.",
          file=out)


def find(folder):
    """The slice's screens, where its pages are and where its drawing goes, each a path or None."""
    folder = pathlib.Path(folder).resolve()
    written = sorted(folder.glob("[0-9]*_screens.md"))
    if not written:
        return None, None, None
    return written[-1], written[-1].with_suffix(""), written[-1].with_name(written[-1].name.replace("_screens.md", "_screened.md"))


def read(text):
    """(the blocks as written: [{name, letter, title, line, fields}], the other sections, the parts named)."""
    blocks, sections, current, last, section, parts = [], {}, None, None, None, []
    for number, line in enumerate(text.splitlines(), 1):
        head = re.match(r"## ([SO])(\d+)\s*:?\s*(.*)$", line)
        if head:
            current = {"name": head.group(1) + head.group(2), "letter": head.group(1), "title": head.group(3).strip(), "line": number, "fields": {}}
            blocks.append(current)
            last, section = None, None
        elif line.startswith("## "):
            current, last, section = None, None, sections.setdefault(line[3:].strip().lower(), [])
        elif line.startswith("#"):
            current, last, section = None, None, None
        elif section is not None:
            if line.strip():
                section.append(line.strip())
        elif current is None:
            if re.match(r"Part\s*:", line):
                parts += re.findall(r"\bC\d+\b", line)
        else:
            field = FIELD.match(line)
            if field:
                last = current["fields"].setdefault(field.group(1), [])
                last.append(field.group(2).strip())
            elif line.strip() and last is not None and line[:1] in " \t":
                last[-1] = (last[-1] + " " + line.strip()).strip()
    return blocks, sections, parts


one = design.one


def load(folder):
    folder = pathlib.Path(folder).resolve()
    base = design.load(folder)
    document, pages, screened = find(folder)
    blocks, sections, parts = read(document.read_text(encoding="utf-8")) if document else ([], {}, [])
    found_system = system(folder.parent)
    files = sorted(pages.glob("*.html"), key=lambda path: path.name.encode()) if pages and pages.is_dir() else []
    drawn = [path for path in (base["designed"], document) if path is not None and path.is_file()]
    mark = questions.cksum(b"".join(path.read_bytes() for path in drawn) + (found_system["bytes"] if found_system else b"") + b"".join(path.read_bytes() for path in files))
    return {**base, "design": base["blocks"], "document": document, "pages": pages, "screened": screened, "blocks": blocks, "sections": sections,
            "parts": parts, "system": found_system, "files": {path.name: path for path in files}, "mark": str(mark)}


def wanted(read_):
    """{id: what it is} for what may reach a person: the slice's criteria, the states research found, every answer that carries a criterion, every open fact.
    With a drawn core, of the states only those a criterion of the slice reaches (kept.md's `## States reached`, where it has one): the screens' text
    asks for a state of a lasting thing that a criterion shows a person or lets them act in, and leaves the rest to the builder."""
    everything = design.wanted({**read_, "blocks": read_["design"]})
    criteria = {answer["name"] for answer in read_["facts"]["answers"] if answer["fields"].get("Criterion")}
    reached = read_.get("kept", {}).get("reached")
    reached = None if reached is None or not core(read_) else {f"{questions.slug(thing)}.{state}" for thing, state, _criterion in reached}
    return {name: what for name, what in everything.items()
            if what == "a criterion of the slice" or what.startswith("an open fact") or name in criteria or (what.startswith("a state of ") and (reached is None or name in reached))}


def core(read_):
    """Whether the slice has a drawn core: the screens are then asked for what its path reaches, and what grows is reported, not refused."""
    return questions.cored(read_["folder"]) is not None


def shown(read_):
    """({id: the states that show it}, {id: why none does})."""
    given, none = {}, {}
    for block in read_["blocks"]:
        if block["letter"] == "S":
            for name in design.named(one(block, "Shows")):
                given.setdefault(name, []).append(block["name"])
    for line in read_["sections"].get("not shown", []):
        names, colon, why = line.lstrip("-* ").partition(":")
        for name in design.named(names) if colon else []:
            none[name] = why.strip()
    return given, none


def waiting(read_):
    return [block for block in read_["blocks"] if block["letter"] == "O" and not one(block, "Decided")]


def back(read_):
    return [line.lstrip("-* ") for line in read_["sections"].get("goes back", []) if not re.match(r"[-* ]*(none|nothing)\b", line, re.I)]


def sentences(block):
    return [plain(each) for line in block["fields"].get("Says", []) for each in re.findall(r'"([^"]+)"', plain(line))]


def read_pages(read_):
    """{a page's name: the page as read}, every page of the slice's folder."""
    return {name: Page(path.read_text(encoding="utf-8", errors="replace")) for name, path in read_["files"].items()}


def own_numbers(read_):
    """[(the figure as the page has it, why it is the page's own)], as the document declares them."""
    text = read_["document"].read_text(encoding="utf-8") if read_.get("document") else ""
    return [(plain(value), why.strip()) for value, why in OWN.findall(text)]


def examples(read_, pages=None):
    """{an example's value: {"stands for": [...], "pages": [...]}}, in the order the pages give them."""
    found = {}
    for name, page in (read_pages(read_) if pages is None else pages).items():
        for each in page.examples:
            if not each["value"]:
                continue
            held = found.setdefault(each["value"], {"stands for": [], "pages": []})
            for key, value in (("stands for", each["stands for"]), ("pages", name)):
                if value and value not in held[key]:
                    held[key].append(value)
    return found


def standing(value):
    """A value as a pattern that finds it where it stands as words of its own, and not inside a longer word."""
    return re.compile(r"(?<!\w)" + re.escape(value) + r"(?!\w)")


def bare(page):
    """A page's text as a person reads it, with every example taken out."""
    text, at = "", 0
    for first, after, _number in page.spans:
        text += page.visible[at:first] + " "
        at = after
    return text + page.visible[at:]


def template(page, sentence):
    """(the sentence with a named place for each example that stands in it, {the place's name: the example's value as the page has it})."""
    at = page.visible.find(sentence)
    return (sentence, {}) if at < 0 else template_at(page, at, at + len(sentence))


def template_at(page, at, end):
    """(the page's words from `at` to `end` with a named place for each example that stands in them, {the place's name: the example's value})."""
    inside = [(first, after, number) for first, after, number in page.spans if first >= at and after <= end]
    named, text, cut = {}, "", at
    for first, after, number in inside:
        stands = page.examples[number]["stands for"] or "an example"
        name, more = stands, 2
        while name in named and named[name] != page.examples[number]["value"]:
            name, more = f"{stands} {more}", more + 1
        named[name] = page.examples[number]["value"]
        text += page.visible[cut:first] + "{" + name + "}"
        cut = after
    return text + page.visible[cut:end], named


def holders(page):
    """[(its kind, where its words begin and end in the page's text, its words where they are no text of the page's)] of each heading, button and link,
    in the page's order: a button made of an `<input>` has its words in its value."""
    found = []
    for each in page.held:
        first, after = each.get("first", 0), each.get("after", len(page.visible))
        part = page.visible[first:after]
        first += len(part) - len(part.lstrip())
        found.append((each["kind"], first, first + len(part.strip()), each.get("words")))
    return found


def page_words(page, says):
    """[{kind, says, places}] in the page's order: each sentence of a state's `Says:` and the words of every button and link of its page, the same words
    of one kind once, each with the names of the places its examples stand in (names only: an example's value is the plan's, never a test's data) and
    what holds it on the page (a heading, a button, a link, or other text)."""
    held, found = holders(page), {}
    for sentence in says:
        at = page.visible.find(sentence)
        if at < 0:
            found.setdefault(("text", sentence), (len(page.visible), {"kind": "text", "says": sentence, "places": []}))
            continue
        end = at + len(sentence)
        around = [(after - first, kind) for kind, first, after, words in held if words is None and first <= at and end <= after]
        kind = min(around)[1] if around else "text"
        shape, places = template_at(page, at, end)
        found.setdefault((kind, shape), (at, {"kind": kind, "says": shape, "places": list(places)}))
    for kind, first, after, words in held:
        shape, places = (words, {}) if words is not None else template_at(page, first, after)
        if kind != "heading" and shape.strip():
            found.setdefault((kind, shape), (first, {"kind": kind, "says": shape, "places": list(places)}))
    return [entry for _at, entry in sorted(found.values(), key=lambda pair: pair[0])]


def placed(text, marked):
    """Words of the screens document with each example the pages mark put as its place, `{what it stands for}`."""
    for value in sorted(marked, key=len, reverse=True):
        text = standing(value).sub(lambda _found, value=value: "{" + (marked[value]["stands for"] or ["an example"])[0] + "}", text)
    return text


def ways(block, marked):
    """(how a state is entered, as the document writes it; [{by, to}] for each way out; why it is an end where it has none), each example as its place."""
    leaves = placed(one(block, "Leaves by"), marked)
    end = re.match(r"nothing\s*:\s*(.*)$", leaves, re.I)
    out = [] if end else [{"by": by.strip(), "to": to.strip()} for by, to in (part.rsplit("->", 1) for part in leaves.split(";") if "->" in part)]
    return placed(one(block, "Enters by"), marked), out, end.group(1).strip() if end else ""


def notes(block, page, marked):
    """{a sentence as its page shapes it: the note its `Says:` line writes after the quoted words}, where the line has one."""
    found = {}
    for line in block["fields"].get("Says", []):
        line = plain(line)
        note = line[line.rfind('"') + 1:].strip(" :;,") if line.count('"') >= 2 else ""
        for each in re.findall(r'"([^"]+)"', line) if note else []:
            found[template(page, each)[0] if page else each] = placed(note, marked)
    return found


def states_words(read_, pages=None):
    """{a state: {entered, leaves, [ends], says}}: how it is entered and each way out, as the document writes them, and `page_words` of its page, each
    sentence with the note its `Says:` line writes where it has one. Met in the builder's paid runs: a state entered two ways was built and tested one way."""
    pages = read_pages(read_) if pages is None else pages
    marked, found = examples(read_, pages), {}
    for block in read_["blocks"]:
        if block["letter"] == "S":
            page = pages.get(one(block, "Mockup").strip("` "))
            said = page_words(page, sentences(block)) if page else [{"kind": "text", "says": each, "places": []} for each in sentences(block)]
            noted = notes(block, page, marked)
            entered, leaves, end = ways(block, marked)
            found[block["name"]] = {"entered": entered, "leaves": leaves, **({"ends": end} if end else {}),
                                    "says": [{**each, **({"note": noted[each["says"]]} if each["says"] in noted else {})} for each in said]}
    return found


def templates(read_, pages=None):
    """{a state: [(the sentence, its template, {place: value})]} for each sentence of its `Says:`, read on its page."""
    pages = read_pages(read_) if pages is None else pages
    found = {}
    for block in read_["blocks"]:
        if block["letter"] != "S":
            continue
        page = pages.get(one(block, "Mockup").strip("` "))
        found[block["name"]] = [(each, *(template(page, each) if page else (each, {}))) for each in sentences(block)]
    return found


def example_problems(read_, pages):
    """Every reason the examples of the pages do not hold: an example not marked where it stands, a figure neither marked nor declared."""
    found, every = [], examples(read_, pages)
    own = own_numbers(read_)
    for value, why in own:
        if not why:
            found.append(f'`Own number: "{value}"` says why the figure is the page\'s own words and no data of the product\'s: `Own number: "{value}": <why>`')
    for name, page in pages.items():
        if page.nested:
            found.append(f"{name}: an example is marked inside another: each `{EXAMPLE}` marks one value")
        for each in page.examples:
            if not each["value"]:
                found.append(f"{name}: an element marked `{EXAMPLE}` holds no words: it marks the value as the page shows it")
            elif not each["stands for"]:
                found.append(f"{name}: '{each['value']}' is marked with no word of what it stands for (`{EXAMPLE}=\"the subscriber's name\"`), {PURPOSE}")
        text = bare(page)
        for value, held in every.items():
            if standing(value).search(text):
                found.append(f"{name}: '{value}' stands unmarked, and is an example of {' / '.join(held['stands for']) or 'something'} on {', '.join(held['pages'])}: "
                             f"it is marked wherever it stands (`<span {EXAMPLE}=\"...\">{value}</span>`), {PURPOSE}")
        for value, _why in own:
            text = standing(value).sub(" ", text)
        figures = list(dict.fromkeys(re.findall(r"\d+", text)))
        if figures:
            found.append(f"{name}: the figures {', '.join(figures[:6])} are neither in an example nor declared the page's own. A value of the product's data is marked "
                         f"(`<span {EXAMPLE}=\"what it stands for\">...</span>`), {PURPOSE}; a figure that is the page's own words is declared once in the document "
                         '(`Own number: "24": <why>`)')
    return found


def problems(read_, command=None):
    """(every reason the screens cannot be drawn from, a line each; what no state shows: {id: what it is}); with a browser's command, each page is opened too."""
    found = [f"design system: {each}" for each in system_problems(read_["system"])]
    read_["reported"] = reported = []     # with a drawn core, what is said and holds nothing (`main` prints it)
    approved_page = read_["system"]["path"].with_suffix(".html") if read_["system"] else None
    if command and approved_page and approved_page.is_file():
        on_system = opened(approved_page, command)
        found += [f"design system: {approved_page.name}: " + MEASURED[kind].format(what=what, detail=detail)
                  for kind, what, detail in dict.fromkeys(on_system if isinstance(on_system, list) else []) if kind in ("alike", "wordless")]
    colours = {value.lower()[:7] for name, value in (read_["system"]["tokens"] if read_["system"] else {}).items() if kind_of(name) == "colour"}
    colours |= {"#" + "".join(digit * 2 for digit in each[1:]) for each in colours if len(each) == 4}
    states = [block for block in read_["blocks"] if block["letter"] == "S"]
    names = {block["name"] for block in read_["blocks"]}
    tactical = {block["name"]: one(block, "Side").lower() for block in read_["design"] if block["letter"] == "C"}
    if read_["design"] and not read_["parts"]:
        found.append("`Part: C7` names the design's part for what the person sees: the screens are what it shows, and ask nothing it cannot read")
    for part in read_["parts"]:
        if part not in tactical:
            found.append(f"`Part:` names {part}, and the design has no such part")
        elif not tactical[part].startswith("tactical"):
            found.append(f"`Part:` names {part}, a {tactical[part]} part: what the person sees is a tactical one, which reads the others and decides nothing")
    seen, pages, by_screen, said_by = set(), {}, {}, {}
    for block in read_["blocks"]:
        name = block["name"]
        say = lambda words: found.append(f"{name} (line {block['line']}): {words}")   # noqa: E731
        if name in seen:
            say("this name is used twice")
        seen.add(name)
        if block["letter"] == "O":
            for field in ("Says", "Options", "Recommended", "If left", "Harm"):
                if not one(block, field):
                    say(f"a decision for the owner says its `{field}`")
            if one(block, "Options") and len([each for each in one(block, "Options").split("|") if each.strip()]) < 2:
                say("a decision for the owner has at least two options, separated by `|`: with one, it is chosen and drawn")
            if one(block, "Harm") and one(block, "Harm").lower().split()[0].strip(".,:;") not in answers.HARMS:
                say(f"Harm is one of {', '.join(answers.HARMS)}")
            if one(block, "Decided") and not openfacts.BY_THE_USER.search(one(block, "Decided")):
                say('Decided ends with who said it, when and in which words: (the user, YYYY-MM-DD: "their words")')
            continue
        for field in ("Screen", "Shows", "Mockup", "Enters by", "Says", "Announced", "Focus", "Leaves by"):
            if not one(block, field):
                say(f"a state says its `{field}`")
        words = sentences(block)
        if one(block, "Says") and not words:
            say('`Says:` gives the words on the screen in quotes, as they are written there')
        announced = one(block, "Announced").lower()
        if announced and not re.match(r"(polite|assertive)\b|no\s*:\s*\S", announced):
            say("Announced is `polite` (said when the person pauses), `assertive` (said at once: a failure, a loss) or `no: <why nothing needs saying>`")
        leaves = one(block, "Leaves by")
        if leaves and not re.match(r"nothing\s*:\s*\S", leaves, re.I):
            to = re.findall(r"\bS\d+\b", leaves)
            if not to:
                say("`Leaves by` names each way out and the state it leads to (`Try again -> S2`), or `nothing: <why this is an end>`: a state with no way out "
                    "is where a person is left")
            for each in to:
                if each not in names:
                    say(f"it leads to {each}, and there is no such state")
        mockup = one(block, "Mockup").strip("` ")
        if mockup and mockup not in read_["files"]:
            say(f"its page '{mockup}' is not in {read_['pages'].name if read_['pages'] else 'the pages folder'}/: every state is drawn, a page of HTML each")
        elif mockup:
            if mockup in pages:
                say(f"its page is {pages[mockup]}'s too: a state that looks the same is the same state; one that differs has its own page")
            pages[mockup] = name
            page = Page(read_["files"][mockup].read_text(encoding="utf-8", errors="replace"))
            text = plain(page.text)
            for each in page_problems(page, colours):
                say(f"{mockup}: {each}")
            if command:
                measured, read_.setdefault("longs", {})[mockup] = opened_long(read_["files"][mockup], command)
                if isinstance(measured, str):
                    say(f"{mockup}: the browser ({command}) did not open it ({measured}): say so, with those words; it is not drawn unopened")
                    measured = []
                for kind, what, detail in dict.fromkeys(measured):
                    if kind in MEASURED:
                        say(f"{mockup}: " + MEASURED[kind].format(what=what, detail=detail))
                enlarged = opened_long(read_["files"][mockup], command, twice=True)[0] if measured else []
                said_already = {(kind, what) for kind, what, _detail in measured}
                fresh = [(kind, what, detail) for kind, what, detail in dict.fromkeys(enlarged if isinstance(enlarged, list) else [])
                         if kind in ENLARGED and (kind, what) not in said_already]
                for kind in ENLARGED:       # a box that falls off takes the boxes around it along: the first few of a kind say it
                    of_kind = [each for each in fresh if each[0] == kind]
                    for _kind, what, detail in of_kind[-3:] if kind == "off" else of_kind[:3]:
                        say(f"{mockup}: " + ENLARGED[kind].format(what=what, detail=detail))
                    if len(of_kind) > 3:
                        say(f"{mockup}: and {len(of_kind) - 3} more of the same kind with the text twice as large")
                still = unmoved(measured, enlarged) if isinstance(enlarged, list) else None
                if still:
                    say(f"{mockup}: {still[0]} of its {still[1]} pieces of text stay the size they were when the browser's text is set twice as large (the first: "
                        f"{still[2]}): a size is written in rem or em, which follow the person's own setting, never in px")
            for each in words:
                if each not in text:
                    say(f"\"{each[:50]}\" is not on its page {mockup}: the words are written once, and the page and this agree")
            if re.match(r"(polite|assertive)\b", announced):
                heard = [live for live in page.live if not live["hidden"] and any(each in plain("".join(live["text"])) for each in words)]
                if not heard:
                    say(f"{mockup}: announced, and no words of its `Says:` are in a region that is announced (`role=\"status\"` or `role=\"alert\"`) and shown: "
                        "what changes without the page loading is said aloud where it is seen")
            by_screen.setdefault(one(block, "Screen").lower(), []).append((block, page))
        key = (one(block, "Screen").lower(), tuple(sorted(words)))
        if words and key in said_by and sorted(design.named(one(block, "Shows"))) != sorted(design.named(one(said_by[key], "Shows"))):
            say(f"it says exactly what {said_by[key]['name']} says and shows something else: the person cannot tell the two apart. Each cause has its own words")
        said_by.setdefault(key, block)
    # What will be said aloud is said by a region that is already on the page it is said from: one added with its words is often not heard.
    announced = {block["name"]: one(block, "Screen").lower() for block in states if re.match(r"(polite|assertive)\b", one(block, "Announced"), re.I)}
    for screen, these in by_screen.items():
        for block, page in these:
            to = [name for name in re.findall(r"\bS\d+\b", one(block, "Leaves by")) if announced.get(name) == screen and name != block["name"]]
            if to and not [live for live in page.live if not live["hidden"]]:
                found.append(f"{block['name']} (line {block['line']}): it leads to {', '.join(dict.fromkeys(to))}, announced on this same screen, and its page has no region to say it "
                             "in: the region is there before its words, empty (`<p role=\"status\"></p>`), where the message will appear")
    for screen, these in by_screen.items():
        for what, of in (("first heading (`<h1>`)", lambda page: page.first), ("`<header>`", lambda page: page.header)):
            said = {}
            for block, page in these:
                said.setdefault(" ".join((of(page) or "").split()), []).append(block["name"])
            if len(said) > 1:
                most = max(said, key=lambda words: len(said[words]))
                others = [name for words, names in said.items() if words != most for name in names]
                found.append(f"the screen '{screen}' has not one {what} on all its pages ({', '.join(others[:6])} differ from the rest): a state is the whole screen as it is "
                             "then, its frame the same and only what changed changed. A state that is another place is another `Screen:`")
        # With a core, only a list a criterion fills is drawn empty and full, and no page says which list that is: the two are said, and hold nothing.
        grew = reported if core(read_) else found
        grows = [(block, max(page.growing)) for block, page in these if page.growing]
        if grows and max(rows for _block, rows in grows) < MANY:
            grew.append(f"the screen '{screen}' shows what can grow (a table, a list) and no page of it has {MANY} rows or more: draw it full, where it breaks"
                        + (" (where a criterion of the slice fills it)" if grew is reported else ""))
        if grows and min(rows for _block, rows in grows) > 0 and not any(one(block, "Never empty") for block, _page in these):
            grew.append(f"the screen '{screen}' shows what can grow and no state shows it with nothing in it: draw the empty state and what it says, "
                        "or `Never empty: <why>` on one of its states" + (" (where a criterion of the slice fills it)" if grew is reported else ""))
    needed, (given, none) = wanted(read_), shown(read_)
    for name in sorted({*given, *none} - set(design.wanted({**read_, "blocks": read_["design"]}, every=True)) - set(needed)):
        found.append(f"'{name}' is shown and is nothing the slice has: a criterion (`item / 1`), an answer (`A12`), an open test (`T2`), a state (`thing.state`)")
    for name, why in none.items():
        if name in needed and not why:
            found.append(f"{name} is under `## Not shown` with no reason")
    left = {name: what for name, what in needed.items() if name not in given and name not in none}
    if left:
        found.append(f"{len(left)} things a person is shown have no state ({', '.join(list(left)[:8])}): `next` lists them")
    if not states:
        found.append("no state is written (`## S1: ...`): a slice with nothing for a person to see says so in one line, `No screen: <why>`")
    for line in back(read_):
        if line.partition(":")[0].strip().lower() not in BACK or not line.partition(":")[2].strip():
            found.append(f"`## Goes back` names the stage whose it is ({', '.join(BACK)}), then what: '{line[:60]}'")
    found += example_problems(read_, read_pages(read_))
    return found, left


def drawing(read_, command=None):
    """The text of NNN_screened.md and the line said of it."""
    needed, (given, none) = wanted(read_), shown(read_)
    states = [block for block in read_["blocks"] if block["letter"] == "S"]
    lines = ["# Screened", "", STAMP % (read_["mark"], len(waiting(read_)), len(back(read_))), "",
             "Drawn by script from the screens, their pages, the design and the design system. Nothing here is written by hand: change the screens and draw again.", ""]
    screens = list(dict.fromkeys(one(block, "Screen") for block in states))
    pages = read_pages(read_)
    marked, placed = examples(read_, pages), templates(read_, pages)
    for screen in screens:
        lines += [f"## {screen}", ""]
        for block in states:
            if one(block, "Screen") != screen:
                continue
            said = "; ".join(f'"{each}"' for each in sentences(block))
            held = placed.get(block["name"], [])
            lines += [f"### {block['name']}: {block['title']}", f"Page: {read_['pages'].name}/{one(block, 'Mockup').strip('` ')}", "",
                      f"- **{block['name']} / shown**: Given {one(block, 'Enters by')}, then the screen says {said}.",
                      *([f"  {EXAMPLES_SAID}: " + "; ".join(f'"{shape}"' for _each, shape, _values in held) + "."] if any(values for *_rest, values in held) else []),
                      f"- **{block['name']} / heard**: " + (f"it is announced ({one(block, 'Announced').split()[0]}) without the page loading again."
                                                           if re.match(r"(polite|assertive)\b", one(block, "Announced"), re.I) else f"nothing is announced: {one(block, 'Announced').partition(':')[2].strip()}"),
                      f"- **{block['name']} / focus**: the keyboard is on {one(block, 'Focus')}",
                      f"- **{block['name']} / out**: {one(block, 'Leaves by')}",
                      f"- Shows: {', '.join(design.named(one(block, 'Shows')))}", ""]
    if marked:
        lines += [f"## {EXAMPLES_HEADING}", "",
                  f"What the pages show that is the product's data and not their own words, as each page marks it (`{EXAMPLE}`): a test puts its own data in "
                  "its place, and no built file holds the example.", "",
                  "| Example | Stands for | Pages |", "|---|---|---|",
                  *[f"| {cell(value)} | {cell(' / '.join(held['stands for']))} | {cell(', '.join(held['pages']))} |" for value, held in marked.items()], ""]
    lines += ["## For the owner, by harm", ""]
    rank = lambda block: answers.HARMS.index(one(block, "Harm").lower().split()[0].strip(".,:;")) if one(block, "Harm") else 2   # noqa: E731
    for block in sorted(waiting(read_), key=rank):
        lines += [f"### {block['name']}: {block['title']} ({one(block, 'Harm')})", one(block, "Says"), "",
                  *[f"- {each.strip()}" for each in one(block, "Options").split("|") if each.strip()], "",
                  f"Recommended: {one(block, 'Recommended')}", f"If left: {one(block, 'If left')}", ""]
    lines += [] if waiting(read_) else ["Nothing.", ""]
    lines += ["## Decided by the owner", ""]
    lines += [f"- {block['name']}: {block['title']}: {one(block, 'Decided')}" for block in read_["blocks"] if block["letter"] == "O" and one(block, "Decided")] or ["Nothing."]
    lines += ["", "## Shown by no state of this slice", ""]
    lines += [f"- {name}: {why}" for name, why in none.items()] or ["Nothing."]
    lines += ["", "## Goes back", ""]
    lines += [f"- {line}" for line in back(read_)] or ["Nothing."]
    lines += ["", "## Not checked here", "",
              ("Each page was opened 360 across and measured as drawn (what falls off, contrast, text cut, controls too small), and again with the browser's text set twice as large (what falls off, what is cut, what does not grow). Not checked: the ring where the "
               "keyboard is, where the eye is when a message appears, how it looks: the user's to see, and the review's after the build." if command else
               "The pages were read as written and NOT OPENED: what falls off a narrow screen, contrast as drawn and what is cut are unchecked, with everything "
               "only an eye can judge.")]
    said = (f"{len(states)} states on {len(screens)} screens, {len(read_['files'])} pages; {len([name for name in needed if name in given])} things a person is shown "
            f"have their state, {len([name for name in needed if name in none])} have none in this slice; {len(waiting(read_))} decisions wait for the owner; "
            f"{len(back(read_))} go back to an earlier stage" + (f"; {len(marked)} examples marked on the pages" if marked else ""))
    return "\n".join(lines) + "\n", said


def cell(text):
    return text.replace("|", "\\|")


def drawn_examples(text):
    """[(value, what it stands for, pages)] as a drawing lists them under its examples' heading; [] where it lists none."""
    found, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line[3:].strip() == EXAMPLES_HEADING
        elif inside and line.startswith("| ") and not line.startswith(("| Example |", "|---")):
            cells = [each.strip().replace("\\|", "|") for each in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
            if len(cells) == 3:
                found.append(tuple(cells))
    return found


def state(folder):
    read_ = load(folder)
    if read_["document"] is None:
        return "none"
    text = read_["screened"].read_text(encoding="utf-8") if read_["screened"].is_file() else ""
    match = re.search(r"<!-- drawn from: " + read_["mark"] + r"; waiting: (\d+); back: (\d+) -->", text)
    if match:
        return f"drawn, {match.group(1)} waiting, {match.group(2)} back"
    if text:
        return "stale: the design, the design system, the screens or a page changed after it was drawn"
    needed, (given, none) = wanted(read_), shown(read_)
    return f"written {len([name for name in needed if name in given or name in none])} of {len(needed)}"


def keep(read_, text, said, out):
    try:
        read_["screened"].write_text(text, encoding="utf-8", newline="\n")
    except OSError as error:
        print(f"drawn, and not written ({read_['screened']}: {error.strerror}): {said}. Say so; do not write it by hand.", file=out)
        return 0
    print(f"drawn: {read_['screened']}: {said}", file=out)
    return 0


def main(arguments, out=sys.stdout):
    if len(arguments) < 2 or arguments[0] not in ("next", "draw", "state", "look"):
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
    if command == "look":
        return look(read_, out)
    if read_["designed"] is None or not read_["designed"].is_file():
        print("no design drawn in the slice's folder: the screens show what the design gives them, and it comes first", file=out)
        return 1
    text = read_["document"].read_text(encoding="utf-8") if read_["document"] else ""
    quiet = bool(text) and not read_["blocks"] and (answers.SKIPPED.search(text) or NO_SCREEN.search(text))
    if command == "next":
        needed = wanted(read_)
        found, left = problems(read_) if read_["document"] and not quiet else ([f"design system: {each}" for each in system_problems(read_["system"])], needed)
        print(f"{len(needed) - len(left)} of {len(needed)} things a person is shown have their state; {len(left)} are left. Each is named in a state's "
              "`Shows:`, or under `## Not shown` with why:", file=out)
        many = int(arguments[2]) if len(arguments) > 2 else 60
        for name, what in list(left.items())[:many]:
            print(f"- {name}: {what[:160]}", file=out)
        if len(left) > many:
            print(f"and {len(left) - many} more: give these their state, or their line under `## Not shown` (several to a line where one reason holds: "
                  "`- A20-A24, A31: <why>`), then ask again.", file=out)
        candidates = [f"{block['name']} ({block['title']})" for block in read_["design"] if block["letter"] == "C" and one(block, "Side").lower().startswith("tactical")]
        if not read_["parts"]:
            print("\nThe design's tactical parts, one of which is what the person sees (`Part: C7`): " + (", ".join(candidates) or "none: the design was skipped"), file=out)
        if read_["system"]:
            print(f"\nThe design system has {len(read_['system']['tokens'])} tokens and {len(read_['system']['pairs'])} pairs: a page uses these and no other colour.", file=out)
        if found:
            print("\nNot holding as written:\n" + "\n".join(found), file=out)
        say_reported(read_, out)
        return 0
    if read_["document"] is None:
        print("no screens yet: write NNN_screens.md in the slice's folder, NNN the next number there, and its pages in the folder NNN_screens/", file=out)
        return 1
    if quiet:
        why = "skipped at the user's word" if answers.SKIPPED.search(text) else "no screen"
        drawn = "\n".join(["# Screened", "", STAMP % (read_["mark"], 0, 0), "", text.strip(), "",
                           f"None of the {len(wanted(read_))} things a person is shown has a state: what they see is left to whoever builds it." if why != "no screen"
                           else "Nothing of this slice is seen by a person.", ""])
        return keep(read_, drawn, f"{why}: no state is drawn", out)
    command = browser()
    if command is None:
        print(NO_BROWSER, file=out)
        return 1
    command = None if command == "none" else command
    found, _left = problems(read_, command)
    if found:
        print("\n".join(found), file=out)
        say_reported(read_, out)
        return 1
    drawn, said = drawing(read_, command)
    code = keep(read_, drawn, said + ("; every page opened 360 across and measured" if command else "; NO PAGE OPENED"), out)
    say_reported(read_, out)
    if command:     # told to open nothing, the drawing says no page was opened, and no picture is made
        pictures(read_, command, read_.get("longs") or {}, out)
    return code


# The user's own machine: nothing is installed on it for them (decision 79).
NO_BROWSER = ("no browser of the Chromium family was found on this machine (Chrome, Edge, Chromium, Brave), and the pages are opened before they are "
              "drawn. Install nothing: say so to the user. They install one of those, or give the command of the one they have (KD_BROWSER=<command> "
              "before the draw command); or, at their word, the pages are drawn as written and measured by nobody (KD_BROWSER=none before it), "
              "which the drawing then says.")


def look(read_, out):
    """`look`: each page measured for its length and kept as pictures, whether or not the screens hold yet. Nothing of the plan is changed."""
    if not read_["files"]:
        print("no pages yet: each state's page is written in the folder NNN_screens/ beside NNN_screens.md, and then looked at", file=out)
        return 1
    command = browser()
    if command is None:
        print(NO_BROWSER, file=out)
        return 1
    command = None if command == "none" else command
    if command is None:
        pictures(read_, None, {}, out)
        return 1
    pictures(read_, command, {name: opened_long(path, command)[1] for name, path in read_["files"].items()}, out)
    return 0


def say_reported(read_, out):
    """What a slice with a core is told and not held to: whether a list is one a criterion fills is the session's to know, not the script's."""
    if read_.get("reported"):
        print("\nSaid, and holding nothing (the slice has a core: only a list a criterion of the slice fills is drawn empty and full):\n"
              + "\n".join(read_["reported"]), file=out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
