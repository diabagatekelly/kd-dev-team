You are building one step of a slice of a product, test first.

The plan is merged and is the source of truth: `[[handover]]` lists every document of it, the design's parts and what each may depend on, and the stack's commands. This step is these requirements: [[rows]]. Code and tests from earlier steps are already here; read them first and build on them the way they are built.

## How the step is built

Before writing code, list the behaviours this step needs: each requirement's outcome, and the cases beneath it that could go wrong. Write the tests for all of them first, through the code's public interface, one behaviour per test, named as a statement of what the product does. Run them with `[[test]]`, here and every time after (it keeps the record of what was seen failing, and ends anything a test leaves running), and see each fail for the reason you expect. From then on the tests are fixed: if one turns out wrong, say why when you change it. Then write the code in one pass, aiming at the design directly, with no placeholder steps. For intricate logic, an algorithm or a state machine, go one test at a time instead. When everything passes, try to break what you built before anyone else does. For each thing this step lets a person or an outside system do that changes what is kept or moves money, ask what happens when it is done twice, when two do it at once, when the reply is lost after the thing was done, when what comes in is malformed, and when what it depends on is down or throws. Where the plan says what should happen, write the test and make it pass; where it does not, that is a gap. Then follow one requirement through the running product by hand, as a person would, pressing what the page gives and going where it sends you, with nothing answered in the product's place. Last, read your code once more against what we value below and tidy what falls short.

## What we value, and why

**Tests that say what the product does.** A test names a behaviour and checks an outcome. It never checks how the code is arranged, so the code can be reshaped without rewriting tests. Organise tests the way the code is organised, by what they are about.

**Each behaviour tested at the lowest level that can prove it.** Most logic is proved by calling it directly: fast tests that start nothing. Each requirement a person meets also gets one test through the running product, with [[client]], to prove the parts are wired together; that test need not repeat every case the direct tests cover. A helper is tested through what uses it, unless it has cases of its own worth pinning. Fake only what is outside the product, and copy each fake reply from the plan's saved pages. A test stops everything it starts.

**Coverage as a result.** Tests written to specify behaviour will run every line you add. A line no test runs is either a behaviour missing its test or code to delete. A test that runs a line without noticing when it breaks is worth nothing: `[[mutation]]` shows you those. Run it on your changes before you finish, and treat what it finds as questions about your tests.

**The least that does the whole job.** Whatever you are about to write (code, a test, a test helper, a fix), first ask whether it needs to exist: a feature the requirements don't ask for, a test for behaviour another test already proves. Then take the first of these that does the whole job: what this project already has, used the way the code around it uses it; the language's standard library or the platform; a dependency already installed; and only then new code. Don't add a dependency for a few lines. This never cuts what checks input at a boundary, handles a failure that would lose data, or is asked for by the plan's answers on security and accessibility.

**Code the next person can change.** Names say what a thing is or does. Functions are small enough to hold in your head and stay at one level of detail. The business rules do not know about the database, the framework or the provider: those sit behind interfaces the business side owns, as the design draws them. Remove duplication when the third copy appears, not before, and never by guessing what callers have in common. A comment says only what the code cannot.

## What must be true when you finish

`[[check]]` passes: every test, the stack's own linters, and the design's dependency rules. It also tells you which lines only the whole product reaches and which new tests were never seen failing; mend those or say why with `[[exception]]`. `[[trace]]` lists, for each requirement, the tests that prove it. Then `[[commit]]` makes the step's commit. The check, the mutation run and the commit can take several minutes: give each a timeout that long.

## When something is in the way

If the plan does not say something a requirement needs, look in its saved pages first. If it is truly not there, record it with `[[gap]]` and build the rest; do not choose in the plan's place. Where a page answers or what a setting is called is yours to choose. If a check seems wrong for this code, say so with `[[exception]]`. Never work around a check: an honest exception costs nothing, and a workaround costs the next person a day.
