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

Words are compared after every run of white space is made one space and the
ends are trimmed; nothing else is forgiven: not a letter's case, not a word
more or less. A link, a label or a button with no words cannot be asked for.

When a page does not hold what was asked for (no such link, two such links,
a button outside the named row, a field with no label), the call raises
`Refused`, which is both an AssertionError and a LookupError, and says what
the page does hold. When nothing answers at an address it raises `NoAnswer`.
A page sent with an error status is a page, not an exception.
"""

import datetime
import email.utils
import http.client
import urllib.parse
from html.parser import HTMLParser

# How long one request may take, in seconds. The product may itself wait 10
# seconds for its provider, so this must stay well above 20.
WAIT = 60

# How many redirects in a row are followed before the person gives up.
MOST_REDIRECTS = 20

_REDIRECTS = (301, 302, 303, 307, 308)

# Tags that sit inside a line of words: they put no gap between the words
# on either side. Every other tag is read as a gap.
_INLINE = {"a", "abbr", "b", "bdi", "bdo", "big", "cite", "code", "data", "del", "dfn", "em", "font", "i",
           "ins", "kbd", "label", "mark", "q", "s", "samp", "small", "span", "strong", "sub", "sup", "time",
           "tt", "u", "var", "wbr"}
# Tags whose inside a person never reads.
_UNSEEN = {"script", "style", "template", "title"}
# Tags that never have an inside.
_VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# Kinds of <input> that are buttons, and kinds that cannot be typed in.
_BUTTON_KINDS = {"submit", "button", "reset", "image"}
_NOT_TYPED = {"hidden", "checkbox", "radio", "file", "select"} | _BUTTON_KINDS


class Refused(AssertionError, LookupError):
    """The page does not hold what was asked for, or holds more than one of it."""


class NoAnswer(ConnectionError):
    """Nothing answered at an address, or the answer broke off."""


def person():
    """A new person: cookies of their own, no page open yet."""
    return Person()


def _words(text):
    """The text with every run of white space made one space and the ends trimmed."""
    return " ".join(text.split())


class _Thing:
    """A link, a label, a form, a table row, or something inside a form."""

    def __init__(self, **said):
        self.__dict__.update(said)


class _Page(HTMLParser):
    """What a person can read and do on one page, taken from its source."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.base = None
        self.links, self.labels, self.forms, self.buttons, self.controls = [], [], [], [], []
        self._said = []
        self._open = []            # the things whose words are still being gathered
        self._unseen = None        # [tag, how many of it are open] while inside something not read
        self._form = None
        self._link = self._label = self._button = self._textarea = self._select = self._option = None
        self._rows = []            # the table rows now open, the innermost last
        self._tables = 0
        self.feed(source)
        self.close()
        for thing in (self._link, self._label, self._button, self._textarea, self._option):
            self._finish(thing)
        while self._rows:
            self._end_row()
        self.text = _words("".join(self._said))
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
            thing.words = _words("".join(thing.parts))

    def handle_data(self, data):
        if self._textarea is not None:
            self._textarea.parts.append(data)
        else:
            self._say(data)

    # ---- tags ------------------------------------------------------------

    def handle_starttag(self, tag, attrs):
        attrs = {name: (value or "") for name, value in attrs}
        if self._unseen is not None:
            if tag == self._unseen[0]:
                self._unseen[1] += 1
        elif tag in _UNSEEN or ("hidden" in attrs and tag not in _VOID):
            self._unseen = [tag, 1]
        seen = self._unseen is None and "hidden" not in attrs
        if tag not in _INLINE:
            self._say(" ")
        if tag == "base":
            if self.base is None and attrs.get("href"):
                self.base = attrs["href"]
        elif tag == "a":
            self._finish(self._link)
            self._link = None
            if "href" in attrs:
                self._link = self._begin(_Thing(href=attrs["href"], seen=seen, words=""))
                self.links.append(self._link)
        elif tag == "form":
            self._form = _Thing(action=attrs.get("action", ""), method=attrs.get("method", ""),
                                enctype=attrs.get("enctype", ""), id=attrs.get("id"))
            self.forms.append(self._form)
        elif tag == "label":
            self._finish(self._label)
            self._label = self._begin(_Thing(to=attrs.get("for"), inside=[], seen=seen, words=""))
            self.labels.append(self._label)
        elif tag == "button":
            self._finish(self._button)
            kind = (attrs.get("type") or "submit").lower()
            # A browser takes a <button> of any other type as one that sends its form.
            kind = kind if kind in ("button", "reset") else "submit"
            self._button = self._begin(self._control(attrs, kind, seen))
            self.buttons.append(self._button)
        elif tag == "input":
            kind = (attrs.get("type") or "text").lower()
            control = self._control(attrs, kind, seen)
            if kind in _BUTTON_KINDS:
                control.words = _words(control.value)
                self.buttons.append(control)
                if seen:
                    self._say(control.words + " ")
            else:
                self._labelled(control)
        elif tag == "textarea":
            self._textarea = self._labelled(self._control(attrs, "textarea", seen))
            self._textarea.parts = []
        elif tag == "select":
            self._select = self._labelled(self._control(attrs, "select", seen))
            self._select.options = []
        elif tag == "option":
            self._end_option()
            if self._select is not None:
                self._option = self._begin(_Thing(value=attrs.get("value"), chosen="selected" in attrs, words=""))
                self._select.options.append(self._option)
        elif tag == "table":
            self._tables += 1
        elif tag == "tr":
            if self._rows and self._rows[-1].table == self._tables:
                self._end_row()
            self._rows.append(_Thing(cells=[], cell=None, table=self._tables))
        elif tag in ("td", "th"):
            if self._rows and self._rows[-1].table == self._tables:
                self._end_cell()
                self._rows[-1].cell = self._begin(_Thing())

    def handle_endtag(self, tag):
        if self._unseen is not None and tag == self._unseen[0]:
            self._unseen[1] -= 1
            if not self._unseen[1]:
                self._unseen = None
        if tag == "a":
            self._finish(self._link)
            self._link = None
        elif tag == "form":
            self._form = None
        elif tag == "label":
            self._finish(self._label)
            self._label = None
        elif tag == "button":
            self._finish(self._button)
            self._button = None
        elif tag == "textarea" and self._textarea is not None:
            text = "".join(self._textarea.parts)
            # A browser drops one line end straight after <textarea>.
            self._textarea.value = text[1:] if text.startswith("\n") else text
            self._textarea = None
        elif tag == "option":
            self._end_option()
        elif tag == "select":
            self._end_option()
            self._select = None
        elif tag in ("td", "th"):
            if self._rows and self._rows[-1].table == self._tables:
                self._end_cell()
        elif tag == "tr":
            if self._rows and self._rows[-1].table == self._tables:
                self._end_row()
        elif tag == "table":
            while self._rows and self._rows[-1].table >= self._tables:
                self._end_row()
            self._tables = max(self._tables - 1, 0)
        if tag not in _INLINE:
            self._say(" ")

    # ---- the pieces ------------------------------------------------------

    def _control(self, attrs, kind, seen):
        """Something inside a form: a field, a box to tick, a list to choose from, a button."""
        control = _Thing(kind=kind, name=attrs.get("name", ""), value=attrs.get("value", ""), id=attrs.get("id"),
                         form=self._form, form_id=attrs.get("form"), disabled="disabled" in attrs,
                         readonly="readonly" in attrs, checked="checked" in attrs, has_value="value" in attrs,
                         many="multiple" in attrs, action=attrs.get("formaction", ""),
                         method=attrs.get("formmethod", ""), enctype=attrs.get("formenctype", ""),
                         row=self._rows[-1] if self._rows else None, seen=seen, words="")
        self.controls.append(control)
        return control

    def _labelled(self, control):
        if self._label is not None:
            self._label.inside.append(control)
        return control

    def _end_option(self):
        self._finish(self._option)
        self._option = None

    def _end_cell(self):
        row = self._rows[-1]
        if row.cell is not None:
            self._finish(row.cell)
            row.cells.append(row.cell.words)
            row.cell = None

    def _end_row(self):
        self._end_cell()
        self._rows.pop()


