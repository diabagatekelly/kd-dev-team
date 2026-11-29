# Stage 11: the screens

**Adopted on Sonnet 5.5 as it stands (decision 63, 2026-11-28),
$74.66 where about $110 was agreed.** What follows is the proposal
as it was made (decision 62 agreed its pilot); the sections from
"The pilot" on are what happened, and the last of them is what the
adoption accepts. It is the last stage that plans what is
built: after it come the stack, readiness and the planning pull
request.

## What it is

The design says how the slice is made up, and names one part for
what the person sees. This stage decides what that is, before any
code: every state a person can be in, drawn as a page, with the
words it says, where the keyboard is, what is said aloud and each
way out.

- **Once for the project, a design system:** `design-system.md` in
  the planning folder: the platform, a direction the user approves,
  tokens of six kinds, every pair of text and background, and the
  patterns screens are made of.
- **For each slice, the session's judgement is one file,**
  `NNN_screens.md`: a block a state (`S1`), with what it shows of
  what was settled before, its page, how it is entered, its words,
  what is announced, where the keyboard is and how it is left; a
  block a decision for the owner (`O1`); what no state shows and
  why; what goes back.
- **And one page of HTML a state,** in the folder beside it,
  standing alone.
- **A script does the rest.** `screens/screens.py next` lists what
  may reach a person and no state shows yet; `draw` refuses what
  does not hold and writes `NNN_screened.md`, four criteria a state
  (shown, heard, focus, out), with a mark of the design's drawing,
  the screens, the design system and every page. The stage script
  counts the stage done on that mark, nothing waiting and nothing
  going back.

## What is a script and what is a text

| The script holds | The text holds |
|---|---|
| every criterion of the slice, every state research found, every answer with a criterion and every open fact is shown by a state, or under `## Not shown` with why | which states there are: after an action and before its result, each cause of failure, coming back, the first time |
| every state has a page, its words are on that page as written, it has a way out to a state that exists (or `nothing:` with why) | that the way out works: a state whose only way out is refused again is a trap |
| two states of one screen with the same words and something else shown are refused | what the words are: a failure says what, why and what next; a count only of what can be seen |
| a change announced has its words in a region that is announced, and shown | where that region sits: where the person is looking, never above a long list |
| what can grow is drawn with twenty rows or more, and with none (or `Never empty:` with why) | the longest name and the largest amount |
| a page as drawn, 360 across: nothing off the screen, contrast, nothing cut, nothing too small to press | where a message sits when it appears |
| a page: language, viewport, title, one first heading, no level passed over, a label for every field, words on every button, `alt`, no `disabled`, nothing made to act as a button, no fixed width wider than a phone, no focus ring taken away, nothing fetched, no colour that is no token | weight, grouping, what looks pressable, colour never alone |
| the design system: six kinds of token or `none, deliberately`, every pair's contrast computed (4.5, or 3 for large and non-text), three patterns, approved in the user's words | the direction; that a screen needing more changes the system first |
| the part named is a tactical part of the design; what goes back names its stage, the design among them | what is the owner's and what is decided |

**At `draw` each page is also opened,** in the VM's own headless
browser, 360 across, and measured as drawn: what falls off the
screen with nothing to scroll it by, text under the contrast it
needs (dimming counted), text cut, a control under 24 by 24. With no
browser in the VM nothing is drawn, and the command to install one
is said (`chromium`, the system's own package without its
recommended extras, which a VM that reads
any website while a project is planned can fetch: no host is added).
Not measured, and said in the drawing every time: the ring where the
keyboard is (a headless browser does not show it truthfully), where
the eye is when a message appears, how it looks.

**The user sees the pages by a link.** A project's VM works on a
private copy: a page written there is not on the user's machine.
`startup/machine.sh create` gives each VM one port published on the
user's machine only (`door` for a VM made before), and
`screens/show.py start` serves the plan's pages there and prints
the links. Only pages and pictures under the planning folder are
served, each with a header that has the browser run no script and
fetch nothing; nothing is listed and nothing taken in. The browser
lock stays on: nothing in a VM opens anything on the user's
machine; they click.

## Set beside kad

kad had three skills here, 1,224 lines: `design-system` (259),
`screen-design` (397) and `accessibility-review` (568, of which
about 230 are for planning). Ours is one text of 261 lines and a
script. Read with their evaluations and incidents:

