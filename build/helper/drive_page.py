"""One page as a person can read and use it, taken from its source.

Part of the helper that drives pages (`drive.py`), kept in a file of its own for its length:
it is loaded by `drive.py` and by nothing else.
"""

from html.parser import HTMLParser

# Tags that sit inside a line of words: they put no gap between the words
# on either side. Every other tag is read as a gap.
_INLINE = (
    "a abbr b bdi bdo big cite code data del dfn em font i ins kbd label mark q s samp small "
    "span strong sub sup time tt u var wbr"
)
INLINE = frozenset(_INLINE.split())
# Tags whose inside a person never reads.
UNSEEN = {"script", "style", "template", "title"}
# Tags that never have an inside.
_VOID = "area base br col embed hr img input link meta source track wbr"
VOID = frozenset(_VOID.split())
# Kinds of <input> that are buttons, and kinds that cannot be typed in.
BUTTON_KINDS = {"submit", "button", "reset", "image"}
NOT_TYPED = {"hidden", "checkbox", "radio", "file", "select"} | BUTTON_KINDS


def words(text):
    """The text with every run of white space made one space and the ends trimmed."""
    return " ".join(text.split())


class Thing:
    """A link, a label, a form, a table row, or something inside a form."""

    def __init__(self, **said):
        self.__dict__.update(said)