class Person:
    """One person at one browser. Made by `drive.person()`."""

    def __init__(self):
        self._cookies = {}         # (host, port) -> {(name, path): value}
        self._asked = []
        self._address = None
        self._status = None
        self._source = None
        self._page = None
        self._typed = {}           # field -> what this person typed in it, on the page now shown

    # ---- what a person does ----------------------------------------------

    def open(self, address):
        """Asks for the absolute address with GET and follows redirects. The page reached becomes this person's page."""
        parts = urllib.parse.urlsplit(address)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            raise Refused("%r is not a whole address: it must begin http:// or https:// and name a host" % (address,))
        self._ask("GET", address)

    def follow(self, words):
        """Follows the one link whose words are exactly `words`."""
        page = self._shown()
        links = [link for link in page.links if link.seen]
        found = [link for link in links if words and link.words == words]
        if len(found) != 1:
            raise Refused("%s read exactly %r on %s; its links read: %r"
                          % (_count(len(found), "link"), words, self._address, [link.words for link in links]))
        self._ask("GET", self._joined(found[0].href))

    def fill(self, label, value):
        """Types `value` in the one field whose label is exactly `label`. Nothing is sent until a button is pressed."""
        page = self._shown()
        labels = [each for each in page.labels if each.seen]
        named = [each for each in labels if label and each.words == label]
        if not named:
            raise Refused("no field is labelled exactly %r on %s; its labels read: %r"
                          % (label, self._address, [each.words for each in labels]))
        fields = []
        for each in named:
            if each.to is not None:
                field = next((c for c in page.controls if c.id == each.to), None)
            else:
                field = each.inside[0] if each.inside else None
            if field is None:
                raise Refused("the label %r on %s belongs to no field" % (label, self._address))
            if field not in fields:
                fields.append(field)
        if len(fields) != 1:
            raise Refused("%d fields are labelled exactly %r on %s" % (len(fields), label, self._address))
        field = fields[0]
        if field.kind in _NOT_TYPED or not field.seen:
            raise Refused("what is labelled %r on %s cannot be typed in" % (label, self._address))
        if field.disabled or field.readonly:
            raise Refused("the field labelled %r on %s is closed to typing" % (label, self._address))
        self._typed[field] = str(value)

    def press(self, words, row=None):
        """Presses the one button whose words are exactly `words`, sending its form as the page now shown says,
        with what was typed, and follows redirects. With `row`, the one such button in the table row whose first
        cell reads exactly `row`. The page is not loaded again first."""
        page = self._shown()
        buttons = [button for button in page.buttons if button.seen]
        where = "on %s" % self._address
        if row is not None:
            buttons = [b for b in buttons if b.row is not None and b.row.cells and b.row.cells[0] == row]
            where = "in the row whose first cell reads exactly %r, on %s" % (row, self._address)
        found = [button for button in buttons if words and button.words == words]
        if len(found) != 1:
            raise Refused("%s read exactly %r %s; the buttons there read: %r"
                          % (_count(len(found), "button"), words, where, [button.words for button in buttons]))
        button = found[0]
        if button.disabled:
            raise Refused("the button %r %s cannot be pressed: it is disabled" % (words, where))
        if button.kind != "submit":
            raise Refused("the button %r %s sends nothing without a script (its type is %s)"
                          % (words, where, button.kind))
        form = button.form
        if form is None:
            raise Refused("the button %r %s is in no form, so pressing it sends nothing" % (words, where))
        method = (button.method or form.method or "get").lower()
        if method not in ("get", "post"):
            raise Refused("the form of the button %r %s is sent by %r, which this helper cannot do"
                          % (words, where, method))
        action = button.action or form.action
        target = self._joined(action) if action else self._address
        sent = urllib.parse.urlencode(self._held(page, form, button))
        if method == "get":
            self._ask("GET", urllib.parse.urlunsplit(urllib.parse.urlsplit(target)._replace(query=sent)))
            return
        enctype = (button.enctype or form.enctype or "application/x-www-form-urlencoded").lower()
        if enctype != "application/x-www-form-urlencoded":
            raise Refused("the form of the button %r %s is sent as %s, which this helper cannot do"
                          % (words, where, enctype))
        self._ask("POST", target, sent.encode("ascii"), enctype)

    # ---- what a person reads ---------------------------------------------

    def text(self):
        """The words of the page now shown, as a person reads them: entities decoded, button words included, no
        title, script or style, nothing marked hidden, every run of white space one space."""
        return self._shown().text

    def source(self):
        """The page now shown as it was sent, decoded."""
        self._shown()
        return self._source

    def status(self):
        """The status the page now shown was sent with (the last reply, after redirects)."""
        self._shown()
        return self._status

    def address(self):
        """The whole address of the page now shown, query included (the last asked for, after redirects)."""
        self._shown()
        return self._address

    def addresses(self):
        """Every address this person's browser has asked for, in order, redirects included."""
        return list(self._asked)

    # ---- inside ----------------------------------------------------------

    def _shown(self):
        if self._page is None:
            raise Refused("this person has no page open yet")
        return self._page

    def _joined(self, href):
        base = urllib.parse.urljoin(self._address, self._page.base) if self._page.base else self._address
        return urllib.parse.urljoin(base, href)

    def _held(self, page, form, pressed):
        """The names and values a browser sends for this form when this button is pressed, in the page's order."""
        pairs = []
        for control in page.controls:
            if control.form is not form or control.disabled or not control.name:
                continue
            if control.kind in _BUTTON_KINDS:
                if control is pressed:
                    pairs.append((control.name, control.value))
            elif control.kind in ("checkbox", "radio"):
                if control.checked:
                    pairs.append((control.name, control.value if control.has_value else "on"))
            elif control.kind == "select":
                options = control.options
                chosen = [option for option in options if option.chosen]
                if not control.many:
                    chosen = chosen[-1:] or options[:1]
                for option in chosen:
                    pairs.append((control.name, option.words if option.value is None else option.value))
            elif control.kind != "file":
                pairs.append((control.name, self._typed.get(control, control.value)))
        return pairs

    def _ask(self, method, address, body=None, kind=None):
        """Asks for an address, follows redirects, and makes the page reached this person's page."""
        for _ in range(MOST_REDIRECTS + 1):
            address = urllib.parse.urldefrag(address)[0]
            parts = urllib.parse.urlsplit(address)
            if parts.scheme not in ("http", "https") or not parts.hostname:
                raise Refused("the page sent this person to %r, which is no address a browser can ask for"
                              % (address,))
            status, headers, raw = self._one(method, address, parts, body, kind)
            location = headers.get("Location")
            if status in _REDIRECTS and location:
                address = urllib.parse.urljoin(address, location.strip())
                if status == 303 or (status in (301, 302) and method == "POST"):
                    method, body, kind = "GET", None, None
                continue
            charset = headers.get_content_charset() or "utf-8"
            try:
                source = raw.decode(charset, "replace")
            except LookupError:
                source = raw.decode("utf-8", "replace")
            self._address, self._status, self._source = address, status, source
            self._page = _Page(source)
            self._typed = {}
            return
        raise Refused("more than %d redirects in a row; the last addresses asked for: %r"
                      % (MOST_REDIRECTS, self._asked[-3:]))

    def _one(self, method, address, parts, body, kind):
        """One request and its reply: (status, headers, bytes). Cookies are sent and kept."""
        port = parts.port or (443 if parts.scheme == "https" else 80)
        place = (parts.hostname.lower(), port)
        path = urllib.parse.quote(parts.path or "/", safe="/%:@!$&'()*+,;=~-._")
        headers = {"Accept": "text/html,*/*;q=0.8", "User-Agent": "drive", "Connection": "close"}
        cookies = self._cookies_for(place, path)
        if cookies:
            headers["Cookie"] = cookies
        if method == "POST":
            body = body or b""
            headers["Content-Type"] = kind or "application/x-www-form-urlencoded"
            if self._address:        # as a browser says where a form was sent from: a product may refuse a form that does not say
                held = urllib.parse.urlsplit(self._address)
                headers["Origin"] = "%s://%s" % (held.scheme, held.netloc)
        target = path + ("?" + urllib.parse.quote(parts.query, safe="/%:@!$&'()*+,;=~-._?") if parts.query else "")
        made = http.client.HTTPSConnection if parts.scheme == "https" else http.client.HTTPConnection
        connection = made(parts.hostname, port, timeout=WAIT)
        self._asked.append(address)
        try:
            connection.request(method, target, body=body, headers=headers)
            reply = connection.getresponse()
            status, got, raw = reply.status, reply.msg, reply.read()
        except (OSError, http.client.HTTPException) as error:
            raise NoAnswer("no answer to %s %s: %s" % (method, address, error or type(error).__name__)) from error
        finally:
            connection.close()
        for line in got.get_all("Set-Cookie") or []:
            self._keep_cookie(place, path, line)
        return status, got, raw

    def _cookies_for(self, place, path):
        held = self._cookies.get(place, {})
        fitting = [(name, at, value) for (name, at), value in held.items()
                   if path == at or path.startswith(at if at.endswith("/") else at + "/")]
        fitting.sort(key=lambda cookie: -len(cookie[1]))
        return "; ".join("%s=%s" % (name, value) for name, _, value in fitting)

    def _keep_cookie(self, place, path, line):
        """Keeps or drops one cookie, for this person and the address that set it and no other."""
        first, _, rest = line.partition(";")
        name, equals, value = first.partition("=")
        name, value = name.strip(), value.strip()
        if not equals or not name:
            return
        said = {}
        for piece in rest.split(";"):
            key, _, held = piece.partition("=")
            said[key.strip().lower()] = held.strip()
        at = said.get("path", "")
        if not at.startswith("/"):
            at = path[:path.rfind("/")] or "/"
        gone = False
        if "max-age" in said:
            try:
                gone = int(said["max-age"]) <= 0
            except ValueError:
                pass
        elif said.get("expires"):
            try:
                until = email.utils.parsedate_to_datetime(said["expires"])
                if until.tzinfo is None:
                    until = until.replace(tzinfo=datetime.timezone.utc)
                gone = until <= datetime.datetime.now(datetime.timezone.utc)
            except (TypeError, ValueError):
                pass
        held = self._cookies.setdefault(place, {})
        if gone:
            held.pop((name, at), None)
        else:
            held[(name, at)] = value


def _count(number, what):
    if number == 0:
        return "no %s" % what
    return "%d %ss" % (number, what)