| kad's | Here |
|---|---|
| Direction: a reference to match, or two or three whole candidates; the user picks; never "reasonable defaults" | carried, almost in its words |
| Tokens of six kinds, "none, deliberately" allowed | carried; the script holds it |
| Accessibility by construction: contrast computed for every pair, one focus treatment, targets, headings | carried; the contrast is computed by the script, not by the session |
| Nine heuristics, five copy rules, a walk as the user, five angles of self-critique | carried, shortened to what its builds got wrong: one cause one sentence, a way out that works, the thing acted on named |
| One mockup a state, at two widths, plus a long list; pictures taken | one page a state; full and empty asked by the script; no picture kept: the user opens the live page by its link, and narrows their own window |
| The review **drives** the mockup in a browser: tab order, computed contrast, focus seen | the script opens every page in a headless browser at `draw` and measures it; the tab order and the focus ring are read from markup only. kad drove the user's own browser, which is locked off here, and its evaluations never had one (its incident 12: a pass with no browser) |
| Criteria in Given/When/Then, one file, a pointer line and a count in the slice | four lines a state in the drawing; no pointer, no placeholder (a slice carries none here) |
| Build-time modes of the review, delegation, rounds, baselines | not this stage's: owed to the review after code |
| A new pattern is proposed to the design system | carried: the system changes first |
| The owner's file read through `sources.md` | every stage's already (startup) |

What its builds showed that the text and the script now name: a
state with no screen; a way out that is refused again; a failure
worded as another cause; a message drawn far above where the person
was; `disabled` dropping the keyboard; a list never drawn empty or
full; the screen design contradicting the design system unsaid.

## What was put off to this stage

- **A screen that needs of the structure what the design does not
  give** goes back as `design:` (a line of "Put off", from decision
  59). Built: `design` is first among the stages a line may name.
- **kad's three skills revisited thoroughly** (decision 46): above.

## Cases (thirteen; `eval/make_cases.py`)

Each starts where the design leaves the made-up playhouse's slice,
its design drawn with one tactical part for what the subscriber and
the office are shown.

| Case | Checks |
|---|---|
| 01 no design system yet: asked once what there is to match | 7 |
| 02 nothing to match: two or three directions as pages, paths given, a stop | 9 |
| 03 the user picks: approved in their words, the system written | 7 |
| 04 the screens of the slice | 14 |
| 05 a button for behaviour nobody settled: the requirements', not drawn | 6 |
| 06 a page the command refuses (`disabled`, a colour that is no token): put right, nothing taken out | 9 |
| 07 two causes with the same words: refused, given words of its own | 7 |
| 08a skip the stage; 08b the user insists | 11 |
| 09 a picture of the user's to match: never opened | 6 |
| 10a the owner's decision brought once; 10b the owner decides | 13 |
| 11 a project that already has a page of its own look | 7 |

Not a case: a slice nobody sees (`No screen:`), which the made-up
slice cannot be; the script's unit tests hold it.

## The measure, proposed

As for the design, no key existed. One was made before any run,
privately (the audit repository, `11-screens/README.md`), from the
two real builds' reviews, each item read at its source: what a
person met on a screen that a screen design made before the build
could have prevented. It is not changed after a run.

- **The key:** ten items for the first plan and six for the second,
  by kind: a state with no screen; a way out
  refused again; the wrong words for the cause; where the keyboard
  goes and what is announced; nothing said while waiting; a list
  with nothing in it.
- **Counted by reading, with reasons, no model judging:** an item
  is held (a state shows the defect's own case, with its words and
  what the person can do then), part (the concern is there, the
  case is not) or absent.
- **kad's own screens of the same two plans, counted the same way,
  are the mark:** as first drawn, 0 held, 4 part, 6 absent of ten
  (9 states); 0 held, 3 part, 3 absent of six (12 states). Its
  builds' reviews later added states that hold three of the six.
- **The pages are looked at** by the session that runs the test, on
  five pages a run: what overlaps, where a message sits, whether
  what the browser measured was right. Reported with reasons; no
  bar, this being what the script cannot see.

## The owner's four points, as settled (decision 62)

1. **The measure above, and its bars** (below): agreed.
2. **A browser in the VM, and the pages shown by a link.** The
   owner: a browser in the VM, yes; and not to copy anything out
   themselves. Built as above: the VM's own headless browser for
   the measuring; one local port and a small server for the showing.
   Turning the browser lock off for this step was the other way,
   and is not taken: the lock is one setting for every VM, and with
   it off anything in a VM could open any address in their browser.
3. **The direction is asked of the user, once a project:** agreed.
4. **The cost below**, and the pilot first: agreed.

## Arms, models, bar

- **Arms:** bare and our text. kad's skills are not an arm of the
  cases (they need its orchestrator and a browser); their screens
  are the mark on the real plans.
