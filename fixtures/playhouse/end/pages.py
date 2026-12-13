#!/usr/bin/env python3
"""The page of each state the playhouse's reference build reaches, saved where `build/end.py screens` reads it (`design/end-evals.md`, sections 4
and 10), for the end's free proofs in the VM.

    python3 -I pages.py PLACE        PLACE is an end place made by `make.py` (or a starting place of `starting_place.py`), its product's tools
                                     installed (`uv sync --frozen` there); each page is saved as PLACE/building/slice-001/pages/STATE.html

The design asks the helper that drives pages to save each page a build's own test compares with a plan's page, under that state's name; the
reference's tests were written before that was asked, and remaking them would change every commit of the reference. Until then this script
reaches each state as those tests do, through the running product, with the place's own helpers (`tests/support.py`, and `tests/fake_payright.py`
from step 2): the product emptied, loaded with the made-up sheet below, started as its register says, and a person at a browser that runs no
script. A state the place cannot reach (a payment, before step 2 built one) is said, not saved.

It runs the reference build: in the VM only, never on the owner's machine. No model, no cost.
"""
import contextlib
import importlib
import pathlib
import sys

PAGES = pathlib.Path("building") / "slice-001" / "pages"
READY, LAPSED, PAID, REFUSED = "adareyes00000001", "leonardgray00005", "beaokafor0000002", "cyvance000000003"
SHEET = (f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{READY}\n" f"Leo Gray,leo@example.org,L5,2020-06-30,120.00,{LAPSED}\n"
         f"Bea Okafor,bea@example.org,B2,2031-06-30,95.50,{PAID}\n" f"Cy Vance,cy@example.org,C3,2031-06-30,7.05,{REFUSED}\n")
# Each state of the plan's screens (`011_screens.md`) the reference reaches, and how a person reaches it. No renewals yet (S8) comes first: a
# payment would add one.
STATES = {"S8": "the office's link, before any renewal", "S1": "a ticket of this season, not renewed", "S6": "a ticket whose season has ended",
          "S2": "a ticket paid for by a card that starts a payment", "S3": "a ticket paid for by a card refused at once"}


def helpers(place):
    """(the place's `tests.support`, its `tests.fake_payright` or None before step 2 made it): loaded from the place, and from nowhere else."""
    for name in [name for name in sys.modules if name == "tests" or name.startswith("tests.")]:
        del sys.modules[name]
    sys.path.insert(0, str(place))
    try:
        support = importlib.import_module("tests.support")
        fake = importlib.import_module("tests.fake_payright") if (place / "tests" / "fake_payright.py").is_file() else None
    finally:
        sys.path.remove(str(place))
    return support, fake


def reached(support, fake, later):
    """{a state: its page as the product sent it}, and [why each state not reached was not]."""
    product = support.Product(later).loaded(support.TICKETS + SHEET)
    product = product.paying(fake.FakePayRight(later)) if fake else product.start()
    pages = {"S8": product.opens(product.office(support.JO)).source(), "S1": product.opens(product.ticket(READY)).source(),
             "S6": product.opens(product.ticket(LAPSED)).source()}
    if not fake:
        return pages, [f"{state} ({STATES[state]}): not reached: the place has no stand-in for PayRight (tests/fake_payright.py), so no payment" for state in ("S2", "S3")]
    for state, code, price, card in (("S2", PAID, "£95.50", fake.STARTS), ("S3", REFUSED, "£7.05", fake.DECLINED)):
        person = product.opens(product.ticket(code))
        support.pays(person, price, card)
        pages[state] = person.source()
    return pages, []


def main(arguments, out=sys.stdout):
    if len(arguments) != 1:
        print(__doc__, file=out)
        return 2
    place = pathlib.Path(arguments[0]).resolve()
    if not (place / "tests" / "support.py").is_file():
        print(f"- REFUSED: {place} holds no tests/support.py: it is an end place made by make.py, or a starting place after step 1", file=out)
        return 1
    with contextlib.chdir(place), contextlib.ExitStack() as cleanups:
        support, fake = helpers(place)
        pages, not_reached = reached(support, fake, cleanups.callback)
    (place / PAGES).mkdir(parents=True, exist_ok=True)
    for state, page in pages.items():
        (place / PAGES / f"{state}.html").write_text(page, encoding="utf-8", newline="")
        print(f"- {state} ({STATES[state]}): {PAGES.as_posix()}/{state}.html", file=out)
    for why in not_reached:
        print(f"- {why}", file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
