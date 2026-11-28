# Stage 11: the screens

**Proposed (2026-11-28). Built free; nothing paid has run, and no
session has run any of it.** Its measure, its test and its cost are
below, for the owner's yes. It is the last stage that plans what is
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
| a page: language, viewport, title, one first heading, no level passed over, a label for every field, words on every button, `alt`, no `disabled`, nothing made to act as a button, no fixed width wider than a phone, no focus ring taken away, nothing fetched, no colour that is no token | weight, grouping, what looks pressable, colour never alone |
| the design system: six kinds of token or `none, deliberately`, every pair's contrast computed (4.5, or 3 for large and non-text), three patterns, approved in the user's words | the direction; that a screen needing more changes the system first |
| the part named is a tactical part of the design; what goes back names its stage, the design among them | what is the owner's and what is decided |

**What the script does not do: open a page.** It reads markup. What
overlaps, what falls off a narrow screen once drawn, and where the
eye is when a message appears are not checked; the drawing says so
in its last section, every time.

## Set beside kad

kad had three skills here, 1,224 lines: `design-system` (259),
`screen-design` (397) and `accessibility-review` (568, of which
about 230 are for planning). Ours is one text of 213 lines and a
script. Read with their evaluations and incidents:

| kad's | Here |
|---|---|
| Direction: a reference to match, or two or three whole candidates; the user picks; never "reasonable defaults" | carried, almost in its words |
| Tokens of six kinds, "none, deliberately" allowed | carried; the script holds it |
| Accessibility by construction: contrast computed for every pair, one focus treatment, targets, headings | carried; the contrast is computed by the script, not by the session |
| Nine heuristics, five copy rules, a walk as the user, five angles of self-critique | carried, shortened to what its builds got wrong: one cause one sentence, a way out that works, the thing acted on named |
| One mockup a state, at two widths, plus a long list; pictures taken | one page a state; full and empty asked by the script; **no picture**: nothing here opens a page |
| The review **drives** the mockup in a browser: tab order, computed contrast, focus seen | **not carried**: this plugin's VM has the browser locked off, and kad's own evaluations never had one either (its incident 12: a pass with no browser). The eight checks are the script's as far as markup shows them |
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
- **The pages are opened and looked at** by the session that runs
  the test, on five pages a run, at a desk's width and at 360: what
  overlaps, what is cut, where a message sits. Reported with
  reasons; no bar, this being what the script cannot see.

## Four points that are the owner's

1. **The measure above, and its bars** (below).
2. **No browser in the VM, for now.** kad's own incidents say what
   an unopened page hides. A headless browser inside the VM would
   let the script take pictures at two widths and measure what
   falls off; it needs two download hosts allowed for every
   project's VM and about 150 MB. As built there is none: the user
   opens the pages themselves (they do anyway, to choose a
   direction), and a rendered check is owed to the review after
   code, where a browser is needed in any case to walk the
   criteria. This follows the choice of decision 61. The other way:
   allow the hosts and build the rendering here, about a day's free
   work before any pilot.
3. **The direction is asked of the user, once a project:** what
   there is to match, then which page. It is the one thing this
   stage asks; everything else is decided and written down, and a
   real fork in what a person is offered is brought once when the
   screens are drawn (as the design does). The other way: the
   session picks a direction and the user overturns it.
4. **The cost below**, and the pilot first.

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

## Known wrong as built, and waiting on point 2

The text has the session give the user "the paths, to open in their
own browser". A project's VM works on a private copy of the
repository: a page written there is not on the user's machine, and
those paths lead nowhere. Found on 2026-11-28 while answering the
owner on the browser. What is proposed to them: a headless browser
in the VM draws each page as pictures (and measures what markup
does not show), and one command the user runs in their own terminal
copies the pictures out and opens them. Nothing paid runs before
this is settled and built.

## Owed, and not in this proposal

- **Two of the four examples stop at their design,** which sends
  something back; no run takes that back to its stage and returns.
  They are not run again here.
- **A rendered check** (point 2), and the walk of each state's four
  criteria in a real browser: the review after code.
- **A second slice of a project:** whether its screens reuse the
  design system and the first slice's states unasked.
- The library questions and the provider example of the handoff.

## What no session has run

All of it: the text, the cases, the script's refusals as a session
meets them, a real plan, an example. In particular nothing shows
yet whether a session writes ten to twenty pages in one sitting
that the script takes, or how many times it draws before it does.

## What a pass will not show

- Whether a build made from the screens has fewer findings on what
  a person meets: the build.
- Whether a page looks right: nothing here opens one; five a run
  are looked at by hand.
- Whether the direction suits the product: the user's.
