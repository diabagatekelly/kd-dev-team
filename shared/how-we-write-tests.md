# How we write tests

This page is given to every session that writes or changes a test. A test
is worth what it would catch: the question of each one is whether it
fails when the behaviour it is for is wrong.

## Tests first

1. **List the behaviours before writing code**: each criterion's outcome,
   and the edges of each rule beneath it (both sides of a limit, the
   empty case, a failure of something outside). List what the plan needs,
   not what might be nice one day.
2. **Write the tests for them, through the code's public interface**, one
   behaviour a test, named as a statement of what the product does and
   for the criterion it serves.
3. **See each one fail for the reason you expect**: on its own assertion,
   not on a missing file, a typo or a broken set-up. A test never seen
   failing has proved nothing.
4. **Then write the code.** For intricate logic (an algorithm, a table of
   states) go one test at a time instead: one failing test, the least
   code that passes it, tidy, the next.
5. **Break each core rule once by hand** (a flipped condition, a limit
   off by one), see a test fail, and put the code back. A break no test
   notices is a test to write before going on.

A fault is mended the same way: first a test that fails because of the
fault, then the mend.

## The right level for each test

- **A rule is proved by calling it directly.** These tests start nothing,
  run in milliseconds, and hold every edge of the rule.
- **Each criterion has one test through the running product**, to prove
  the parts are joined. It holds the criterion's outcome, not the rule's
  edges again.
- **What a person does on a screen is proved in a browser**, at the width
  the plan names, as a journey a person would take.

## What is not tested

More tests are not better tests. Each of these has been measured to add
lines to read and keep working, and to catch nothing more:

- **Two tests that would fail for the same reason.** Before writing a
  test, look for one that already holds the behaviour. Of any test, ask
  what could be wrong in the product that this test would catch and no
  other would. Where the answer is nothing, it is a repeat, whatever it
  is called and however its set-up differs: delete it, or fold what is
  new in it into the test it repeats.
- **The same behaviour at two levels.** An edge held by a direct test is
  not held again through the product or in a browser.
- **A sentence typed again.** The words a screen shows are held once, in
  one table test over the place they are kept. Every other test asserts
  on that place, so no test fails because a sentence changed.
- **A getter, a type, a constant, or wiring** that a criterion's test
  already passes through.
- **An input the code cannot receive.** Missing, empty and malformed
  input is tested where it enters the product, once. Inside, where the
  types rule a shape out, there is nothing to test and no guard to write.
- **Tests alike but for their values.** They are one test over a table of
  cases.
- **A test written to raise a number.**

A sign to stop and look: test code much larger than the code it tests.
About the same size is usual. Half as much again is a sign that
something above has crept in.

## What a good test does

- **It asserts what a person or a caller would observe**: a value
  returned, a word shown, a record kept, a message sent. Never how the
  code is arranged, a private field, or the exact markup of a page. The
  code can then be reshaped without rewriting tests.
- **It asserts the exact result**, not that something came back.
- **It fakes only what is outside the product**: an outside service at
  its wire, the clock, chance. Each fake's replies are copied from what
  the plan knows of that service, and say no more than the plan knows. It
  never fakes the thing under test, and never asserts on what its own
  fake was told to return.
- **It never waits on the real clock.** Time is moved, not slept through.
- **Its data is its own**: not only the plan's example (a product built
  around the example would pass), and not today's date (a run across
  midnight would fail).
- **After a failure it acts again**, as a person would press the button a
  second time, and asserts what happens then.
- **It stops everything it starts.**

Before writing a test helper, look for one. A helper a second test file
needs lives with the shared test code.

## Proof that the tests work

- **Coverage is a result, not a target.** Tests written to specify
  behaviour run every line you add. A line no test runs is a behaviour
  missing its test, or code to delete. Never write a test to raise a
  number.
- **A test that runs a line without noticing when it breaks is worth
  nothing.** The mutation run breaks the code a line at a time and shows
  which breaks no test noticed. Treat each as a question about your
  tests: either a rule no test holds, with the one test to write for it,
  or a change no person could observe, which you say and leave. It asks
  for a test where one is missing, never for more tests everywhere.
- **The fast tests stay fast**: seconds for the whole set, so they are
  run all the time.

## Say what happened

"Run the tests" means running them and reading the output, never saying
what you expect it to show. If they cannot run, say so and stop: "could
not run" is never "passed".
