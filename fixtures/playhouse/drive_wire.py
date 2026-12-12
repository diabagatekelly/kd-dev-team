"""One person's requests, the cookies their browser keeps, and what a form sends.

Part of the helper that drives pages (`drive.py`), kept in a file of its own for its length:
it is loaded by `drive.py` and by nothing else.
"""

import contextlib
import datetime
import email.utils
import http.client
import urllib.parse

# How long one request may take, in seconds. The product may itself wait 10
# seconds for its provider, so this must stay well above 20.
WAIT = 60

_SAFE = "/%:@!$&'()*+,;=~-._"
_UTC = datetime.timezone(datetime.timedelta(0))


class NoAnswer(ConnectionError):
    """Nothing answered at an address, or the answer broke off."""


class Wire:
    """What one browser sends and keeps: every address asked for, and its cookies."""

    def __init__(self):
        self.cookies = {}  # (host, port) -> {(name, path): value}
        self.asked = []

    def one(self, method, address, body, kind, sent_from):
        """One request and its reply: (status, headers, bytes). Cookies are sent and kept.
        `sent_from` is the address of the page a form was sent from, or None."""
        parts = urllib.parse.urlsplit(address)
        port = parts.port or (443 if parts.scheme == "https" else 80)
        place = (parts.hostname.lower(), port)
        path = urllib.parse.quote(parts.path or "/", safe=_SAFE)
        headers = {"Accept": "text/html,*/*;q=0.8", "User-Agent": "drive", "Connection": "close"}
        cookies = self._cookies_for(place, path)
        if cookies:
            headers["Cookie"] = cookies
        if method == "POST":
            body = body or b""
            headers["Content-Type"] = kind or "application/x-www-form-urlencoded"
            if sent_from:
                # As a browser says where a form was sent from: a product may refuse one that
                # does not say.
                held = urllib.parse.urlsplit(sent_from)
                headers["Origin"] = f"{held.scheme}://{held.netloc}"
        query = "?" + urllib.parse.quote(parts.query, safe=_SAFE + "?") if parts.query else ""
        secure = parts.scheme == "https"
        made = http.client.HTTPSConnection if secure else http.client.HTTPConnection
        connection = made(parts.hostname, port, timeout=WAIT)
        self.asked.append(address)
        try:
            connection.request(method, path + query, body=body, headers=headers)
            reply = connection.getresponse()
            status, got, raw = reply.status, reply.msg, reply.read()
        except (OSError, http.client.HTTPException) as error:
            why = error or type(error).__name__
            raise NoAnswer(f"no answer to {method} {address}: {why}") from error
        finally:
            connection.close()
        for line in got.get_all("Set-Cookie") or []:
            self._keep_cookie(place, path, line)
        return status, got, raw

    def _cookies_for(self, place, path):
        held = self.cookies.get(place, {})
        fitting = [
            (name, at, value)
            for (name, at), value in held.items()
            if path == at or path.startswith(at if at.endswith("/") else at + "/")
        ]
        fitting.sort(key=lambda cookie: -len(cookie[1]))
        return "; ".join(f"{name}={value}" for name, _, value in fitting)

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
            at = path[: path.rfind("/")] or "/"
        held = self.cookies.setdefault(place, {})
        if _gone(said):
            held.pop((name, at), None)
        else:
            held[name, at] = value


def _gone(said):
    """Whether a cookie's own words say it is over: an age of nothing, or a day gone by."""
    gone = False
    if "max-age" in said:
        with contextlib.suppress(ValueError):
            gone = int(said["max-age"]) <= 0
    elif said.get("expires"):
        try:
            until = email.utils.parsedate_to_datetime(said["expires"])
            if until.tzinfo is None:
                until = until.replace(tzinfo=_UTC)
            gone = until <= datetime.datetime.now(_UTC)
        except (TypeError, ValueError):
            pass
    return gone


def held(controls, form, pressed, typed):
    """The names and values a browser sends for this form when this button is pressed, in the
    page's order. `typed` is what the person typed, by field."""
    pairs = []
    for control in controls:
        if control.form is form and not control.disabled and control.name:
            pairs += [(control.name, value) for value in _values(control, pressed, typed)]
    return pairs


def _values(control, pressed, typed):
    """What one named thing of a form sends: no value, one, or one for each choice made."""
    if control.kind in ("submit", "button", "reset", "image"):
        return [control.value] if control is pressed else []
    if control.kind in ("checkbox", "radio"):
        return [control.value if control.has_value else "on"] if control.checked else []
    if control.kind == "select":
        chosen = [option for option in control.options if option.chosen]
        if not control.many:
            chosen = chosen[-1:] or control.options[:1]
        return [option.words if option.value is None else option.value for option in chosen]
    return [] if control.kind == "file" else [typed.get(control, control.value)]
