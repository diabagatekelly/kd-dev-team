"""Renewal records: what the product keeps, and the office's files loaded into it."""

import csv
import datetime
import json
import pathlib
import re

KEPT = pathlib.Path("data/playhouse.db")
TICKETS = ["subscriber", "email", "seat", "season", "price", "link code"]
PEOPLE = ["name", "link code", "may refund"]
REFUSAL = "{path}, line {line} is not written as the office's files are: nothing was loaded"


class Refused(Exception):
    """A file is not written as the office's files are: which file, and which of its lines."""

    def __init__(self, path, line):
        super().__init__(REFUSAL.format(path=path, line=line))


class Unreadable(Exception):
    """What is kept cannot be read: which file."""


def is_day(value):
    try:
        return datetime.date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


WRITTEN = {
    "season": is_day,
    "price": re.compile(r"\d+\.\d\d").fullmatch,
    "link code": re.compile(r"[A-Za-z0-9]{16,64}").fullmatch,
    "may refund": ("yes", "no").__contains__,
}


def load(tickets, people):
    """The office's two files loaded, or both refused: a season ticket whose link code is new is
    added, one whose link code is held is replaced, and the office's people are the file's."""
    codes = set()
    sheet, office = rows(tickets, TICKETS, codes), rows(people, PEOPLE, codes)
    may = [line for line, row in office if row["may refund"] == "yes"]
    if len(may) != 1:
        raise Refused(people, may[1] if may else len(office) + 1)
    held = kept()
    held["tickets"].update({row["link code"]: row for _line, row in sheet})
    held["people"] = {row["link code"]: row for _line, row in office}
    keep(held)


def rows(path, columns, codes):
    """The rows of one file, each as it is written there: [(its line, the row)]. `codes` is every
    link code met so far, in either file."""
    first, *lines = pathlib.Path(path).read_bytes().splitlines()
    if first != ",".join(columns).encode():
        raise Refused(path, 1)
    found = []
    for number, line in enumerate(lines, 2):
        try:
            values = next(csv.reader([line.decode("utf-8")]), [])
        except UnicodeDecodeError:
            raise Refused(path, number) from None
        row = dict(zip(columns, values, strict=False))
        if len(values) != len(columns) or row["link code"] in codes:
            raise Refused(path, number)
        if not all(WRITTEN[name](row[name]) for name in WRITTEN if name in row):
            raise Refused(path, number)
        codes.add(row["link code"])
        found.append((number, row))
    return found


def kept():
    """What is kept: the season tickets and the office's people, each by its link code, and each
    renewal by its season ticket's. What cannot be read is not started on."""
    if not KEPT.is_file():
        return {"tickets": {}, "people": {}, "renewals": {}}
    try:
        return json.loads(KEPT.read_text(encoding="utf-8"))
    except ValueError:
        raise Unreadable(f"{KEPT} cannot be read: nothing was changed") from None


def keep(held):
    """All of it kept, through a restart."""
    KEPT.parent.mkdir(exist_ok=True)
    written = KEPT.with_name(KEPT.name + ".new")  # written whole beside it, then put in its place
    written.write_text(json.dumps(held), encoding="utf-8")
    written.replace(KEPT)
