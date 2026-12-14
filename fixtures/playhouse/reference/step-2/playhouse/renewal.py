"""Renewal: where a season ticket stands on a day, from its season's last day, and its renewal,
whose payment is asked for under a reference of its own."""

import datetime
import secrets

from playhouse import records

# How a renewal stands from when it is recorded until PayRight's answer to its payment is kept.
NOT_KNOWN = "not yet known"


def lapsed(ticket, today):
    """Whether the season of a season ticket has ended by this day."""
    return datetime.date.fromisoformat(ticket["season"]) < today


def day(written):
    """A day as a person reads it, as 30 June 2026."""
    held = datetime.date.fromisoformat(written)
    return f"{held.day} {held:%B} {held.year}"


def pay(kept, payright, code, token):
    """A subscriber is back from the card form: their renewal is recorded as waiting for its
    payment, which is then asked for under a reference made for this attempt, and how it stands is
    recorded. Nothing is sent where they bring no card's token or one already sent, or where a
    payment of theirs is being taken or not yet known."""
    held = kept["renewals"].get(code, {"sent": []})
    if not token or token in held["sent"] or held.get("stands") in ("pending", NOT_KNOWN):
        return
    pence = int(kept["tickets"][code]["price"].replace(".", ""))
    sent = [*held["sent"], token]
    renewing = {"stands": NOT_KNOWN, "reference": secrets.token_hex(), "sent": sent}
    kept["renewals"][code] = renewing
    records.keep(kept)
    renewing["stands"] = payright.take(pence, token, renewing["reference"])
    records.keep(kept)
