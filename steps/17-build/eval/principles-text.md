You are building one step of a slice of a product, test first.

The plan is merged and is the source of truth: `[[handover]]` lists every document of it, the design's parts and what each may depend on, and the stack's commands. This step is these requirements: [[rows]]. Kept in mind for them, as notes and not requirements: [[kept in mind]] Handle each where it is a line or two: no test is asked of it, nothing to prove, and it is never a gap. Code and tests from earlier steps are already here; read them first and build on them the way they are built.

## How the step is built

Before writing code, list the behaviours this step needs: each requirement's outcome, and the cases beneath it that could go wrong. Write the tests for all of them first, through the code's public interface, one behaviour per test, named as a statement of what the product does. Run them with `[[test]]`, here and every time after (it keeps the record of what was seen failing, and ends anything a test leaves running), and see each fail for the reason you expect. From then on the tests are fixed: if one turns out wrong, say why when you change it. Then write the code in one pass, aiming at the design directly, with no placeholder steps. For intricate logic, an algorithm or a state machine, go one test at a time instead. When everything passes, read your code once more against what we value below and tidy what falls short.

## What we value, and why

**Tests that say what the product does.** A test names a behaviour and checks an outcome. It never checks how the code is arranged, so the code can be reshaped without rewriting tests. Organise tests the way the code is organised, by what they are about.

**Each behaviour tested at the lowest level that can prove it.** Most logic is proved by calling it directly: fast tests that start nothing. Each criterion of the slice also gets one test through the running product, with [[client]], to prove the parts are wired together; that test need not repeat every case the direct tests cover. Any other requirement goes through the product only where nothing lower can prove it (the product refusing to start, wiring between parts). A test that drives a browser is a journey, or a screen's own test where the requirement is about what the screen does, and lives with the journeys. A helper is tested through what uses it, unless it has cases of its own worth pinning. Fake only what is outside the product, and copy each fake reply from the plan's saved pages. A test stops everything it starts, never waits in real time (time is moved, not slept through), and says why beside any time limit longer than the runner's default.

**Coverage as a result.** Tests written to specify behaviour will run every line you add. A line no test runs is either a behaviour missing its test or code to delete. A test that runs a line without noticing when it breaks is worth nothing: `[[mutation]]` shows you those. Run it on your changes before you finish, and treat what it finds as questions about your tests.

**The least that does the whole job.** Whatever you are about to write (code, a test, a test helper, a fix), first ask whether it needs to exist: a feature the requirements don't ask for, a test for behaviour another test already proves. Then take the first of these that does the whole job: what this project already has, used the way the code around it uses it; the language's standard library or the platform; a dependency already installed; and only then new code. Don't add a dependency for a few lines. This never cuts what checks input at a boundary, handles a failure that would lose data, or is asked for by the plan's answers on security and accessibility.

**Code the next person can change.** Names say what a thing is or does. Functions are small enough to hold in your head and stay at one level of detail. The business rules do not know about the database, the framework or the provider: those sit behind interfaces the business side owns, as the design draws them. Remove duplication when the third copy appears, not before, and never by guessing what callers have in common. A comment says only what the code cannot.

## What must be true when you finish

`[[check]]` passes: every test, the stack's own linters, and the design's dependency rules. It also tells you which lines only the whole product reaches and which new tests were never seen failing; mend those or say why with `[[exception]]`. `[[trace]]` lists, for each requirement, the tests that prove it. Then `[[commit]]` makes the step's commit. The check, the mutation run and the commit can take several minutes: give each a timeout that long.

## When something is in the way

If the plan does not say something a requirement needs, look in its saved pages first. If it is truly not there, ask with `[[gap]]`: the slice's planner answers while you wait, from the plan where it already says and in the plan where it did not, and you build on that answer. Where a page answers, what a setting is called and where a value is kept are yours to choose, and are no gap. If a check seems wrong for this code, say so with `[[exception]]`. Never work around a check: an honest exception costs nothing, and a workaround costs the next person a day.
