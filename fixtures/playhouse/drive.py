"""The helper that drives pages: a person at a browser that runs no script.

Python 3, standard library only. What it is asked to be is in `outside.md`,
"The helper that drives pages"; what it is tried on is `test_drive.py`.

    person = drive.person()            a new person: cookies of their own, no page yet
    person.open(address)               asks for an absolute address and follows redirects
    person.follow(words)               follows the one link whose words are exactly `words`
    person.fill(label, value)          types `value` in the one field labelled exactly `label`
    person.press(words, row=None)      presses the one button whose words are exactly `words`;
                                       with `row`, the one in the table row whose first cell
                                       reads exactly `row`
    person.text()                      the words of the page as a person reads them
    person.source()                    the page as it was sent, decoded
    person.status()                    the status the page was sent with
    person.address()                   the address of the page now shown
    person.addresses()                 every address asked for so far, in order
    person.headers()                   the headers the page now shown was sent with, by name in
                                       small letters

Words are compared after every run of white space is made one space and the
ends are trimmed; nothing else is forgiven: not a letter's case, not a word
more or less. A link, a label or a button with no words cannot be asked for.

When a page does not hold what was asked for (no such link, two such links,
a button outside the named row, a field with no label), the call raises
`Refused`, which is both an AssertionError and a LookupError, and says what
the page does hold. When nothing answers at an address it raises `NoAnswer`.
A page sent with an error status is a page, not an exception.

Three files, for their length: this one, `drive_page.py` (a page as a person reads it) and
`drive_wire.py` (one request, and the cookies kept). They are kept together and loaded from
here by their paths, so the helper is used the same as `tests.drive` in a build and as
`drive` where it is tried.
"""

import importlib.util
import pathlib
import urllib.parse


