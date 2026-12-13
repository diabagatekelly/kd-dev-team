"""Renewal: where a season ticket stands on a day, from its season's last day."""

import datetime


def lapsed(ticket, today):
    """Whether the season of a season ticket has ended by this day."""
    return datetime.date.fromisoformat(ticket["season"]) < today


def day(written):
    """A day as a person reads it, as 30 June 2026."""
    held = datetime.date.fromisoformat(written)
    return f"{held.day} {held:%B} {held.year}"
