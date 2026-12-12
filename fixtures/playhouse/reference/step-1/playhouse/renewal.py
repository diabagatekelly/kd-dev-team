"""Renewal: where a season ticket stands, from its season's last day and the machine's date."""

import datetime


def lapsed(ticket):
    """Whether the season of a season ticket has ended."""
    return datetime.date.fromisoformat(ticket["season"]) < datetime.date.today()


def day(written):
    """A day as a person reads it, as 30 June 2026."""
    held = datetime.date.fromisoformat(written)
    return f"{held.day} {held:%B} {held.year}"