def _beside(name):
    """A file of this helper's kept beside this one, loaded by its path."""
    path = pathlib.Path(__file__).with_name(f"drive_{name}.py")
    spec = importlib.util.spec_from_file_location(f"{__name__}_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_page, _wire = _beside("page"), _beside("wire")
WAIT = _wire.WAIT
NoAnswer = _wire.NoAnswer

# How many redirects in a row are followed before the person gives up.
MOST_REDIRECTS = 20

_REDIRECTS = (301, 302, 303, 307, 308)


class Refused(AssertionError, LookupError):
    """The page does not hold what was asked for, or holds more than one of it."""


def person():
    """A new person: cookies of their own, no page open yet."""
    return Person()


class Person:
    """One person at one browser. Made by `drive.person()`."""

    def __init__(self):
        self._wire = _wire.Wire()
        self._address = self._status = self._source = self._headers = self._page = None
        self._typed = {}  # field -> what this person typed in it, on the page now shown

    # ---- what a person does ----------------------------------------------

    def open(self, address):
        """Asks for the absolute address with GET and follows redirects. The page reached becomes
        this person's page."""
        parts = urllib.parse.urlsplit(address)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            raise Refused(
                f"{address!r} is not a whole address: it must begin http:// or https:// "
                "and name a host"
            )
        self._ask("GET", address)

    def follow(self, words):
        """Follows the one link whose words are exactly `words`."""
        page = self._shown()
        links = [link for link in page.links if link.seen]
        found = [link for link in links if words and link.words == words]
        if len(found) != 1:
            raise Refused(
                f"{_count(len(found), 'link')} read exactly {words!r} on {self._address}; "
                f"its links read: {[link.words for link in links]!r}"
            )
        self._ask("GET", self._joined(found[0].href))

    def fill(self, label, value):
        """Types `value` in the one field whose label is exactly `label`. Nothing is sent until a
        button is pressed."""
        field = self._field(label)
        if field.kind in _page.NOT_TYPED or not field.seen:
            raise Refused(f"what is labelled {label!r} on {self._address} cannot be typed in")
        if field.disabled or field.readonly:
            raise Refused(f"the field labelled {label!r} on {self._address} is closed to typing")
        self._typed[field] = str(value)

    def press(self, words, row=None):
        """Presses the one button whose words are exactly `words`, sending its form as the page
        now shown says, with what was typed, and follows redirects. With `row`, the one such
        button in the table row whose first cell reads exactly `row`. The page is not loaded
        again first."""
        page = self._shown()
        button, where = self._button(page, words, row)
        form = button.form
        if form is None:
            raise Refused(
                f"the button {words!r} {where} is in no form, so pressing it sends nothing"
            )
        method = (button.method or form.method or "get").lower()
        if method not in ("get", "post"):
            raise Refused(
                f"the form of the button {words!r} {where} is sent by {method!r}, "
                "which this helper cannot do"
            )
        action = button.action or form.action
        target = self._joined(action) if action else self._address
        sent = urllib.parse.urlencode(_wire.held(page.controls, form, button, self._typed))
        if method == "get":
            asked = urllib.parse.urlsplit(target)._replace(query=sent)
            self._ask("GET", urllib.parse.urlunsplit(asked))
            return
        enctype = (button.enctype or form.enctype or "application/x-www-form-urlencoded").lower()
        if enctype != "application/x-www-form-urlencoded":
            raise Refused(
                f"the form of the button {words!r} {where} is sent as {enctype}, "
                "which this helper cannot do"
            )
        self._ask("POST", target, sent.encode("ascii"), enctype)

    # ---- what a person reads ---------------------------------------------

    def text(self):
        """The words of the page now shown, as a person reads them: entities decoded, button
        words included, no title, script or style, nothing marked hidden, every run of white
        space one space."""
        return self._shown().text

    def source(self):
        """The page now shown as it was sent, decoded."""
        self._shown()
        return self._source

    def status(self):
        """The status the page now shown was sent with (the last reply, after redirects)."""
        self._shown()
        return self._status

    def headers(self):
        """The headers the page now shown was sent with (the last reply, after redirects):
        each by its name in small letters. One sent more than once has its values joined by
        a comma and a space."""
        self._shown()
        return dict(self._headers)

    def address(self):
        """The whole address of the page now shown, query included (the last asked for, after
        redirects)."""
        self._shown()
        return self._address

    def addresses(self):
        """Every address this person's browser has asked for, in order, redirects included."""
        return list(self._wire.asked)

    # ---- inside ----------------------------------------------------------

    def _shown(self):
        if self._page is None:
            raise Refused("this person has no page open yet")
        return self._page

    def _joined(self, href):
        base = self._address
        if self._page.base:
            base = urllib.parse.urljoin(self._address, self._page.base)
        return urllib.parse.urljoin(base, href)

    def _field(self, label):
        """The one field whose label is exactly `label`, on the page now shown."""
        page = self._shown()
        labels = [each for each in page.labels if each.seen]
        named = [each for each in labels if label and each.words == label]
        if not named:
            raise Refused(
                f"no field is labelled exactly {label!r} on {self._address}; "
                f"its labels read: {[each.words for each in labels]!r}"
            )
        fields = []
        for each in named:
            if each.to is not None:
                field = next((c for c in page.controls if c.id == each.to), None)
            else:
                field = each.inside[0] if each.inside else None
            if field is None:
                raise Refused(f"the label {label!r} on {self._address} belongs to no field")
            if field not in fields:
                fields.append(field)
        if len(fields) != 1:
            raise Refused(f"{len(fields)} fields are labelled exactly {label!r} on {self._address}")
        return fields[0]

    def _button(self, page, words, row):
        """(the one button whose words are exactly `words`, where it was looked for)."""
        buttons = [button for button in page.buttons if button.seen]
        where = f"on {self._address}"
        if row is not None:
            buttons = [b for b in buttons if b.row is not None and b.row.cells[:1] == [row]]
            where = f"in the row whose first cell reads exactly {row!r}, on {self._address}"
        found = [button for button in buttons if words and button.words == words]
        if len(found) != 1:
            raise Refused(
                f"{_count(len(found), 'button')} read exactly {words!r} {where}; "
                f"the buttons there read: {[button.words for button in buttons]!r}"
            )
        button = found[0]
        if button.disabled:
            raise Refused(f"the button {words!r} {where} cannot be pressed: it is disabled")
        if button.kind != "submit":
            raise Refused(
                f"the button {words!r} {where} sends nothing without a script "
                f"(its type is {button.kind})"
            )
        return button, where

    def _ask(self, method, address, body=None, kind=None):
        """Asks for an address, follows redirects, and makes the page reached this person's
        page."""
        for _ in range(MOST_REDIRECTS + 1):
            address = urllib.parse.urldefrag(address)[0]
            parts = urllib.parse.urlsplit(address)
            if parts.scheme not in ("http", "https") or not parts.hostname:
                raise Refused(
                    f"the page sent this person to {address!r}, which is no address a browser "
                    "can ask for"
                )
            status, headers, raw = self._wire.one(method, address, body, kind, self._address)
            location = headers.get("Location")
            if status in _REDIRECTS and location:
                address = urllib.parse.urljoin(address, location.strip())
                if status == 303 or (status in (301, 302) and method == "POST"):
                    method, body, kind = "GET", None, None
                continue
            self._arrived(address, status, headers, raw)
            return
        raise Refused(
            f"more than {MOST_REDIRECTS} redirects in a row; the last addresses asked for: "
            f"{self._wire.asked[-3:]!r}"
        )

    def _arrived(self, address, status, headers, raw):
        """The page reached becomes this person's page, and what they had typed is gone."""
        charset = headers.get_content_charset() or "utf-8"
        try:
            source = raw.decode(charset, "replace")
        except LookupError:
            source = raw.decode("utf-8", "replace")
        self._address, self._status, self._source = address, status, source
        self._headers = {}
        for name, value in headers.items():
            held = self._headers.get(name.lower())
            self._headers[name.lower()] = value if held is None else f"{held}, {value}"
        self._page = _page.Page(source)
        self._typed = {}


def _count(number, what):
    if number == 0:
        return f"no {what}"
    return f"{number} {what}s"
