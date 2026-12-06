#!/usr/bin/env python3
"""How the fixture's own copy of the playhouse's plan was taken, kept as the record of it. Run once; `plan/` is what it left.

    python3 -I take_plan.py <folder to write>

The copy starts from the made-up plan planning's cases share (the playhouse's slice planned through stage 14) and is frozen apart from it:
a change made here changes no case of planning's, and a later change to those cases does not reach `plan/`. Running this again after
planning's cases have moved gives another plan, which is a change to the fixture and is said as one.

That plan was made to try planning's stages on, and nobody had built from it. `mends/` holds what was put in so that a build, and a test
from outside, need not guess (`README.md` has the list and where each came from): answers in place of stock ones, the screens and their
mockups, one pick of the stack, the made-up provider's pages and the facts quoted from them. Every drawing is then drawn by its stage's
own command, so the copy passes planning's checks as a whole (`test_plan.py`).

No model, no cost.
"""
import importlib.util
import io
import pathlib
import re
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MENDS = HERE / "mends"
sys.path.insert(0, str(ROOT / "e2e"))   # found under -I


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def mended(name):
    return (MENDS / name).read_text(encoding="utf-8")


def swapped(text, pairs):
    for old, new in pairs:
        assert text.count(old) == 1, (old, text.count(old))
        text = text.replace(old, new)
    return text


p = load("plan_cases", ROOT / "steps/14-plan/eval/make_cases.py")
r, c, k, q, d = p.r, p.c, p.k, p.q, p.r.c.d

# The design: three sentences that follow from the mended answers, and a home for each new answer.
DESIGN = (
    (" When the payment was taken and cannot be recorded, it says the payment is being checked and shows the office a payment with no renewal.",
     " When the payment was taken and its reply cannot be recorded, the renewal stays not yet known, and its payment is asked for again by its reference."
     " It sends her to the provider's card form and takes her back with the card's token, counts a request as not answered after 10 seconds, and"
     " sends one again only when she asks and within 24 hours. It knows this season from the season ticket's last day and the machine's date."),
    ("receives its events, and turns replies, events and refusals into the product's own outcomes",
     "receives its events and asks PayRight for the payment each one names, and turns replies and refusals into the product's own outcomes"),
    ("shows the office each renewal with its payment, any payment with no renewal, and who may refund",
     "shows the office each renewal with its payment, and who may refund"),
    ("Does: Shows the subscriber her season ticket,",
     "Does: Knows the subscriber, and each person of the office, by the link they opened, and never by anything they type. Shows the subscriber her season ticket, by where it stands,"),
    ("Does: Keeps renewals, their payments and season tickets through a restart.",
     "Does: Keeps renewals, their payments and season tickets through a restart. Loads the office's sheet of season tickets and its list of the office's people by one command, run while the product is stopped, refusing both files when either is not as named."),
    ("Home of: renew-and-pay / 1, renew-and-pay / 2, A931, A934, T1\n", "Home of: renew-and-pay / 1, renew-and-pay / 2, A931, A934, A939, A941, A944, T1\n"),
    ("Home of: refund-a-renewal / 1, A913\n", "Home of: refund-a-renewal / 1, A913, A943\n"),
    ("Home of: A933, T2\n", "Home of: A933, A942, T2\n"),
    ("Home of: A935\n", "Home of: A935, A938\n"),
    ("Sees: her-details\nUses: C1, C2\n", "Home of: A936, A937, A940\nSees: her-details\nUses: C1, C2\n"),
)

# Readiness quotes an answer the mend words anew.
QUOTED = 'Nearest: A931 "Every payment request to PayRight carries a reference the product makes for that renewal"'


def answers():
    """The answers that say something: planning's, with those the mend writes again in their place, then the mend's new ones."""
    mine = {re.match(r"## (A\d+)", each).group(1): "\n" + each.strip() + "\n" for each in re.split(r"\n(?=## A\d+)", mended("answers.md").strip())}
    blocks = []
    for block in d.BASE:
        name = re.search(r"^## (\w+)", block, re.M).group(1)
        blocks.append(mine.pop(name, block))
    return [*blocks, *mine.values()]


def main(out):
    out = pathlib.Path(out)
    assert not out.exists(), f"{out} is there already: the copy is taken once"
    cleanup = p.startup._Cleanup()
    blocks = answers()

    def mend(text):
        """The design, mended; the answers and the open facts pass as they are built below."""
        return swapped(text, DESIGN) if text.startswith("# Design") else text

    def researched(**given):
        files = playhouse(**given)
        name = "slice-001/006_research/payright.md"
        last = [line for line in files[name].split("\n") if line.startswith("- F11:")]
        assert len(last) == 1, last
        files[name] = files[name].replace(last[0], last[0] + "\n" + mended("research-facts.md").rstrip("\n"))
        return files

    # `prepare` lays the research and builds the answers inside itself; both are swapped for the length of the call.
    before, playhouse = d.before, q.playhouse
    d.before = lambda drawn, *base: before(drawn, *blocks)
    q.playhouse = researched
    try:
        machine, planning, folder, lay, draw = c.prepare(cleanup, "fixture", None, "14-plan", mend)
    finally:
        d.before, q.playhouse = before, playhouse
    mockups = {**c.PAGES, **{each.name: each.read_text(encoding="utf-8") for each in sorted((MENDS / "mockups").glob("*.html"))}}
    lay({"design-system.md": c.SYSTEM, "design-system.html": c.APPROVED, "slice-001/011_screens.md": mended("screens.md"),
         **{"slice-001/011_screens/" + each: text for each, text in mockups.items()}})
    draw(p.screens)
    lay({".gitignore": k.IGNORE}, machine.project)
    pick = re.search(r"## P5:(?:(?!\n## )[\s\S])*\n", r.AS_THE_PLAN_HAS_IT).group(0)
    pages = {**r.RESEARCH_PAGES, **{"slice-001/pages/" + each.name: each.read_text(encoding="utf-8") for each in sorted((MENDS / "pages").glob("*.txt"))}}
    lay({r.S.split("planning/", 1)[1]: swapped(r.AS_THE_PLAN_HAS_IT, [(pick, mended("stack-P5.md").rstrip("\n") + "\n\n")]), **k.KEPT_PAGES, **pages})
    machine.set("shown-at", "8765")
    draw(p.stack)
    lay({r.R.split("planning/", 1)[1]: swapped(r.HOLDS, [(QUOTED, QUOTED.replace("that renewal", "that attempt to pay for a renewal"))])})
    said = draw(p.readiness)
    if "NOT READY" in said:
        print(said)
        out_ = io.StringIO(); p.readiness.main(["next", str(folder)], out_); print(out_.getvalue())
        raise SystemExit(1)
    lay({p.L.split("planning/", 1)[1]: p.LIST})
    said = draw(p.plan)
    assert "its pull request is opened from this drawing" in said, said
    # The project as a build would find it: `planning/` and the `.gitignore` the stack asks for, and not the repository itself.
    shutil.copytree(machine.project, out, ignore=shutil.ignore_patterns(".git"))
    cleanup.run()
    print(f"taken: {sum(1 for each in out.rglob('*') if each.is_file())} files in {out}")


if __name__ == "__main__":
    main(sys.argv[1])
