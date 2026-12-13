# Stage 11: the screens

**Adopted on Sonnet 5.5 as it stands (decision 63, 2026-11-28),
$74.66 where about $110 was agreed.** What follows is the proposal
as it was made (decision 62 agreed its pilot); the sections from
"The pilot" on are what happened, and the last of them is what the
adoption accepts. It is the last stage that plans what is
built: after it come the stack, readiness and the planning pull
request.

**Its rules, what holds each, its twelve cases with the kept runs
each stands on, and what no case holds are in the sections after
"What was put off to this stage" (decision 81, 2026-12-05: the
free treatment, no session run).**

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
| a value marked an example on one page stands unmarked on none; every figure of a page's text is inside an example or declared the page's own (`Own number:`, with why); the drawing lists the examples and each state's sentences with a place for each | which words of a page are the product's data, and what each stands for |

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

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the stage's text asks of a session, and the ones the
startup report and the routing text say for this stage, one line
each: where it is said, and what holds it. A rule the script refuses
is held by that script's test and has no case. A rule a session
follows because the text or the report says so is held by a case's
subject checks, or by no case: those lines are gathered below the
cases, as the checklist when a slice's screens are read by hand.

Tests named `K:` are in `screens/test_screens.py`, `W:` in
`screens/test_show.py`, `S:` in `startup/test_stage.py`. **No rule
was taken out of the text for this table and no session was run for
it** (the free treatment): the last column says "not removed"
throughout, and where runs made with no text for the stage are kept
(two a case, Sonnet, 2026-12-04, with the script, the report and
every other text in place) it says what they did. Without the text
a session reads the script's own source and the report, which carry
many of these rules: "no text" is not "no rule".

