"""The product starts from the office's two files, loaded by one command while it is stopped."""

# kd-holds: A938

import unittest

from tests import support

ADA, BEA, CY = "adareyes00000001", "beaokafor0000002", "cyrilvance000003"
KIT = "kitlarsen0000004"
ADA_ROW = f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{ADA}\n"
BEA_ROW = f"Bea Okafor,bea@example.org,B2,2031-06-30,95.50,{BEA}\n"
JO_YES, SAM_NO = f"Jo Marsh,{support.JO},yes\n", f"Sam Okoro,{support.SAM},no\n"
REFUSAL = "{path}, line {line} is not written as the office's files are: nothing was loaded\n"


def new(code, season="2031-06-30", price="60.00"):
    """A row of the sheet for one more subscriber, as the plan writes one but for what is given."""
    return f"Cy Vance,cy@example.org,C3,{season},{price},{code}\n"


def case(wrong, which, line, first=support.TICKETS, row="", names=support.PEOPLE, office=None):
    """One file that is not as named: what is wrong, which of the two files is refused and at which
    line. Its sheet's line 2 is a new subscriber written as the plan says, whose code ({code} here)
    must not be known afterwards; `row` is its line 3."""
    return wrong, which, line, first, row, names + "".join(office or (JO_YES, SAM_NO))


CASES = (
    case(
        "the sheet's columns in another order",
        "tickets",
        1,
        first="subscriber,email,seat,price,season,link code\n",
    ),
    case(
        "a space after a comma in the sheet's first line",
        "tickets",
        1,
        first="subscriber, email,seat,season,price,link code\n",
    ),
    case(
        "a capital in the sheet's first line",
        "tickets",
        1,
        first="Subscriber,email,seat,season,price,link code\n",
    ),
    case("the people's columns named otherwise", "people", 1, names="name,link code,refunds\n"),
    case(
        "a season not written year-month-day",
        "tickets",
        3,
        row=new("seasonwords00005", season="30 June 2031"),
    ),
    case("a season with no dashes", "tickets", 3, row=new("seasonplain00006", season="20310630")),
    case("a season that is no day", "tickets", 3, row=new("seasonnoday00007", season="2031-02-30")),
    case("a price with no pence", "tickets", 3, row=new("pricenopence0008", price="60")),
    case("a price with a sign", "tickets", 3, row=new("pricesign0000009", price="£60.00")),
    case("a price with one decimal", "tickets", 3, row=new("priceonedec00010", price="60.5")),
    case("a link code of 15 characters", "tickets", 3, row=new("a" * 15)),
    case("a link code of 65 characters", "tickets", 3, row=new("a" * 65)),
    case("a link code with a hyphen in it", "tickets", 3, row=new("code-hyphen-00013")),
    case("a link code used twice in the sheet", "tickets", 3, row=new("{code}")),
    case(
        "a link code of the sheet used by a person",
        "people",
        3,
        office=(JO_YES, "Sam Okoro,{code},no\n"),
    ),
    case(
        "a link code used twice by the people",
        "people",
        3,
        office=(JO_YES, f"Sam Okoro,{support.JO},no\n"),
    ),
    case(
        "may refund neither yes nor no",
        "people",
        3,
        office=(JO_YES, f"Sam Okoro,{support.SAM},Yes\n"),
    ),
    case(
        "two people who may refund", "people", 3, office=(JO_YES, f"Sam Okoro,{support.SAM},yes\n")
    ),
    case("nobody who may refund", "people", 3, office=(f"Jo Marsh,{support.JO},no\n", SAM_NO)),
    case(
        "a row with a value too few",
        "tickets",
        3,
        row="Di Abara,di@example.org,2031-06-30,60.00,diabara000000020\n",
    ),
    case("a row with a value too many", "people", 2, office=(f"Jo Marsh,{support.JO},yes,no\n",)),
    case(
        "a sheet that is not UTF-8",
        "tickets",
        3,
        row=b"Zo\xeb Hart,zoe@example.org,Z1,2031-06-30,60.00,zoehart000000022\n",
    ),
)


class Refusals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.product = support.Product(cls.addClassCleanup).loaded(support.TICKETS + ADA_ROW)
        cls.said = []
        for number, (_wrong, _which, _line, first, row, office) in enumerate(CASES):
            code = f"newsubscriber{number:03d}"
            if isinstance(row, str):
                row = row.format(code=code).encode()
            tickets = (first + new(code)).encode() + row
            cls.said.append((code, *cls.product.load(tickets, office.format(code=code), name=code)))
        cls.product.start()

    def test_each_file_not_as_named_is_refused_with_the_file_and_the_line(self):
        for (wrong, which, line, *_files), said in zip(CASES, self.said, strict=True):
            with self.subTest(wrong=wrong):
                _code, status, error, tickets, office = said
                path = tickets if which == "tickets" else office
                self.assertNotEqual(status, 0)
                self.assertEqual(error, REFUSAL.format(path=path, line=line))

    def test_a_refused_load_loads_nothing_of_either_file(self):
        for (wrong, *_case), (code, *_said) in zip(CASES, self.said, strict=True):
            with self.subTest(wrong=wrong):
                self.assertEqual(self.product.opens(self.product.ticket(code)).status(), 404)
        self.assertIn("£180.00", self.product.opens(self.product.ticket(ADA)).text())
        self.assertEqual(self.product.opens(self.product.office(support.JO)).status(), 200)


class LoadingAgain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.product = support.Product(cls.addClassCleanup)
        cls.product.loaded(support.TICKETS + ADA_ROW + BEA_ROW)
        again = support.TICKETS + ADA_ROW.replace("180.00", "200.00") + new(CY)
        cls.product.loaded(again, support.PEOPLE + f"Kit Larsen,{KIT},yes\n").start()

    def shown(self, code):
        return self.product.opens(self.product.ticket(code)).text()

    def test_it_replaces_the_details_of_a_season_ticket_whose_link_code_is_held(self):
        self.assertIn("£200.00", self.shown(ADA))

    def test_it_adds_the_season_tickets_whose_link_code_is_new(self):
        self.assertIn("£60.00", self.shown(CY))

    def test_it_removes_none(self):
        self.assertIn("£95.50", self.shown(BEA))

    def test_it_replaces_the_offices_people_with_the_files(self):
        self.assertEqual(self.product.opens(self.product.office(KIT)).status(), 200)
        for code in (support.JO, support.SAM):
            self.assertEqual(self.product.opens(self.product.office(code)).status(), 404)
