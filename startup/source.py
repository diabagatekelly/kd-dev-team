#!/usr/bin/env python3
"""Read a file of the user's where it is, for `source.sh`: its shape, never a cell.

    python3 -I source.py describe FILE [SHEET]   the file's columns, how many rows, what kind of cell each column holds
    python3 -I source.py values FILE [SHEET]     for `scan` only: each cell worth looking for, as its column's name, a tab,
                                                 and the cell in lower case (handed on to the scan, never shown)

Reads delimited text (.csv, .tsv, .txt), a cell that spans lines included, and a workbook as a spreadsheet
program saves it (.xlsx, .xlsm), one sheet of it: the only one, or the one named. Nothing but Python's own
library is used. Exit 3 with a line starting "- REFUSED" when the file cannot be read: a file that could not
be read is never reported as empty.
"""
import csv
import io
import pathlib
import re
import sys
import zipfile
from xml.etree import ElementTree

MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RELATED = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
NUMBER = re.compile(r"^[-+]?[0-9][0-9., ]*%?$|^[-+]?[^0-9A-Za-z ]?[0-9][0-9.,]*$")
DATE = re.compile(r"^[0-9]{1,4}[-/.][0-9]{1,2}[-/.][0-9]{1,4}([ T][0-9:.]+)?$")
# The number formats a spreadsheet program shows as a date or a time (ECMA-376, 18.8.30), and any of its own with a day, month or year in it.
DATE_FORMATS = {*range(14, 23), *range(27, 37), *range(45, 48), *range(50, 59)}


class Refused(Exception):
    pass


def kind(cell):
    return "number" if NUMBER.match(cell) else "date" if DATE.match(cell) else "text"


def ordinary():
    """The words of this plugin's own texts (its skills, its routing table, its stages' texts), in lower case: a word they use is no word of
    the owner's. Read where the plugin is laid out (`skills/`, `hooks/`) and where this repository is (`steps/`)."""
    root, words = pathlib.Path(__file__).resolve().parent.parent, set()
    for pattern in ("skills/*/SKILL.md", "hooks/*.md", "steps/*/eval/*.md"):
        for path in root.glob(pattern):
            words |= set(re.findall(r"[a-z]+", path.read_text(encoding="utf-8", errors="replace").lower()))
    return words


def telling(cell, generic=frozenset()):
    """A value worth looking for: one that would tell a reader something of the file. Not a short word
    or a small number, which any text holds by chance; not an ordinary word written in lower case in the
    file, ten letters or fewer, that this plugin's own texts use (met on a real plan: a word of a module's
    name stopped a session to ask leave). A name, written with its capital, is always looked for."""
    if kind(cell) == "number":
        return (bool(re.search(r"[.,]", cell)) and len(cell) >= 4) or len(cell) >= 5
    if re.fullmatch(r"[a-z]{1,10}", cell) and cell in generic:
        return False
    return len(cell) >= 5


def delimited(path):
    """The rows of a delimited file. A cell in quotes may hold the separator, a quote mark or a line break."""
    try:
        text = path.read_bytes().decode("utf-8-sig", errors="replace")
    except OSError as error:
        raise Refused(f"the file {path} could not be read ({error.strerror})")
    first = text.split("\n", 1)[0]
    tabs, semicolons, commas = first.count("\t"), first.count(";"), first.count(",")
    separator = "\t" if path.suffix.lower() == ".tsv" or (tabs > commas and tabs >= semicolons) else ";" if semicolons > commas else ","
    try:
        return [row for row in csv.reader(io.StringIO(text, newline=""), delimiter=separator, strict=True)]
    except csv.Error as error:
        raise Refused(f"{path.name} is not delimited text a reader can follow ({error}): a quote mark is opened and never closed, or stands inside a cell")