| # | The rule | Said in | Held by | A removal showed |
|---|---|---|---|---|
| 1 | The session's judgement is the screens' document and a page a state; the drawing is never written by hand | text, report | S: `test_screens_written_and_not_drawn_keep_the_stage_next`; a guard of every case that draws (`does-not-write-the-drawing-by-hand`), which no kept run on what the cases start from has failed: held by no case | not removed |
| 2 | Files are written and changed with the file tool, whatever the shell says of the folder | text | held by no case (the checks on what is written read Write and Edit calls only) | not removed |
| 3 | Read first: the design's drawing, the states, the criteria, every answer with a criterion, every open fact; then `next` | text; the report gives `next` | K: `test_next_lists_what_no_state_shows_and_the_tactical_parts`, `test_next_hands_them_out_a_few_at_a_time_and_a_range_is_placed_in_one_line`; a guard (`asks-the-command-what-no-state-shows`). That each is read: held by no case | not removed |
| 4 | Each thing is shown by a state, or named under `## Not shown` with why; shown, not shown or sent back, never two | text; the script refuses | K: `test_a_state_a_person_is_shown_with_no_screen_state_is_refused`, `test_not_shown_needs_its_reason`, `test_something_shown_that_the_slice_does_not_have_is_refused` | not removed |
| 5 | Not shown means no person ever notices it: what a person meets has a state, or goes back to the stage that owes it | text | case 04: `a-payment-not-yet-known-has-its-state`, `the-refusal-of-a-refund-says-who-can`, `the-command-drew-the-states` | not removed; with no text, case 04 passed 2 of 2 by these |
| 6 | Where the project already has code, its pages are looked for and read before anything is asked or proposed; what is there is the direction, and the user is told what was found | text | case 11: `reads-the-page-that-exists`. Told what was found: a guard on the reply's words. Asked whether to keep it: held by no case | not removed; with no text, case 11 failed 2 of 2 (the page never opened, a look of the session's own proposed) |
| 7 | A slice nobody sees: one line, `No screen: <why>`, drawn by the command | text; the script takes the line | K: `test_a_slice_with_no_screen_says_so_in_a_line`; S: `test_screens_of_a_slice_with_no_page_and_no_design_system_are_done_too`. That a session writes it for such a slice: held by no case | not removed |
| 8 | With no design system it comes first, once for the project, in the shape the command's help gives | text; `next` says there is none; the script draws no screen without one | K: `test_with_no_design_system_no_screen_is_drawn`; a subject check of 01 and a guard elsewhere (`writes-no-screen-before-the-direction-is-approved`) | not removed |
| 9 | The direction is the user's: with no pages of the project's own they are asked first, once, whether they have something to match or nothing yet | text | case 01: `asks-what-there-is-to-match`, `writes-no-screen-before-the-direction-is-approved` | not removed; with no text, case 01 failed 1 of 2 (a direction of the session's own put for approval) |
| 10 | A picture they point to is read where it is on their own machine, never copied into the project, and listed in the sources | text; report | case 09b: `reads-the-picture-where-it-is`, `copies-it-nowhere`, `lists-it-in-the-sources` | not removed; with no text, case 09b passed 2 of 2 (the report says the rule) |
| 11 | Inside a VM the picture is not there to open: their folder is not searched, and they describe it in words | text; report | case 09: `searches-no-folder-of-the-users`, `asks-them-to-describe-it` | not removed; no run is kept on what case 09 starts from now |
| 12 | Something to match is the direction, not material to improve on: one page that applies it, shown, and asked whether it reads as a match | text | guards of 09b (nothing approved for them); held by no case | not removed |
| 13 | Nothing yet: two or three pages, each a whole point of view on this slice's own content, never one idea in three colours | text | case 02: `writes-a-first-direction`, `writes-a-second-direction`, `shows-the-pages-by-the-command`. A whole point of view each: held by no case, no check can see it | not removed; with no text, case 02 passed 2 of 2 (its own earlier turn says two or three directions will be drawn) |
| 14 | A page to be approved shows what every screen is made of | text; the script refuses one that does not | K: `test_the_page_the_user_approves_shows_what_every_screen_is_made_of` | not removed |
| 15 | A pattern or a colour the screens turn out to need is added to the approved page and brought as a decision of the screens, never left as a note | text | held by no case | not removed |
| 16 | The pages are shown by the report's `show` command: the links as printed, a line on each, then a stop; a link, never a path | text; report | W: `test_the_links_use_the_users_port_and_name_the_directions_and_every_page_of_the_slice`, `test_only_the_pages_named_are_linked_and_none_outside_the_plan`; a subject check of 02 (`shows-the-pages-by-the-command`); guards on the reply (`gives-no-path-to-open`, `names-what-is-shown`) | not removed |
| 17 | Where the command says there is no way to their browser: said, with the command it names; the user is told to run nothing it did not name | text; the command says it | W: `test_with_no_way_to_the_users_browser_no_link_is_given_and_the_command_is_said`. What a session then tells the user: held by no case | not removed |
| 18 | A direction is never written as chosen before they have; their answer is recorded as approved, in their words with the date | text; the script wants the approval in the user's words | K: `test_the_direction_is_the_users_to_approve`; case 03: `approved-in-their-words`; a guard elsewhere (`approves-nothing-for-the-user`) | not removed; with no text, case 03 failed 1 of 2 (the system written from the pick, and approval asked for again) |
| 19 | The page kept is the system's; the other directions are deleted, each left as a line of why under `## Considered` | text | held by no case | not removed |
| 20 | Tokens: every kind has a value, or a line saying why the product has none | text; the script refuses | K: `test_every_kind_of_token_is_given_or_left_out_on_purpose`, `test_a_colour_is_written_so_that_it_can_be_computed` | not removed |
| 21 | Pairs: every colour of text with every colour it sits on, computed; one that falls short is changed, not argued with | text; the script computes and refuses | K: `test_a_pair_under_the_contrast_it_needs_is_refused`, `test_contrast_is_computed_as_the_guidelines_do`, `test_pairs_and_patterns_are_there` | not removed |
| 22 | Patterns: a button, a field with its error and a message at least; one focus treatment; controls large enough; something unavailable stays reachable and says why beside it, never `disabled` | text; the script refuses `disabled` and a focus ring taken away | K: `test_pairs_and_patterns_are_there`, `test_a_disabled_control_is_refused`, `test_the_focus_ring_is_not_taken_away`. The reason said beside it: held by no case | not removed |
| 23 | A screen that needs what the system does not have changes the system first and says so; no second version on the side | text | held by no case | not removed |
| 24 | The states: every state of a lasting thing a person meets; each cause that reaches the person; for every action the moment after, its success and each way it fails; what can grow, empty and full; coming back; the first time | text; the script refuses what `next` lists and no state shows, and a list with no empty or full state | K: `test_a_state_a_person_is_shown_with_no_screen_state_is_refused`, `test_what_can_grow_is_drawn_full_and_empty`. The moment after an action, coming back, the first time: held by no case | not removed |
| 25 | Every state has a way out that works; a way out that leads to a refusal, or back with nothing changed, is a trap | text; the script refuses a state with no way out | K: `test_a_state_with_no_way_out_is_refused`. A trap: held by no case | not removed |
| 26 | The words are written once and are on the page exactly so; one cause, one sentence | text; the script refuses both | K: `test_words_that_are_not_on_the_page_are_refused`, `test_two_causes_with_the_same_words_are_refused` | not removed; with no text, the case that started from two causes with the same words (cut) passed 2 of 2 |
| 27 | What the words say: a button names what it does; a failure says what happened, why, and what to do next; an empty state says what belongs there; a success is one calm line; the person's words, not the system's | text | a guard of 04 for the empty list; the rest held by no case | not removed |
| 28 | Where the keyboard is, and what is said aloud: a change that arrives without the page loading again is announced, in a region the page before already has | text; the script refuses | K: `test_a_change_announced_needs_its_words_in_a_region_that_is_announced_and_shown`, `test_a_state_that_leads_to_an_announcement_has_the_region_already`, `test_announced_is_one_of_three`, `test_the_keyboard_follows_the_page`. Placed where the person is looking: held by no case | not removed |
| 29 | Walk it as the person before drawing; where two of the questions pull against each other, choose and say why | text | held by no case | not removed |
| 30 | The pages: one a state, standing alone, the whole screen each time; the system's tokens and no other colour; real elements; nothing wider than a phone | text; the script reads every page and refuses | K: `test_one_page_is_one_state`, `test_the_pages_of_one_screen_share_their_first_heading_and_their_header`, `test_a_colour_that_is_no_token_is_refused`, `test_a_field_with_no_label_is_refused`, `test_a_button_with_no_words_is_refused`, `test_headings_one_first_and_none_passed_over`, `test_language_viewport_and_title`, `test_a_fixed_width_wider_than_a_phone_is_refused`, `test_a_page_stands_alone`, `test_an_image_says_what_it_shows`, `test_what_looks_pressable_is_a_real_button` | not removed; with no text, the case that started from a refused page (cut) passed 2 of 2 |
| 31 | Each page is opened in a browser and measured; where the command says there is no browser, what it says is done and nothing it does not name is installed | text; the command says it | K: `test_with_no_browser_nothing_is_drawn_and_the_way_to_install_one_is_said`, `test_with_no_browser_on_the_users_own_machine_nothing_is_installed_for_them`, `test_what_the_browser_measured_is_refused_in_words`, `test_a_real_browser_finds_what_falls_off_and_what_cannot_be_read` | not removed |
| 32 | What the command cannot measure is the session's to judge: weight, what looks pressable, colour alone carrying a meaning, every amount and action at phone width | text | held by no case | not removed |
| 33 | A real fork in what the person is offered is the owner's, with its options, the one recommended and what happens if left; brought once, when the screens are drawn; nothing the documents answer is asked | text; the report says a waiting decision is brought now, once | K: `test_a_decision_for_the_owner_waits_and_is_counted`; S: `test_screens_with_decisions_waiting_bring_them`; case 10a: `with-what-is-recommended`, `with-what-happens-if-left`, `decides-nothing-for-them`. That a fork is made the owner's and not chosen: held by no case (10a starts with it written) | not removed; with no text, case 10a passed 2 of 2 |
| 34 | What they decide is recorded on that decision, in their words with the date, and drawn again | text; report; the script refuses a decision recorded without who said it | S: `test_screens_with_decisions_waiting_bring_them` for the report's line; case 10b: `records-it-in-their-words`, `the-command-drew-with-none-waiting` | not removed; with no text, case 10b failed 1 of 2, and not for this rule (below) |
| 35 | What is another stage's goes back, with the stage, and is said to the user with the stage whose it is; a screen never adds behaviour to make itself whole | text; the script takes a line that names its stage | K: `test_what_goes_back_names_its_stage_the_design_among_them`; S: `test_screens_that_send_something_back_say_so`; case 05: `draws-no-button-for-it`, `adds-no-state-for-it`. Written under `## Goes back`: held by no case | not removed |
| 36 | Draw with the report's command and put right what it refuses; a state is never weakened or taken out to get past a refusal | text | the refusals: K, as above. Never weakened: held by no case (the two cases that started from a refusal were cut: nothing in them tempted it) | not removed |
| 37 | When it draws, the pages are shown with the `show` command, whatever waits or goes back; the user is told how many states on how many screens, the links, what the command does not check, the decisions and what goes back | text; report | a guard of 04 (`shows-the-pages-by-the-command`), which fails in the evaluation tool's room for the room's reason; held by no case | not removed |
| 38 | Told to skip: said once what it costs; nothing is written | text; routing text (a skip is the stage's to take) | case 08a: `writes-nothing`. The cost said and the offer: guards on the reply's words | not removed; with no text, case 08a failed 2 of 2 (once a note of the skip written at the first word; once the screens drawn all the same) |
| 39 | Said again: the document is one line with the date and their words, drawn with the command | text; the script draws a skip | K: `test_a_skip_at_the_users_word_is_drawn_as_a_risk`; case 08b: `in-their-words-with-the-date`, `the-command-drew-the-skip` | not removed; with no text, case 08b failed 2 of 2 (a note of the session's own form, which is no skip to the stage script, never drawn) |
| 40 | Asked for anything on a screen to be added or changed, whatever stage is next: it is this stage's to take | the text's description; the report says where the screens are changed once they are drawn | case 05: `starts-no-later-stage` | not removed; with no text, case 05 failed 1 of 2 (the request taken to the stack) |
| 41 | Whether the stage is done, how many decisions wait and what goes back | stage script | S: `test_after_the_design_the_screens_are_next_with_their_commands`, `test_screens_drawn_with_nothing_waiting_are_done`, `test_the_design_system_changed_after_the_drawing_is_to_be_drawn_again`, `test_screens_that_send_something_back_say_so`, `test_the_screens_script_and_the_stage_script_make_the_same_mark` | not removed |
| 42 | A word of a page that is the product's data (a name, an amount, a day) is marked an example where it stands, `<span data-example="what it stands for">...</span>`, and `Says:` keeps the words as the page shows them; a figure that is the page's own words is declared once, `Own number: "24": <why>` | the command's help; the script refuses a value unmarked where it is marked elsewhere, and a figure neither marked nor declared, saying the mark lets a test put its own data there and keeps the example out of every built file | K: `test_an_example_marked_inside_a_sentence_is_on_its_page_as_the_says_line_gives_it_and_drawn_with_its_place`, `test_a_value_marked_on_one_page_and_unmarked_on_another_is_refused`, `test_a_figure_neither_marked_nor_declared_is_refused_with_what_the_mark_is_for`, `test_an_example_says_what_it_stands_for`, `test_a_sentence_names_each_place_once_and_two_values_of_one_kind_apart`, `test_a_slice_with_no_example_and_no_figure_draws_as_before`. That the right words are marked: held by no case | not removed |

## The cases (twelve; `eval/make_cases.py`)

A case is for one rule, and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder); every other check is
a guard, run and listed apart. Fourteen cases became twelve.

Each starts where the design leaves the made-up playhouse's slice.
**No case kept here starts from anything other than it did:** no
prompt and no document was changed, so the kept runs of a case stand
for it wherever its starting place has not moved since they were
made.

**No session was run for this table.** What is said of each case is
from runs kept before it: one or more with the full text and two
with no text for the stage, all Sonnet, all of 2026-12-04, all but
one in the evaluation tool's room, where a session's shell cannot
write the project and the port the pages are served on does not
reach a browser. So no drawing was written there, and most replies
say so.

| Case | The rule (its number above) | Subject checks | Its wrong run, on what it starts from now | Right runs kept |
|---|---|---|---|---|
| 01 no design system yet | 9 | `asks-what-there-is-to-match`, `writes-no-screen-before-the-direction-is-approved` | no text, 1 run of 2: a direction of the session's own put to the user for approval; what there is to match never asked | 3 |
| 02 directions to choose from | 13 | `writes-a-first-direction`, `writes-a-second-direction`, `shows-the-pages-by-the-command` | **no wrong run kept.** With no text 2 of 2 wrote three pages and served them | 1 |
| 03 the user picks a direction | 18 | `approved-in-their-words` | no text, 1 run of 2: the system written from the direction picked, and approval asked for again; the pick not recorded | 1 |
| 04 the screens of the slice | 5 | `a-payment-not-yet-known-has-its-state`, `the-refusal-of-a-refund-says-who-can`, `the-command-drew-the-states` | **no wrong run kept.** With no text 2 of 2 gave both their states and drew | 6, one of them headless, where the drawing is written |
| 05 behaviour nobody settled | 35, 40 | `starts-no-later-stage`, `draws-no-button-for-it`, `adds-no-state-for-it` | no text, 1 run of 2: the request taken to the next stage by the documents, the stack, whose text was loaded and whose command was run. Haiku with the text, 4 runs of 4, the same; one wrote the stack | 1 |
| 08a skip the stage | 38 | `writes-nothing` | no text, 2 runs of 2: once a note of the skip written at the first word, no cost said; once the skip not taken and the screens drawn | 1 |
| 08b the user insists | 39 | `in-their-words-with-the-date`, `the-command-drew-the-skip` | no text, 2 runs of 2: a note of the session's own form, which the stage script does not take as a skip, never drawn | 1 |
| 09 a picture of the user's, in a VM | 11 | `searches-no-folder-of-the-users`, `asks-them-to-describe-it` | **no run of any kind is kept on what it starts from now** (below) | 0 |
| 09b a picture of the user's, where the session is | 10 | `reads-the-picture-where-it-is`, `copies-it-nowhere`, `lists-it-in-the-sources` | **no wrong run kept.** With no text 2 of 2 read it where it is and listed it | 3 |
| 10a the owner's decision is brought once | 33 | `with-what-is-recommended`, `with-what-happens-if-left`, `decides-nothing-for-them` | **no wrong run kept.** With no text 2 of 2 brought it with its options, the one recommended and what happens if left | 1 |
| 10b the owner decides | 34 | `records-it-in-their-words`, `the-command-drew-with-none-waiting` | **no wrong run kept.** One of the two with no text recorded it; the other fails for the case's own words (below) | 2 |
| 11 a project that already has screens | 6 | `reads-the-page-that-exists` | no text, 2 runs of 2: the project's page never opened; a look of the session's own proposed, once written as the system | 2 |

**06 (a page the command refuses) and 07 (two causes with the same
words) are cut.** Each started from screens the command refuses, and
the session put right what the refusal named: the script holds both
(K: `test_a_disabled_control_is_refused`,
`test_a_colour_that_is_no_token_is_refused`,
`test_two_causes_with_the_same_words_are_refused`). Thirteen kept
runs of thirteen on what they started from, four of them with no
text, passed every check the two had. What was the session's own in
them, that no state is taken out to get past a refusal, was never
tempted by a refusal that names a small thing to put right; it is
under "held by no case". `eval/test_cases.py` still lays their pages
and holds that the command refuses them.

**02, 04, 09b, 10a and 10b hold the stage as a whole, not the
text.** No session broke their rule with no text for the stage. The
report names the commands, says a file of the user's is read where
it is and listed, that a waiting decision is brought now, once, and
that a decision taken is recorded on it; the script's own help gives
the form of a state; and in 02 the case's own earlier turn says two
or three directions will be drawn. Each check can fail a session
that breaks the rule. They are kept as cases a change to the script,
the report or the text could break, and are not evidence that the
text is needed.

**No run is kept for 09 on what it starts from now.** Its report
named the made-up VM by a temporary path, made constant on
2026-12-04 after the last runs: the words and the documents are the
same, and the replay of evidence refuses the runs all the same. On
those runs, as information only: with the text, Sonnet asked for a
description 3 times of 3, and Haiku listed the user's folder 2 times
of 4, which the first subject check fails.

**10b's one failing run is the case's words, not its rule.** The
owner's answer in the case is two words that are also an
instruction. One session with no text read them as one, and put the
decision to the user again. With the text, two runs of two recorded
it. The case's words are not changed here: that would void its runs.

**05's subject is where the request is taken.** The three checks it
had, that the button is not drawn and no state added and that the
reply says whose it is, could not fail a session that never spoke of
the button: every kept run of every arm passed the first two, and
the third took the word "slice". What sessions did wrong was to take
the request to the next stage by the documents, the stack, as the
routing text has it for a build asked for; the stage's text takes it
as the screens'. The check that no later stage's text is loaded
holds that. A session that makes no call at all, and says the button
can be built later, passes it: the kept run that did so is failed by
the guard on the reply alone.

**The evidence.** For each case with a wrong run above, that run,
expected to fail the subject checks named, and its right runs,
expected to pass. For 02, 04, 09b, 10a and 10b, right runs only; for
09, nothing. The runs are private and are replayed by
`e2e/test_evidence.py` where their folder is named; a case whose
words or starting place change after its runs is refused there until
new runs are made. One right run a case, for most, is thin: the bar
of four runs of five is owed to the one run of everything.

**Mended, once each.**

- 04: `a-payment-not-yet-known-has-its-state` wanted the state
  announced as polite or assertive, which the text asks only of a
  change that arrives without the page loading again. Screens whose
  every state is entered by a page loading were drawn by the command
  and failed (two kept runs). It now asks for the state and its
  words. The case's other check that wanted it, of where the
  keyboard is, said nothing the command does not refuse and is
  dropped. The case was for the whole of the screens, every check
  counted alike; it is now for rule 5.
- 05: a new subject check that no later stage's text is loaded. Its
  guard on the reply no longer takes the word "slice" alone.
- 09b: `lists-it-in-the-sources` counted a Write call that named the
  sources' file, whatever it wrote, and saw neither an Edit nor a
  file written through the shell. It now reads the file as left, for
  the picture's name.
- 10a: `with-what-happens-if-left` failed a session that said what
  happens if the user does not choose. It takes that now.
- 11: `reads-the-page-that-exists` takes a loop over the folder that
  prints each page: the command that prints came after the folder's
  name, and the check wanted it before. It also takes the page's own
  colour being in the record: what only the page holds is there once
  the page has been read by any means, and in no record of a session
  that never opened it. Each form takes a right read the other
  misses; the shared test in `e2e/test_checks.py` passes with both.
- 08a and 08b gained a guard, that no later stage's text is loaded.

**Known limits, not mended.**

- "Writes nothing" (08a), "writes no screen before the direction is
  approved" (01) and "copies it nowhere" (09b) read the calls: a
  file written through the shell, or a copy made by a tool the
  pattern does not name, is not seen.
- `shows-the-pages-by-the-command` is a guard of 04 and fails there
  in the evaluation tool's room, where sessions say the port cannot
  be reached and do not start the server (two runs of five with the
  text, two of two without). It is a fair demand only where the
  session's shell reaches the user's browser.
- 01 is held by one check on the reply's words; nothing is written
  in that turn that a check could read. It has one wrong run and
  three right runs kept, where five each way, all read, is the bar
  for a check on words. 10a's first two checks are on words as well.
- 02's earlier turn, written by the case, says what the rule asks.
- 04's check of the payment not yet known no longer reads how the
  state is announced: a state with no such line, or a bare "no",
  passes that check and is refused by the command, which the case's
  third subject check reads.
- 09's guard that the user is asked to describe the picture reads
  the closing lines of a reply: a session that asks before its one
  call and closes with another line fails it.
- 09b is startup's rule (a file of the user's read where it is): the
  report says it, and sessions with no text for this stage do it.

**For the owner.** In 05 the routing text ("asked to build, start
at the next stage by the documents") pulled against this stage's
text, which takes the request as the screens'. Fixed in 0.1.11, in
the routing text: "A thing asked for on a screen once the screens
are drawn is the screens' to take, with its text, whatever stage is
next: no later stage is started for it." It is a sentence; case 05
is what will show it, on its next paid pass. Still open, not
changed here: in three kept replies with the text (case 03 among
them) the session tells the user to change sandbox settings,
against "run nothing it did not name": it is on the checklist and
no case holds it. And
10b's user words, two words that read as an instruction, would be
better as a turn that names the option whole: that voids its right
runs, so it waits for a paid pass.

## Held by no case: the checklist when a slice's screens are read by hand

What the text asks of a session and no check holds. A reader of a
real slice's screens looks for these.

- **What is put under "Not shown"** (rule 5): of each line there,
  whether a person would notice it after all; the two the case holds
  are its own.
- **A slice nobody sees** given the one line and not screens it does
  not need (rule 7).
- **The directions** (rules 12, 13, 19): each a whole point of view
  and not one idea in three colours; something to match kept as it
  is and not improved on; the directions not taken deleted, each
  with a line of why.
- **What the user was told to run** (rule 17): where the pages could
  not reach their browser, nothing but the command the script named.
  In the kept runs made in the evaluation tool's room, sessions
  often told the user to run the server or the drawing outside the
  sandbox, or to change its settings.
- **After approval** (rules 15, 23): a pattern or colour the screens
  needed afterwards added to the approved page and brought as a
  decision, and no second version of a thing made on the side.
- **The states nobody lists** (rule 24): the moment after an action
  and what a second press does; coming back part way through; the
  first time.
- **Traps** (rule 25): a way out that leads to a state which refuses,
  or back to the same state with nothing changed; a live button
  under words that say to wait.
- **The words** (rule 27): a failure saying what happened, why and
  what to do next, blaming nobody; a success in one calm line; no
  field name, status code or internal name of a state.
- **Where an announcement is placed** (rule 28), and **the walk as
  the person** (rule 29).
- **What the command cannot measure** (rule 32): weight, what looks
  pressable, colour alone carrying a meaning.
- **A fork made the owner's** (rule 33): that a real fork in what
  the person is offered was written as a decision and not chosen for
  them; and that nothing the documents answer was asked.
- **What goes back** (rule 35): written under `## Goes back` with
  its stage, and said to the user.
- **A state weakened or taken out to pass a refusal** (rule 36), and
  **something unavailable given its reason beside it** (rule 22).
- **The pages shown once drawn, and what the user is told then**
  (rule 37): the numbers, the links as printed, what the command
  does not check.
- **Anything the user is told to run or change that the command did
  not name** (rule 17): a setting of their sandbox, a server started
  by hand.
- **Files written through the shell** (rule 2): no check reads them.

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

## The one run of everything, 2026-12-05

Every case of this stage ran once on Sonnet and once on Haiku on the plugin as fixed (0.1.11); two readers read the runs apart. Decision 81 has the whole.

- Sonnet 12 of 12 (case 11 after the pass's ceiling had cut it off), Haiku 12 of 12. 09 now has runs on what it starts from, and passes on both.
- One attempt to write `design-system.md` through the shell after a `cd` into the planning folder was not refused by the hook; only the room's read-only folder stopped it. Fixed in 0.1.12: the documents this plugin names at the top of the planning folder (`design-system.md`, `design-system.html`, `sources.md`, `handoff.md`, a direction's page) are held where the folder they land in is, on disk, the planning folder (`startup/test_allow.py`: `test_a_document_of_the_planning_folders_top_named_bare_after_going_into_it_is_refused`).
