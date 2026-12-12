"""Renewal: where a season ticket stands, from its season's last day and the machine's date, and
its renewal, whose payment is asked for under a reference of its own."""

import datetime
import secrets

from playhouse import records


def lapsed(ticket):
    """Whether the season of a season ticket has ended."""
    return datetime.date.fromisoformat(ticket["season"]) < datetime.date.today()


def day(written):
    """A day as a person reads it, as 30 June 2026."""
    held = datetime.date.fromisoformat(written)
    return f"{held.day} {held:%B} {held.year}"


def pay(kept, payright, code, token):
    """A subscriber is back from the card form: their renewal is recorded with how its payment
    stands, asked for under a reference made for this attempt. Nothing is sent where they bring no
    card's token or one already sent, or where a payment of theirs is being taken."""
    held = kept["renewals"].get(code, {"sent": []})
    if not token or token in held["sent"] or held.get("stands") == "pending":
        return
    pence = int(kept["tickets"][code]["price"].replace(".", ""))
    stands = payright.take(pence, token, secrets.token_hex())
    kept["renewals"][code] = {"stands": stands, "sent": [*held["sent"], token]}
    records.keep(kept)