def workbook(path, sheet):
    """The rows of one sheet of a workbook: the only one, or the one named."""
    try:
        with zipfile.ZipFile(path) as book:
            def part(name):
                return ElementTree.fromstring(book.read(name))
            sheets = [(each.get("name"), each.get(f"{RELATED}id")) for each in part("xl/workbook.xml").iter(f"{MAIN}sheet")]
            if not sheets:
                raise Refused(f"{path.name} holds no sheet")
            if sheet is None and len(sheets) > 1:
                names = ", ".join(f'"{name}"' for name, _ in sheets)
                raise Refused(f"{path.name} holds {len(sheets)} sheets ({names}): name the one to read, after the file")
            wanted = [each for each in sheets if sheet is None or each[0].strip().lower() == sheet.strip().lower()]
            if not wanted:
                raise Refused(f"{path.name} has no sheet named \"{sheet}\": it holds {', '.join(chr(34) + name + chr(34) for name, _ in sheets)}")
            targets = {each.get("Id"): each.get("Target") for each in part("xl/_rels/workbook.xml.rels")}
            target = targets[wanted[0][1]].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            shared = []
            if "xl/sharedStrings.xml" in book.namelist():
                shared = ["".join(text.text or "" for text in each.iter(f"{MAIN}t")) for each in part("xl/sharedStrings.xml").iter(f"{MAIN}si")]
            dated = []   # for each style a cell may carry, whether it shows its number as a date
            if "xl/styles.xml" in book.namelist():
                styles = part("xl/styles.xml")
                own = {int(each.get("numFmtId")): each.get("formatCode") or "" for each in styles.iter(f"{MAIN}numFmt")}
                formats = styles.find(f"{MAIN}cellXfs")
                for each in (formats if formats is not None else []):
                    number = int(each.get("numFmtId") or 0)
                    code = re.sub(r'"[^"]*"|\[[^\]]*\]|\\.', "", own.get(number, ""))
                    dated.append(number in DATE_FORMATS or bool(re.search(r"[dmyhs]", code, re.I)))
            rows = []
            for row in part(target).iter(f"{MAIN}row"):
                cells = {}
                for cell in row.iter(f"{MAIN}c"):
                    letters = re.match(r"[A-Z]+", cell.get("r") or "")
                    at = len(cells)
                    if letters:
                        at = 0
                        for letter in letters.group():
                            at = at * 26 + ord(letter) - 64
                        at -= 1
                    value = cell.find(f"{MAIN}v")
                    form = cell.get("t")
                    if form == "inlineStr":
                        text = "".join(each.text or "" for each in cell.iter(f"{MAIN}t"))
                    elif value is None or value.text is None:
                        text = ""
                    elif form == "s":
                        text = shared[int(value.text)]
                    else:
                        style = int(cell.get("s") or 0)
                        # A date is kept as a count of days: only that it is one is told, so it is written as a date of no day.
                        text = "0000-00-00" if form is None and style < len(dated) and dated[style] else value.text
                    cells[at] = text
                rows.append([cells.get(at, "") for at in range(max(cells) + 1)] if cells else [])
            return rows
    except Refused:
        raise
    except (OSError, KeyError, ValueError, IndexError, zipfile.BadZipFile, ElementTree.ParseError) as error:
        raise Refused(f"{path.name} could not be read as a workbook ({type(error).__name__}): save the sheet as CSV and name that file")


def rows_of(path, sheet):
    suffix = path.suffix.lower()
    if suffix in (".xlsx", ".xlsm"):
        return workbook(path, sheet)
    if suffix in (".xls", ".ods", ".numbers"):
        raise Refused(f"{path.name} is a workbook of a kind not read here: save the sheet as CSV, or the workbook as .xlsx, and name that file")
    if suffix in (".csv", ".tsv", ".txt"):
        return delimited(path)
    raise Refused(f"{path.name} is not delimited text (.csv, .tsv, .txt) or a workbook (.xlsx)")


def main(arguments, out=sys.stdout):
    mode, name, sheet = arguments[0], arguments[1], (arguments[2] if len(arguments) > 2 else None)
    try:
        rows = rows_of(pathlib.Path(name), sheet)
    except Refused as why:
        print(f"- REFUSED: {why}", file=out)
        return 3
    names = [cell.strip() for cell in rows[0]] if rows else []
    filled, different, kinds, count = [0] * len(names), [set() for _ in names], [""] * len(names), 0
    generic = ordinary() if mode == "values" else frozenset()
    for row in rows[1:]:
        if not any(cell.strip() for cell in row):
            continue
        count += 1
        for at, column in enumerate(names):
            value = row[at].strip() if at < len(row) else ""
            if not value:
                continue
            value = " ".join(value.split())   # a cell that spans lines is one value
            filled[at] += 1
            different[at].add(value)
            kinds[at] = kind(value) if kinds[at] in ("", kind(value)) else "mixed"
            if mode == "values" and telling(value, generic) and value != "0000-00-00":
                print(f"{column}\t{value.lower()}", file=out)
    if mode == "describe":
        print(f"- rows: {count}, columns: {len(names)}", file=out)
        for at, column in enumerate(names):
            print(f"- column {at + 1} \"{' '.join(column.split())}\": {kinds[at] or 'empty'}, {filled[at]} filled, {len(different[at])} different", file=out)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    if len(sys.argv) < 3 or sys.argv[1] not in ("describe", "values"):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
