import subprocess
import unittest

from standin_machine import Machine

SHEET = ("Client,Walk,Price,Since\r\n"
         'Okafor,"30 minutes, one dog",14.50,2024-03-01\r\n'
         'Lindqvist,"60 minutes, one dog",22.00,2023-11-15\r\n'
         'Okafor,"30 minutes, two dogs",21.75,2024-03-01\r\n')
VALUES = ["Okafor", "Lindqvist", "14.50", "22.00", "21.75", "2024-03-01", "30 minutes"]


class Source(unittest.TestCase):
    """A file of the user's stays where it is: its shape can be printed, its cells never are."""

    def setUp(self):
        self.machine = Machine(self)
        self.sheet = self.machine.root / "prices.csv"
        self.sheet.write_bytes(SHEET.encode("utf-8"))

    def run_script(self, *args):
        return self.machine.run("source.sh", *[str(arg) for arg in args])

    def write(self, relative, text):
        path = self.machine.project / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    # describe
    def test_the_shape_is_printed_and_no_cell(self):
        done = self.run_script("describe", self.sheet)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- rows: 3, columns: 4", done.stdout)
        self.assertIn('- column 1 "Client": text, 3 filled, 2 different', done.stdout)
        self.assertIn('- column 3 "Price": number, 3 filled, 3 different', done.stdout)
        self.assertIn('- column 4 "Since": date, 3 filled, 2 different', done.stdout)
        for value in VALUES:
            self.assertNotIn(value, done.stdout)

    def test_a_comma_inside_quotes_does_not_make_a_column(self):
        self.assertIn('- column 2 "Walk": text, 3 filled, 3 different', self.run_script("describe", self.sheet).stdout)

    def test_tabs_and_semicolons_are_read_too(self):
        for name, separator in (("prices.tsv", "\t"), ("prices.txt", ";")):
            path = self.machine.root / name
            path.write_text(f"Client{separator}Price\nOkafor{separator}14.50\n", encoding="utf-8")
            done = self.run_script("describe", path)
            self.assertIn("- rows: 1, columns: 2", done.stdout, name)
            self.assertIn('- column 2 "Price": number', done.stdout, name)

    def test_an_empty_or_mixed_column_is_said_to_be_so(self):
        path = self.machine.root / "mixed.csv"
        path.write_text("A,B\n1,\nx,\n", encoding="utf-8")
        out = self.run_script("describe", path).stdout
        self.assertIn('- column 1 "A": mixed, 2 filled', out)
        self.assertIn('- column 2 "B": empty, 0 filled', out)

    def test_a_cell_that_spans_lines_is_one_cell(self):
        # The owner's own sheet, 2026-12-03: refused for a line break in a cell, and flattened by hand.
        path = self.machine.root / "notes.csv"
        path.write_text('Client,Note\nOkafor,"rings twice\nthen waits"\nLindqvist,none\n', encoding="utf-8")
        done = self.run_script("describe", path)
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("- rows: 2, columns: 2", done.stdout)
        self.assertNotIn("Okafor", done.stdout)
        self.assertNotIn("rings", done.stdout)

    def test_a_quote_never_closed_is_refused_not_guessed(self):
        path = self.machine.root / "broken.csv"
        path.write_text('Client,Note\nOkafor,"rings twice\n', encoding="utf-8")
        done = self.run_script("describe", path)
        self.assertEqual(done.returncode, 3, done.stdout)
        self.assertIn("REFUSED", done.stdout)
        self.assertNotIn("Okafor", done.stdout)

    def workbook(self, sheets):
        """A workbook as a spreadsheet program saves it: each sheet a list of rows, a cell a text, a number or ("date", days)."""
        import zipfile
        book = self.machine.root / "prices.xlsx"
        shared = []
        main = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
        with zipfile.ZipFile(book, "w") as out:
            out.writestr("xl/workbook.xml", f'<workbook {main} xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
                         + "".join(f'<sheet name="{name}" sheetId="{at + 1}" r:id="rId{at + 1}"/>' for at, name in enumerate(sheets)) + "</sheets></workbook>")
            out.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                         + "".join(f'<Relationship Id="rId{at + 1}" Target="worksheets/sheet{at + 1}.xml"/>' for at in range(len(sheets))) + "</Relationships>")
            out.writestr("xl/styles.xml", f'<styleSheet {main}><cellXfs count="2"><xf numFmtId="0"/><xf numFmtId="14"/></cellXfs></styleSheet>')
            for at, rows in enumerate(sheets.values()):
                text = ""
                for number, row in enumerate(rows, 1):
                    text += f'<row r="{number}">'
                    for column, cell in enumerate(row):
                        place = f'{chr(65 + column)}{number}'
                        if cell is None:
                            continue
                        if isinstance(cell, tuple):
                            text += f'<c r="{place}" s="1"><v>{cell[1]}</v></c>'
                        elif isinstance(cell, str):
                            shared.append(cell)
                            text += f'<c r="{place}" t="s"><v>{len(shared) - 1}</v></c>'
                        else:
                            text += f'<c r="{place}"><v>{cell}</v></c>'
                    text += "</row>"
                out.writestr(f"xl/worksheets/sheet{at + 1}.xml", f"<worksheet {main}><sheetData>{text}</sheetData></worksheet>")
            out.writestr("xl/sharedStrings.xml", f"<sst {main}>" + "".join(f"<si><t>{each}</t></si>" for each in shared) + "</sst>")
        return book

    ROWS = [["Client", "Walk", "Price", "Since"], ["Okafor", "30 minutes, one dog", 14.5, ("date", 45352)],
            ["Lindqvist", None, 22, ("date", 45245)], ["Okafor", "30 minutes,\ntwo dogs", 21.75, ("date", 45352)]]

    def test_a_workbook_is_read_as_it_is_saved_and_no_cell_is_printed(self):
        # The owner's own sheet, 2026-12-03: a workbook was refused, and saving its sheet as CSV took them a quarter of an hour.
        done = self.run_script("describe", self.workbook({"Work": self.ROWS}))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- rows: 3, columns: 4", done.stdout)
        self.assertIn('- column 1 "Client": text, 3 filled, 2 different', done.stdout)
        self.assertIn('- column 2 "Walk": text, 2 filled, 2 different', done.stdout)
        self.assertIn('- column 3 "Price": number, 3 filled, 3 different', done.stdout)
        self.assertIn('- column 4 "Since": date, 3 filled', done.stdout)
        for value in ("Okafor", "Lindqvist", "14.5", "21.75", "45352", "30 minutes"):
            self.assertNotIn(value, done.stdout)

    def test_a_workbook_of_several_sheets_is_read_by_the_sheet_named(self):
        book = self.workbook({"Work": self.ROWS, "Other": [["A"], [1]]})
        done = self.run_script("describe", book)
        self.assertEqual(done.returncode, 3)
        self.assertIn('holds 2 sheets ("Work", "Other"): name the one to read', done.stdout)
        done = self.run_script("describe", book, "work")
        self.assertIn("- rows: 3, columns: 4", done.stdout)
        self.assertIn('sheet "work"', done.stdout)
        self.assertEqual(self.run_script("describe", book, "Nothing").returncode, 3)

    def test_a_value_of_a_workbook_written_down_is_found(self):
        book = self.workbook({"Work": self.ROWS})
        self.write("planning/002_requirements.md", "Lindqvist pays for the long walk.\n")
        done = self.run_script("scan", book, self.machine.project)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn('planning/002_requirements.md line 1: a value of column "Client"', done.stdout)

    def test_a_file_that_is_no_workbook_or_is_missing_is_refused_with_what_to_do(self):
        book = self.machine.root / "prices.xlsx"
        book.write_bytes(b"PK\x03\x04")
        done = self.run_script("describe", book)
        self.assertEqual(done.returncode, 3)
        self.assertIn("save the sheet as CSV", done.stdout)
        self.assertEqual(self.run_script("describe", self.machine.root / "nothing.csv").returncode, 3)
        self.assertIn("of a kind not read here", self.run_script("describe", self.write_file("old.xls")).stdout)

    def write_file(self, name):
        path = self.machine.root / name
        path.write_bytes(b"x")
        return path

    # scan
    def test_a_value_written_down_is_found_by_where_it_is_never_by_what_it_is(self):
        self.write("planning/002_requirements.md", "# Requirements\n\n- For example Mrs Okafor pays 14.50 a walk.\n")
        done = self.run_script("scan", self.sheet, self.machine.project)
        self.assertEqual(done.returncode, 1)
        self.assertIn('- planning/002_requirements.md line 3: a value of column "Client"', done.stdout)
        self.assertIn('- planning/002_requirements.md line 3: a value of column "Price"', done.stdout)
        for value in VALUES:
            self.assertNotIn(value, done.stdout)

    def test_nothing_written_down_is_said_plainly(self):
        self.write("planning/002_requirements.md", "- For example a client pays 9.99 a walk (invented).\n")
        done = self.run_script("scan", self.sheet, self.machine.project)
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("- no value of prices.csv is written in", done.stdout)

    def test_case_and_a_folder_below_do_not_hide_a_value(self):
        self.write("src/deep/prices_test.py", "CLIENT = 'lindqvist'\n")
        done = self.run_script("scan", self.sheet, self.machine.project)
        self.assertEqual(done.returncode, 1)
        self.assertIn("- src/deep/prices_test.py line 1", done.stdout)

    def test_a_column_name_a_short_value_and_part_of_a_longer_word_are_no_find(self):
        path = self.machine.root / "short.csv"
        path.write_text("Client,Dogs,Tier\nOkafor,2,Gold\n", encoding="utf-8")
        self.write("notes.md", "The Client column. 2 dogs. Golden hour. Okaforth is another word.\n")
        done = self.run_script("scan", path, self.machine.project)
        self.assertEqual(done.returncode, 0, done.stdout)

    def test_a_value_that_is_one_part_of_a_public_host_is_no_find(self):
        # Met on the owner's plan: a cell found as one part of a download host of the journeys' tool, and the session stopped to ask leave.
        path = self.machine.root / "vendors.csv"
        path.write_text("Vendor,Amount\nDownload,12.00\nOkafor,3.00\n", encoding="utf-8")
        self.write("planning/stack.md", "Hosts: cdn.example.dev, files.download.example.com\n")
        done = self.run_script("scan", path, self.machine.project)
        self.assertEqual(done.returncode, 0, done.stdout)
        self.write("planning/notes.md", "A download from okafor.example is still found by its own word: Download.\n")
        done = self.run_script("scan", path, self.machine.project)
        self.assertEqual(done.returncode, 1, done.stdout)
        self.assertIn('- planning/notes.md line 1: a value of column "Vendor"', done.stdout)

    def test_an_ordinary_word_and_a_technical_name_are_no_find_and_a_name_or_a_number_still_is(self):
        # Met on a real plan's redraws: "crypto" of a module's name, and a public host, each stopped the session to ask leave.
        path = self.machine.root / "ledger.csv"
        path.write_text("Note,Payee,Amount\nsecret,Lindqvist,1234.56\ncrypto,Okafor,77.10\n", encoding="utf-8")
        self.write("planning/stack.md", "It imports node:crypto and crypto.subtle; a secret is typed at the prompt.\n")
        done = self.run_script("scan", path, self.machine.project)
        self.assertEqual(done.returncode, 0, done.stdout)
        self.write("planning/notes.md", "Lindqvist pays 1234.56, kept under /home/okafor/files.\n")
        done = self.run_script("scan", path, self.machine.project)
        self.assertEqual(done.returncode, 1, done.stdout)
        for column in ("Payee", "Amount"):
            self.assertIn(f'- planning/notes.md line 1: a value of column "{column}"', done.stdout)
        self.assertNotIn("stack.md", done.stdout)

    def test_a_redraw_is_scanned_in_the_lines_it_added_alone(self):
        path = self.machine.root / "ledger.csv"
        path.write_text("Payee\nLindqvist\nOkafor\n", encoding="utf-8")
        self.write("planning/old.md", "Lindqvist, written before and allowed by the user.\n")
        project = self.machine.project
        git = lambda *words: subprocess.run(["git", "-C", str(project), *words], check=True, capture_output=True)   # noqa: E731
        git("init", "-q"); git("add", "-A"); git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "before")
        self.write("planning/old.md", "Lindqvist, written before and allowed by the user.\nA new line of the redraw.\n")
        done = self.run_script("scan", path, project, "--since", "HEAD")
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("in what changed since HEAD", done.stdout)
        self.write("planning/old.md", "Lindqvist, written before and allowed by the user.\nOkafor, new in the redraw.\n")
        done = self.run_script("scan", path, project, "--since", "HEAD")
        self.assertEqual(done.returncode, 1, done.stdout)
        self.assertIn("- planning/old.md line 2: a value of column", done.stdout)

    def test_a_file_git_does_not_yet_track_is_scanned_whole_in_a_scan_of_what_changed(self):
        # Real use, 2026-12-27: the scan before a plan's pull request left out the whole new slice folder, not yet committed, and passed.
        path = self.machine.root / "ledger.csv"
        path.write_text("Payee\nLindqvist\nOkafor\n", encoding="utf-8")
        self.write("planning/old.md", "Nothing of the user's.\n")
        self.write(".gitignore", "kept out/\n")
        project = self.machine.project
        git = lambda *words: subprocess.run(["git", "-C", str(project), *words], check=True, capture_output=True)   # noqa: E731
        git("init", "-q"); git("add", "-A"); git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "before")
        self.write("planning/slice 002/new.md", "A first line.\nOkafor, in a folder nothing has committed.\n")
        self.write("planning/slice 002/pages/copied.md", "Okafor, in a page copied from outside.\n")
        self.write("kept out/own.md", "Okafor, in a file git is told to ignore.\n")
        done = self.run_script("scan", path, project, "--since", "HEAD")
        self.assertEqual(done.returncode, 1, done.stdout)
        self.assertIn('- planning/slice 002/new.md line 2: a value of column "Payee"', done.stdout)
        self.assertNotIn("copied.md", done.stdout)
        self.assertNotIn("own.md", done.stdout)
        self.write("planning/slice 002/new.md", "A first line.\nNothing of the user's.\n")
        done = self.run_script("scan", path, project / "planning", "--since", "HEAD")
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("in what changed since HEAD and in the files git does not track yet", done.stdout)

    def test_what_git_keeps_for_itself_is_not_read(self):
        self.write(".git/COMMIT_EDITMSG", "Okafor\n")
        self.assertEqual(self.run_script("scan", self.sheet, self.machine.project).returncode, 0)

    def test_a_scan_that_cannot_read_the_file_is_a_failure_not_a_pass(self):
        done = self.run_script("scan", self.machine.root / "nothing.csv", self.machine.project)
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED", done.stdout)

    def test_a_scan_that_lacks_a_tool_is_a_failure_not_a_pass(self):
        # Found while writing it: with no `find` on the path the scan printed "no value is written".
        import os, subprocess
        import standin_machine
        self.write("notes.md", "Okafor\n")
        bare = self.machine.root / "bare"
        bare.mkdir()
        for tool in ("awk", "sed", "grep", "basename", "dirname", "sort", "wc", "tr", "xargs", "python3"):
            found = standin_machine.shutil.which(tool)
            if found and os.name != "nt":
                (bare / tool).symlink_to(found)
        if os.name == "nt":
            self.skipTest("the tools of this system cannot be taken apart one by one")
        done = subprocess.run([standin_machine.SH, str(standin_machine.HERE / "source.sh"), "scan", str(self.sheet),
                               str(self.machine.project)], env={"PATH": str(bare)}, capture_output=True, text=True)
        self.assertEqual(done.returncode, 3, done.stdout + done.stderr)
        self.assertIn("REFUSED: this machine has no find", done.stdout)

    def test_with_no_command_it_says_how_it_is_used(self):
        done = self.run_script()
        self.assertEqual(done.returncode, 2)
        self.assertIn("source.sh describe FILE", done.stdout)


if __name__ == "__main__":
    unittest.main()