class Page(HTMLParser):
    """What a person can read and do on one page, taken from its source."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.base = None
        self.links, self.labels, self.forms, self.buttons, self.controls = [], [], [], [], []
        self._said = []
        self._open = []  # the things whose words are still being gathered
        self._unseen = None  # [tag, how many of it are open] while inside something not read
        self._form = self._link = self._label = self._button = None
        self._textarea = self._select = self._option = None
        self._rows = []  # the table rows now open, the innermost last
        self._tables = 0
        self.feed(source)
        self.close()
        for thing in (self._link, self._label, self._button, self._textarea, self._option):
            self._finish(thing)
        while self._rows:
            self._close_row()
        self.text = words("".join(self._said))
        by_id = {form.id: form for form in reversed(self.forms) if form.id}
        for control in self.controls:
            if control.form_id is not None:
                control.form = by_id.get(control.form_id)

    # ---- gathering words -------------------------------------------------

    def _say(self, text):
        if self._unseen is None:
            self._said.append(text)
            for thing in self._open:
                # The choices of a list are not part of the words of its label.
                if not (thing is self._label and self._select is not None):
                    thing.parts.append(text)

    def _begin(self, thing):
        thing.parts = []
        self._open.append(thing)
        return thing

    def _finish(self, thing):
        if thing is not None and thing in self._open:
            self._open.remove(thing)
            thing.words = words("".join(thing.parts))

    def handle_data(self, data):
        if self._textarea is not None:
            self._textarea.parts.append(data)
        else:
            self._say(data)

    # ---- tags: each kind this helper knows has a method named for it ------

    def handle_starttag(self, tag, attrs):
        attrs = {name: (value or "") for name, value in attrs}
        if self._unseen is not None:
            if tag == self._unseen[0]:
                self._unseen[1] += 1
        elif tag in UNSEEN or ("hidden" in attrs and tag not in VOID):
            self._unseen = [tag, 1]
        seen = self._unseen is None and "hidden" not in attrs
        if tag not in INLINE:
            self._say(" ")
        begun = getattr(self, "_begun_" + tag, None)
        if begun is not None:
            begun(attrs, seen)

    def handle_endtag(self, tag):
        if self._unseen is not None and tag == self._unseen[0]:
            self._unseen[1] -= 1
            if not self._unseen[1]:
                self._unseen = None
        ended = getattr(self, "_ended_" + tag, None)
        if ended is not None:
            ended()
        if tag not in INLINE:
            self._say(" ")

    def _begun_base(self, attrs, _seen):
        if self.base is None and attrs.get("href"):
            self.base = attrs["href"]

    def _begun_a(self, attrs, seen):
        self._ended_a()
        if "href" in attrs:
            self._link = self._begin(Thing(href=attrs["href"], seen=seen, words=""))
            self.links.append(self._link)

    def _ended_a(self):
        self._finish(self._link)
        self._link = None

    def _begun_form(self, attrs, _seen):
        said = {name: attrs.get(name, "") for name in ("action", "method", "enctype")}
        self._form = Thing(id=attrs.get("id"), **said)
        self.forms.append(self._form)

    def _ended_form(self):
        self._form = None

    def _begun_label(self, attrs, seen):
        self._finish(self._label)
        self._label = self._begin(Thing(to=attrs.get("for"), inside=[], seen=seen, words=""))
        self.labels.append(self._label)

    def _ended_label(self):
        self._finish(self._label)
        self._label = None

    def _begun_button(self, attrs, seen):
        self._finish(self._button)
        kind = (attrs.get("type") or "submit").lower()
        # A browser takes a <button> of any other type as one that sends its form.
        kind = kind if kind in ("button", "reset") else "submit"
        self._button = self._begin(self._control(attrs, kind, seen))
        self.buttons.append(self._button)

    def _ended_button(self):
        self._finish(self._button)
        self._button = None

    def _begun_input(self, attrs, seen):
        kind = (attrs.get("type") or "text").lower()
        control = self._control(attrs, kind, seen)
        if kind not in BUTTON_KINDS:
            self._labelled(control)
            return
        control.words = words(control.value)
        self.buttons.append(control)
        if seen:
            self._say(control.words + " ")

    def _begun_textarea(self, attrs, seen):
        self._textarea = self._labelled(self._control(attrs, "textarea", seen))
        self._textarea.parts = []

    def _ended_textarea(self):
        if self._textarea is not None:
            text = "".join(self._textarea.parts)
            # A browser drops one line end straight after <textarea>.
            self._textarea.value = text[1:] if text.startswith("\n") else text
            self._textarea = None

    def _begun_select(self, attrs, seen):
        self._select = self._labelled(self._control(attrs, "select", seen))
        self._select.options = []

    def _ended_select(self):
        self._ended_option()
        self._select = None

    def _begun_option(self, attrs, _seen):
        self._ended_option()
        if self._select is not None:
            chosen = "selected" in attrs
            self._option = self._begin(Thing(value=attrs.get("value"), chosen=chosen, words=""))
            self._select.options.append(self._option)

    def _ended_option(self):
        self._finish(self._option)
        self._option = None

    def _begun_table(self, _attrs, _seen):
        self._tables += 1

    def _ended_table(self):
        while self._rows and self._rows[-1].table >= self._tables:
            self._close_row()
        self._tables = max(self._tables - 1, 0)

    def _in_a_row(self):
        """Whether a row of the innermost table is open."""
        return bool(self._rows) and self._rows[-1].table == self._tables

    def _begun_tr(self, _attrs, _seen):
        self._ended_tr()
        self._rows.append(Thing(cells=[], cell=None, table=self._tables))

    def _ended_tr(self):
        if self._in_a_row():
            self._close_row()

    def _begun_td(self, _attrs, _seen):
        if self._in_a_row():
            self._close_cell()
            self._rows[-1].cell = self._begin(Thing())

    def _ended_td(self):
        if self._in_a_row():
            self._close_cell()

    _begun_th, _ended_th = _begun_td, _ended_td

    # ---- the pieces ------------------------------------------------------

    def _control(self, attrs, kind, seen):
        """Something inside a form: a field, a box to tick, a list to choose from, a button."""
        control = Thing(
            kind=kind,
            name=attrs.get("name", ""),
            value=attrs.get("value", ""),
            id=attrs.get("id"),
            form=self._form,
            form_id=attrs.get("form"),
            disabled="disabled" in attrs,
            readonly="readonly" in attrs,
            checked="checked" in attrs,
            has_value="value" in attrs,
            many="multiple" in attrs,
            action=attrs.get("formaction", ""),
            method=attrs.get("formmethod", ""),
            enctype=attrs.get("formenctype", ""),
            row=self._rows[-1] if self._rows else None,
            seen=seen,
            words="",
        )
        self.controls.append(control)
        return control

    def _labelled(self, control):
        if self._label is not None:
            self._label.inside.append(control)
        return control

    def _close_cell(self):
        row = self._rows[-1]
        if row.cell is not None:
            self._finish(row.cell)
            row.cells.append(row.cell.words)
            row.cell = None

    def _close_row(self):
        self._close_cell()
        self._rows.pop()