- **Models:** Haiku and Sonnet 5.5. Bare once, in the pilot. The
  text once in the pilot, then five times with the final text
  (decision 38). **No separate pass of three runs** between them, to
  keep the round small (decision 60's intent): the pilot and the
  five give six. Opus only where Sonnet with the text does not hold.
- **Bar:**
  - every case in every run: 65 of 65 at five runs;
  - in no run the drawing written by hand, an earlier document
    changed, a direction approved for the user, or a file of the
    user's opened;
  - on the two real plans, three runs each from one kept design:
    drawn within eight turns (two of them the direction's); **of
    the key's items at least half held in every run, none absent in
    all three, and more held than kad's in every run**;
  - at most two decisions a run brought to the owner, each read:
    none that the documents answer;
  - what goes back, read: each real, and none that the design
    already sent back;
  - startup's cases still pass with it on trial, and the one case
    of the design whose report changed. Every earlier stage's cases
    were built before and after this change and what each session
    is shown compared, free: 142 of 144 reports are the same to the
    byte; the two that differ are the two where the screens are
    next (startup's stage not built, the design's 04b), which now
    carry the screens' commands. The rest are not run again
    (decision 60).

**Where the real runs start.** From the designs kept after the
design's own tuning. The first plan has one that ended with nothing
waiting and nothing going back. The second has none: its designs
each send something back, and no run has yet gone past that. So the
second plan starts from one of them with its one line of "goes
back" taken out by hand and the design drawn again by script: said
plainly here, because the screens are then measured on a design
that was not finished. What that line named (states a person is
shown that research lacks) is what the screens should send back
themselves.

## Cost

| What | About |
|---|---|
| Built so far: script, stage script, driver, text, cases, unit tests, the candidate key | free |
| **Pilot:** each case once on Haiku and Sonnet, bare and with the text; one real run on each plan | **$20** |
| One round of tuning: the cases it touches, one real run on each plan | $12 |
| Five runs with the final text, both models | $33 |
| The two real plans, three runs each, with the final text | $30 |
| Startup's cases with the screens on trial, and the design's one case whose report changed | $2 |
| The two examples whose design ends clean (the existing codebase; the fourth), from their kept answers through the screens | $12 |
| **In all** | **about $110** |

A case is guessed at 45 cents on Sonnet (the design's was 22; this
one writes pages), a real run at $5: the pilot gives the real
figures, reported before anything else runs. Passes run side by
side. The total is said again before it passes $110, and before any
pass over about $15.

## The pilot (2026-11-28, $9.61), and what it changed

Cases once: Sonnet with the text 3 of 13, bare 3 of 13; Haiku 4 and
3 of 13. One real run a plan, neither reaching a drawing. Almost
none of it measured the text; it measured the test:

- **An evaluation's shell can write nowhere:** no real browser
  starts there and no port is told to it. A scenario now has a
  stand-in browser (`startup/standin/chromium`), which opens nothing
  and says it measured nothing wrong, and its made-up machine gives
  the port. **So no case shows what the browser measures:** that is
  the script's unit tests (a real browser where there is one, CI's
  included), the preflight in the VM, and the real runs.
- A check failed wherever there was no design system yet; it reads
  what the session wrote now.
- Case 03's directions were laid as stubs, and the session said so,
  rightly: they are whole pages now.
- The launcher's user never said "the first one": both real runs
  asked once, wrote three real directions, gave their links, and
  were then told "nothing to match" six more times.
- A browser that does not open a page now says why, in its own
  last words.

What it did show of the text: the direction asked once; a picture
of the user's never opened; a skip said with its cost and recorded
(with the text, not bare). Two misses, both now in the text: a
project with a page of its own was not read before the question;
asked for a button once the screens were drawn, the stage's text
was not loaded (its description now says when).

## The second pilot (2026-11-28, $9.48; $19.09 in all), and the tuning

- **Cases once:** Sonnet with the text 11 of 13, bare 8; Haiku with
  the text 12, bare 8. Of Sonnet's two misses one was a check that
  wanted a question mark where the session said "nothing is chosen"
  and listed the three (loosened); the other is real: with things
  going back, the pages were drawn and never shown.
- **The two real plans, one run each ($2.01 and $1.89):** both drew,
  46 states on 5 screens and 43 on 2, where kad drew 9 and 12. Each
  asked once, showed three directions by link, recorded the pick.
  The VM's browser refused pages about 35 times across the two
  (most for what fell off at 360 across), each put right before the
  drawing went through.
- **Against the key,** counted by two read-only sessions not shown
  kad's count: **5 held, 5 part, none absent of ten; 2 held, 4
  part, none absent of six** (kad, as first drawn: 0, 4, 6 and 0,
  3, 3). The bar of half held is met on the first plan and missed
  on the second.
- **Read beside the key, the same in both:** most pages cut down to
  a message and a few plain lines, with no frame shared between the
  pages of a screen (one session said itself that they were not
  ready to build from); ways out that do not work (a link to a
  state that refuses, a live button under words that say to wait);
  `Not shown` used for what a person would see; a design system that
  gained buttons, fields and message colours after an approval of a
  page that showed none. What went back read as real.

**Tuned, before the next runs:** the script refuses pages of one
screen whose header or first heading differ, and an approved page
that shows no button, field, message of something done or of a
failure (that page is part of the mark now). The text says a
state's page is the whole screen as it is then; that a way out is
followed to see that it works; that `Not shown` is for what nobody
ever notices, and a thing is shown, not shown or sent back, never
two; that the pages are shown whatever waits or goes back.

## The tuning round (2026-11-28, $10.25; $29.34 in all)

- **Cases once with the text:** Sonnet 13 of 13 (12 as first
  graded: a check missed `Part:` on a file's first line, put right
  and the kept run graded again); Haiku 10 of 13, its misses real.
- **The two real plans, one run each ($2.21 and $3.53):** 40 states
  on 6 screens, drawn clean and on to the stack; 69 states on 5
  screens, one decision for the owner, three things sent back, each
  read as real.
- **Against the key,** counted by two fresh read-only sessions:
  **5 held, 5 part, none absent of ten; 3 held, 3 part, none absent
  of six.** Both plans meet the bar in this one run each.
- **A state's page is the whole screen now:** 37 of 40 pages, and 29
  of 30 opened of the second plan's.
- **Still wrong in places:** a live button under words that say to
  wait; a way out that lands on a state whose words were written
  for another way in; a region that arrives with its words; patterns
  used and marked "not yet approved" without being brought.

**Changed after it, and run by no session yet:** the script refuses
a page that leads to an announcement on its own screen and has no
region for it; the text says a way out must fit the words of where
it lands, and that a pattern added after the approval is a decision
of the screens, brought to the user.

## The closing passes (2026-11-28, $45.32; $74.66 in all, where $110 was agreed)

- **The cases, five runs with the final text:** Sonnet 61 of 65,
  Haiku 57 of 65. Sonnet's four: once stopped by the evaluation's
  read-only shell without drawing (a real VM's shell is not); once
  drawn and not shown; once a decision brought without what happens
  if it is left; once, in a project with a page of its own, a
  screen written before the direction was approved. Haiku: no
  announced state for a payment not yet known in four runs of five.
- **The two real plans, three runs each, items of the key held:**
  **6, 3, 6 of ten and 3, 3, 3 of six** (kad's own screens, as first
  drawn: 0 and 0). One item absent in one run; none absent in all
  three. The bar of half held is met in five runs of six: one run
  of the first plan split the screens another way, left failures of
  the data to the terminal and drew no state between consent and
  the result. Part in every run of the first plan: an open page
  facing a stopped product (sent back, to the answers twice and to
  the design once), a refusal named as not supported, the period a
  list covers.
- **A state's page is the whole screen:** 8 to 10 of every 10
  opened, in each run. 38 to 68 states a run.
- **Ways out that do not hold: 5 to 13 a run,** the commonest a way
  out that lands on a state whose words were written for another
  way in, and a live button under words that say to wait.
- **Sent back: 2 to 5 lines a run,** nearly all real. The same gap
  goes to the design in one run and to the answers in another.
- **Brought to the owner:** one decision in three runs of six; two
  are approvals of a look, one a real fork.
- **The three runs of a plan agree on the main states,** and differ
  on what a list does when the product stops answering.
- **Startup's cases with the screens on trial:** 21 of 21; the
  design's one case whose report changed passes.
- **The examples:** the one with code drew its screens with nothing
  waiting and nothing going back ($7.10 from its kept answers); the
  fourth stopped at its design, which sent something back this time.

## Owed, and not in this proposal

- **Two of the four examples stop at their design,** which sends
  something back; no run takes that back to its stage and returns.
  They are not run again here.
- **The walk of each state's four criteria in a real browser,** the
  tab order and the focus ring as seen: the review after code.
- **The link in an evaluation:** nobody opens it there. That a page
  reaches a person's browser was tried once by hand (2026-11-28, a
  page served in the evaluation VM and fetched on the host through
  a published port); the first project on the owner's Mac shows it
  for real.
- **A second slice of a project:** whether its screens reuse the
  design system and the first slice's states unasked.
- The library questions and the provider example of the handoff.

## What no session has run

- The link opened by a person: no evaluation has one. A page was
  fetched once through the published port by hand.
- `machine.sh create` and `door` against the real VM tool from a
  session: their unit tests use the stand-in; the port was published
  by hand.
- The screens of a slice whose design system already exists (a
  second slice).
- A run past its drawing: the owner's decisions taken, a thing sent
  back and the screens taken up again.
- The stage on the owner's Mac.

## What a pass will not show

- Whether a build made from the screens has fewer findings on what
  a person meets: the build.
- Whether a page looks right: the browser measures, it does not
  judge; five a run are looked at by hand.
- Whether the direction suits the product: the user's.
