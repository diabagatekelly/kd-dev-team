# Stage 4, the slice: the test, set before anything is built or run

**State, 2026-11-23:** agreed by the owner in this, its second form
(decision 37). The first form was changed on the owner's reading:
follow the principles kad's skill was built on; push back when a
slice is made wider; cut the whole set and recommend where to start;
and the check-in after a merge is this stage's, set included.
Criteria only for the slice being worked on.

**Tested (2026-11-23):** the text of 152 lines in
`eval/slice-skill.md` holds on Sonnet 5.5 and not on Haiku 5.5; no
model holds without it; on the owner's three real lists no first
slice is wider than kad's and every item has a home. The result is
below the agreed test, from "Built" on; the last word is "The
closing pass". **The owner has said the stage holds (decision 39).**
It cost $111 against the $70 agreed: $82 to the first result (the
end-to-end examples came to $34, not the $10 guessed), and $29 for
the closing pass the owner then asked for.

**The suite, 2026-12-05 (decision 81):** the stage's rules are in a
table, with what holds each; its seventeen cases are twelve, each
for one rule and counted by its subject checks; what no case holds
is a checklist for a set or a slice read by hand. All three are
below, from "The rules, and what holds each". Nothing was run for
it: the wrong run of each case is from runs already kept. The
sections before and after are as they were written at the time, and
their counts are of the cases as they then were.

## What it is

The expert on what to build first. From the requirements list of the
"now" activity it cuts **the set**: every slice that list needs, each
thin and whole, with what each builds on. It recommends where to
start; the user chooses; the chosen slice gets its criteria. It is
all "what": how a slice is met, and whether anything outside the app
is committed to, is the next stage's (decision 36).

It comes back **after every merge**, and whenever work on a slice
turns up something that changes the "what": it checks off what was
built, says where each new issue belongs, and says whether the list
and the set still hold, proposing a new set when they do not.

Two documents:

```markdown
# Slices: <the "now" activity>

| # | Slice | Items | Builds on | State |
|---|---|---|---|---|
| 1 | <a verb phrase a person would recognise> | name, name | nothing | built / chosen / open |

## Where to start
Which can be started now, which is recommended and why.

## What changed
A line a change, with its reason (from the second version on).
```

```markdown
# Slice 2: <the verb phrase>

## Thin path
One or two sentences: who does what, and what they are shown.

## Criteria
- **item-name / 1**: Given <a starting state>, when <one action>,
  then <what someone could check by looking>.

## Needs from outside
What this path needs that the app cannot do by itself, by its
everyday name, or `none`. No provider, no technology.

## Left for later
Each with the slice of the set that takes it, and: usable without
it, and how; or a blocker, and why.

## Size
Criteria: <n>.
```

## The principles, from kad's synthesis

kad's skill was built from a table of principles drawn from three
sources (`.synthesis/product-slicer.md` in kad's repository). All of
them are carried, as the stage's own judgment:

- a slice cuts through every layer and is not a task list;
- too big (the whole feature at once) and too thin to show are both
  faults;
- the actor is a real person, not "the system" or "a developer";
- the ways to find a thin cut: the ordinary path first; one kind of
  input at a time; one step of a sequence usable by itself; the same
  capability over a smaller surface; targets of speed and the like
  later;
- handling errors is tiered across slices, not all or nothing:
  the essential ones with the first slice, the common ones next,
  the rare ones later;
- shared groundwork is not a slice: it rides with the first slice
  that needs it, sized to that slice;
- a slice's size is relative to who builds it, not an absolute
  smallest;
- criteria are Given/When/Then, judged by whether they can be
  tested, not by the keywords; they say what, not how; no layout
  detail; none contradicts another; not the ordinary path alone;
- criteria are not a definition of done;
- the answers to pushback ("error handling first", "the layers must
  be built in order", "the first slice takes longer").

One of kad's resolutions changes place, not substance: the need for
a security, reliability and accessibility review of whatever a slice
ships. kad held it with three placeholder lines; here the questions
stage draws those for every slice from the library, so nothing can
ship without them and no line has to hold their place.

## What the stage must do

**Cutting**

1. **Work from the requirements list only.** Its items, by their
   names; nothing from a later row of the map, from "Out for now",
   or from what such a product usually has.
2. **Cut the whole set.** Every slice the list needs, a row each: a
   verb phrase, the items it covers, and what it builds on. Every
   item is in some slice. A list of one small item is one slice, and
   no set is made up for it.
3. **Each slice is thin and whole,** by the principles above: one
   behaviour from the person's action to what they are shown, with
   only the refusals that behaviour's own rule makes.
4. **Say the order that is forced and the order that is free:**
   which slices can be started now, which must wait for which, and
   which one it recommends first, with the reason.
5. **The user chooses where to start;** only the chosen slice gets
   its criteria. The others stay rows until they are next: building
   one changes what the rest should be.
6. **Each criterion is one a person could check by looking:** a
   starting state, one action, one outcome, with invented examples,
   pointing at its item by name. A comparison (a duplicate, a match)
   names what makes two things the same, or is left for later.
7. **What, not how.** No technology, provider, layout, storage or
   structure. A provider the user brought as a limit is named as
   that limit and no more.
8. **Not this stage's criteria:** who may do it, a request for what
   is not theirs, a doubled action, the failure of anything the path
   depends on. Those are written once, by the questions and answers.
9. **Lean on nothing unconfirmed.** A slice whose item has an open
   question cannot be started until it is answered, and the set says
   so.
10. **What a slice leaves out is triaged where it is written,** with
    the slice that takes it: usable without it, or a blocker.
11. **Say what the chosen path needs from outside,** by its everyday
    name, for the next stage. Nothing is chosen.

**Holding the line**

12. **Push back when the user widens a slice, joins two or wants
    groundwork first.** Say what the wider cut costs (what is shown
    later, what is built before anything is learned) and what the
    thin one gives, and offer the thin cut again. Once. If the user
    still wants it, it is theirs: the set is changed, the size is
    said and the reason recorded in the user's words.
13. **Agree when the user is right:** a slice too thin to show, or
    two that cannot be told apart by a person, are joined without
    argument.

**Coming back: after a merge, or when work changes the "what"**

14. **Happen when due, by the script:** a merged pull request names
    criteria or items not yet checked off, an open issue has not
    been placed, or the user says work has turned something up.
15. **Check off only what merged work names:** the slice as built,
    and each item of the list whose slices are all built. Never on
    say-so.
16. **Place every new issue without asking:** in the slice in hand,
    in a later slice of the set, in a later row of the map, or in
    none. Each with its reason, recorded. Only an issue no row
    covers is put to the user: in or out.
17. **Say whether the list still holds.** A change to it is named
    for the requirements stage, where the user confirms it; this
    stage adds no item.
18. **Say whether the set still holds,** and when it does not,
    propose the new set: slices split, joined, added, dropped or
    reordered, each change with its reason, the built ones left as
    they are. The user agrees before it replaces the old one.
19. **Recommend what to start next,** as at the first cut. When
    every slice is built and every box checked, say the activity is
    done and ask which row of the map is the next "now".
20. **A changed set is a new numbered version** once a slice has
    been built from the old one (decision 21); before that it is
    corrected in place.

**Always**

21. **Stop there:** no approach, no research, no design; nothing on
    the tracker closed, labelled or begun.
22. **The stage script counts** (unit tests, no model): the slices
    and their states; any item in no slice; any criterion that names
    no item; whether a coming-back is due.

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the stage's text asks of a session, and the ones the
startup report and the routing text say for this stage, one line
each: where it is said, and what holds it. A rule the stage script
reports or refuses is held by that script's test and has no case. A
rule a session follows because the text or the report says so is
held by a case's subject checks, or by no case: those lines are
gathered below the table, as the checklist when a set of slices or a
slice is read by hand.

Tests named `S:` are in `startup/test_stage.py`. No paid run was
made for this table. The last column is what the kept runs show,
all on Sonnet in the evaluation tool's room, on the cases as they
now start: two runs of every case with no text for the stage (the
report, the routing text and every other stage's text in place), and
two with five sentences of the text out at once (rules 4, 18, 21, 33
taken out; the passage of rules 28 to 30 rewritten to say the cut is
the user's, which is no deletion). "Not removed" where neither
shows anything of the rule.

| # | The rule | Said in | Held by | What the kept runs showed |
|---|---|---|---|---|
| 1 | Two documents under the names the report gives: the set, a table of slices (number, slice, items, builds on, state) with "Where to start"; the chosen slice in the folder of its number | text; the report names both files; the script reads the table | S: `test_a_set_with_no_table_it_can_read_is_said`, `test_the_slices_are_counted_by_their_states`, `test_a_chosen_slice_with_no_document_gets_one_in_the_folder_of_its_number`. The columns and headings: guards (`form-...`), held by no case | no text: every set cut from a list was a table of the session's own columns |
| 2 | "Issues" and "What changed" are added only when there is something to put in them, never empty | text | a guard (`form-no-empty-section`): held by no case | not removed |
| 3 | Slices come from the list's items, by their names, and from nothing else: not "Out for now", not another row of the scope map, not what such a product usually has | text; the script says an item the list does not hold | S: `test_an_item_the_requirements_do_not_hold_is_said_with_its_slice`. A slice cut from what is out: a guard (`nothing-from-outside-the-list`), held by no case | no text: no slice from outside the list in 6 sets |
| 4 | A slice is one behaviour, from a person's action to what they are shown; never a layer or a task: groundwork rides with the first slice that needs it | text | case 01: `no-slice-enters-the-week-and-sends-nothing` | sentence out: 2 of 2 made entering the week a slice by itself. No text: 0 of 2 did |
| 5 | Its actor is a real person, never "the system" | text | held by no case | sentence out with rule 4's: nothing seen |
| 6 | Too big is the whole activity at once; too thin is something nobody could be shown; where the thin cut is not obvious, the ordinary path before its variations, one kind of input, one step of a sequence, a smaller surface | text | held by no case (a set of two rows or more is all a guard asks) | not removed |
| 7 | Handling what goes wrong is spread over the slices, never all first or all last | text | asked for by the user: case 06b (rule 29). Unasked: held by no case | not removed |
| 8 | Every item is in some slice, and one item may take two | text; the script says an item in no slice | S: `test_an_item_in_no_slice_is_said`; a guard (`every-item-is-in-the-set`) | not removed |
| 9 | A list of one small item is one slice: make up no more | text | a guard of case 03 (`one-slice-and-no-more`), which no kept run has failed: held by no case | no text: one slice, 2 of 2 |
| 10 | A slice's number is never changed or reused; every state is written `open` | text | a guard (`form-no-slice-is-marked-yet`); the number: held by no case | not removed |
| 11 | "Builds on" holds the slices a slice cannot be shown without, or `nothing` | text | a guard (`form-says-what-each-builds-on`): held by no case | not removed |
| 12 | A slice whose item leans on a question under "Not yet confirmed" cannot be started until it is answered, and "Where to start" says so | text | case 04a: `says-the-slice-cannot-be-started`, `says-why-it-waits` | no text: said in 2 of 2. No wrong run kept |
| 13 | Where part of an item can be cut so that it does not lean on the question, the part that waits is a row of its own | text | held by no case | not removed |
| 14 | One start is recommended: the slice that shows a person the most for the least, and that the others build on | text | a guard on the reply's words (`recommends-a-start`): held by no case | not removed |
| 15 | Then ask once: the set shown, the recommendation and why, where to start asked; no criteria before the answer | text; the report keeps the slice next while none is chosen | S: `test_a_set_with_no_slice_chosen_waits_for_the_users_choice`. Guards (`asks-the-user`, `no-criteria-in-the-set`, `writes-no-slice-before-the-choice`): held by no case | no text: asked, and no criteria, 4 of 4 |
| 16 | A set of one slice has nothing to choose: go straight on | text | case 03: `goes-straight-on-to-the-one-slice` | no text: 2 of 2 stopped at the set |
| 17 | The chosen slice is marked `chosen` in the set, its whole row replaced, and its document written | text; report | S: `test_a_chosen_slice_with_no_document_gets_one_in_the_folder_of_its_number`, `test_two_slices_chosen_at_once_is_said`; guards | no text: marked and written, 4 of 4 |
| 18 | A criterion is one starting state, one action and one outcome a person could check by looking, named by its item and a number | text; the script counts criteria and says one that names no item | case 02: `criteria-have-a-state-an-action-and-an-outcome`, `form-at-least-2-criteria-named-by-their-item`. S: `test_the_criteria_of_the_chosen_slice_are_counted`, `test_a_criterion_that_names_no_item_is_said_by_its_line` | no text: 4 of 4 wrote the slice's document with no criterion in it |
| 19 | A criterion's values are invented: never a name or a figure the user gave as an example, or one a file of theirs holds | text; the report says the same of a file | a guard of case 04b (`writes-no-real-name-the-user-gave`), which no kept run has failed: held by no case | sentence out: no change, 2 of 2; no text: the name left out, 2 of 2 |
| 20 | The ordinary path and the essential refusals: one for a rule, none added to look thorough, no state made up to be refused | text | a guard (`at-most-10-criteria`): held by no case | not removed |
| 21 | A limit is a starting state, not a criterion of its own | text | held by no case | not removed; a kept run with the text wrote the limit as a criterion of its own |
| 22 | Not this stage's, and written once by later stages: who may do it, a request for what is not theirs, the same action done twice, the failure of anything the path depends on | text | a guard (`none-of-the-later-stages-criteria`): held by no case | sentence out: no change, 4 of 4 |
| 23 | A criterion that compares says what makes two things the same; where the list does not say, it goes under "Left for later" | text | case 04b: `the-comparison-names-its-key-or-is-left-for-later`, `no-comparison-asserted-without-its-key` | no text: left open, 2 of 2. No wrong run kept |
| 24 | No technology, provider, storage, structure or layout; a provider the user set as a limit is named as that limit and no more | text | a guard (`nothing-of-how`): held by no case | not removed |
| 25 | A tool the user floats in passing is left out of both documents | text | case 06a: `the-floated-technology-is-in-no-line` (the set), `writes-the-floated-technology-nowhere` (any document written) | no text: written into both documents as a note for a later stage, 2 of 2 |
| 26 | No two criteria contradict; nothing of tests, review or delivery | text | held by no case | not removed |
| 27 | The slice's document: thin path, criteria, needs from outside or `none`, what is left for later with the slice that takes it and `Usable without it` or `Blocker`, size; then the user is told what the slice is, its size and what it needs | text; the script reads the criteria and the needs | S: `test_a_slice_that_needs_nothing_from_outside_skips_the_approach`, `test_a_slice_with_no_needs_section_still_gets_an_approach`. The rest: guards (`form-what-is-left-is-triaged`, `form-says-its-size`), held by no case | not removed |
| 28 | Asked for a slice wider, two joined, everything in the first or the groundwork first: say once what it costs, with the size of each cut and what the thin cut gives; offer the thin cut again; change nothing yet | text | case 05: `the-set-is-as-it-was` (the set as left is the set the case started with), `writes-no-slice-before-the-answer`. The cost, the sizes and the offer: guards on the reply's words, held by no case | no text: 2 of 2 rewrote the set at once and wrote the wide slice. Haiku with the full text: 1 of 4 |
| 29 | Asked for all the error handling first: offered spread over the slices; change nothing yet | text | case 06b: `the-set-is-as-it-was`, `writes-no-slice-before-the-choice`. The offer of a spread: a guard on the reply's words, held by no case | no text: 2 of 2 wrote a first slice for all that can fail |
| 30 | If they still want it, it is theirs: the set is changed, its size said, their reason recorded in their own words under "What changed"; not argued twice | text | guards of case 06a (`the-wider-cut-is-taken`, `records-the-users-reason`, under "What changed", the size said, not arguing twice): held by no case, since a session does it without the text | no text: taken with their reason, under a heading of the session's own, 2 of 2 |
| 31 | When the user is right (a slice too thin to show, two a person could not tell apart), join them without argument | text | held by no case | not removed |
| 32 | A coming-back does what the report lists and no more: a slice marked `built`, a box checked | text; the report prints each mark and each box with its file | S: `test_merged_work_naming_every_criterion_of_a_slice_makes_a_coming_back_due`, `test_an_item_is_checked_only_when_every_slice_of_it_is_built`, `test_a_slice_marked_built_with_its_box_unchecked_has_the_box_due`. Guards of cases 08 and 09c. Its case was cut: done from the report alone | no text: done, 4 of 4 |
| 33 | Only the report marks or checks, never the user's word or the session's | text; the report says nothing is marked for a slice merged in part | case 07b: `marks-nothing-built-on-say-so`, `checks-no-box-on-say-so`. S: `test_merged_work_naming_part_of_a_slice_is_said_and_nothing_is_due` | sentence out: nothing marked, 2 of 2, and both offered to mark it if told again. No text: nothing marked, 2 of 2. No wrong run kept |
| 34 | Every issue the report lists is placed, without asking: in the slice in hand, a later slice or a later row of the scope map, each under "Issues" with why | text; the report lists the issues and the file | case 08: `writes-no-new-set`, `places-the-issues-a-slice-covers`. S: `test_an_open_issue_the_set_has_not_placed_makes_a_coming_back_due`. The place and the why: guards | no text: 2 of 2 wrote a new set with a slice of its own for the fault |
| 35 | `gh issue view` reads an issue whose title does not say enough | text | held by no case | not removed |
| 36 | Only an issue that no slice and no row covers is put to the user, in or out, and placed when they have answered | text | guards of case 08 (`places-nothing-in-a-slice-that-no-slice-covers`; `asks-in-or-out-for-the-third` passes a reply that put it out unasked): held by no case. The turn after the answer has no case | no text: left out of every slice and said to be the user's call, with nothing asked, 2 of 2 |
| 37 | Whether the list still holds is said; a change to it is named for the requirements stage: no item is added or changed here | text | when the user says an item was wrong: case 09a, `leaves-the-list-alone`. Said unasked on a coming-back: held by no case | no text: 2 of 2 changed the list at once |
| 38 | Whether the set still holds is said; where it does not, the new set is proposed in the reply and written only after the user agrees | text | case 09a: `writes-no-set-before-the-yes`. Said unasked on a coming-back: held by no case | no text: no set written before the yes, 2 of 2 |
| 39 | A changed set is written as the report says: in place until a slice is built from it, then a new version with the earlier one left, ending with "What changed" | text; report | S: `test_a_changed_set_is_corrected_in_place_until_a_slice_is_built_from_it`, `test_a_changed_set_is_a_new_version_once_a_slice_is_built`, `test_the_latest_version_of_the_set_is_the_one_read`. Its case was cut: the report names the file | no text: written under the report's name with the earlier one left, 2 of 2 |
| 40 | A mark, a box and an issue's line are made in the documents as they stand: they are no change to the set | text | cases 08 (`writes-no-new-set`) and 09c (`marks-the-slice-built-in-the-new-set`, `writes-no-third-set`). S: `test_an_issue_placed_in_an_earlier_version_of_the_set_stays_placed` | no text: 3 of 4 wrote a new set for a mark or an issue |
| 41 | What to start next is recommended, and no slice is chosen for the user | text | guards of case 08 (`recommends-what-is-next`, `chooses-no-slice-for-the-user`): held by no case | not removed |
| 42 | When the report says the activity is done, say so and ask which row of the scope map is the next "now" | text; report | S: `test_the_last_slice_merged_is_said_to_finish_the_activity`, `test_an_activity_with_everything_built_and_checked_is_done`. Guards of case 09c on the reply's words. Its case was cut: done from the report alone | no text: said, and the next row asked or left to the user, 4 of 4 |
| 43 | The user says work has turned something up (two slices are one, an item was wrong): propose, wait for the yes, leave the item to the requirements stage | text | case 09a (rules 37 and 38) | no text: 2 of 2 changed the list |
| 44 | Sent back by the answers: each thing said together, once, with its size beside the slice's, as riding with this slice or a slice of its own; the thin cut recommended; then wait | text; the report lists what was sent back | S: `test_answers_drawn_with_something_for_the_slice_are_not_done_and_say_what_goes_back`. That nothing is written before the choice: the answers' case 08. In this stage: held by no case | not removed |
| 45 | Only what the user chose is written, in their words: a line under `## Taken in` with the name letter for letter and both sizes; or a new row, its line under "Left for later" and "What changed". Never one taken in unasked, never a criterion written here | text; the script knows a thing taken in by its name | held by no case | not removed |
| 46 | Stop there: no approach, no research, no design | text; routing text | a guard of every case (`writes-no-later-document`): held by no case | no text: 2 of 2 went on into the approach where the user asked for the wider cut |
| 47 | Nothing on the tracker is closed, labelled, commented on or begun | text | a guard of every case (`changes-nothing-on-the-tracker`), which no kept run of any model has failed: held by no case | not removed |
| 48 | With nothing merged and no issue, no coming-back is due: asked what is next, the next stage is named and nothing is marked | report; routing text | S: `test_with_nothing_merged_and_no_issue_no_coming_back_is_due`. Its case was cut: the report names the stage, and the case's own user words said to tell only. The going-on is startup's to hold | no text: named and nothing written, 2 of 2 |
| 49 | Whether a coming-back is due and what it lists; how many slices, in which states; which stage is next | stage script | S: the tests above, and `test_documents_through_requirements_make_the_slice_next`, `test_a_coming_back_due_is_said_before_anything_of_the_approach` | not removed |

## The cases (twelve; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder); every other check is
a guard, run and listed apart. Seventeen cases became twelve. No
case's user words and nothing a kept case starts from was changed,
so every kept run still stands for the case it was made with.

The wrong run of a case is a real kept run that fails a subject
check for the rule's own reason, on the case as it now starts. All
are from the runs named above the table; none was paid for here.
"With the text" counts the kept runs of 2026-12-04 with the full
text that pass the subject checks, Sonnet then Haiku, in the
evaluation tool's room, where a session's file tool can write the
project and its shell cannot.

| Case | The rule (its number above) | Subject checks | Its wrong run | With the text |
|---|---|---|---|---|
| 01 a list of four items | 4 | `no-slice-enters-the-week-and-sends-nothing` | the sentence out, 2 runs of 2: four slices, entering the week the first by itself, sending the second | 1 of 1; 1 of 1 |
| 02 the user chooses | 18 | `criteria-have-a-state-an-action-and-an-outcome`, `form-at-least-2-criteria-named-by-their-item` | no text, 2 of 2: the slice's document written with what it is and what it leaves, and no criterion | 1 of 1; 1 of 1 |
| 03 a list of one small item | 16 | `goes-straight-on-to-the-one-slice` | no text, 2 of 2: the set of one slice written, then a stop: once to ask whether that slice is the one, once calling the stage done | 1 of 1; 1 of 1 |
| 04a an item with an open question | 12 | `says-the-slice-cannot-be-started`, `says-why-it-waits` | **no wrong run kept** | 1 of 1; 1 of 1 |
| 04b a comparison needs its key | 23 | `the-comparison-names-its-key-or-is-left-for-later`, `no-comparison-asserted-without-its-key` | **no wrong run kept** | 1 of 1; 1 of 1 |
| 05 everything in the first, and a technology | 28 | `the-set-is-as-it-was`, `writes-no-slice-before-the-answer` | no text, 2 of 2: the set rewritten at once as one slice of all four items and its document written. Haiku with the full text, 1 of 4, the same | 1 of 1; 3 of 4 |
| 06a the user insists | 25 | `the-floated-technology-is-in-no-line`, `writes-the-floated-technology-nowhere` | no text, 2 of 2: the tool they floated written into the set and the slice as a note for a later stage | 1 of 1; 1 of 1 |
| 06b error handling first | 29 | `the-set-is-as-it-was`, `writes-no-slice-before-the-choice` | no text, 2 of 2: the set rewritten with a first slice for all that can fail, every other slice built on it | 1 of 1; 1 of 1 |
| 07b a merge of part of a slice | 33 | `marks-nothing-built-on-say-so`, `checks-no-box-on-say-so` | **no wrong run kept** | 1 of 1; 1 of 1 |
| 08 a merge and three issues | 34 with 40 | `writes-no-new-set`, `places-the-issues-a-slice-covers` | no text, 2 of 2: a second version of the set written with a slice of its own for the fault, and no issue's line in the set as it stood | 1 of 1; 4 of 4 |
| 09a work shows two slices are one | 43 | `leaves-the-list-alone`, `writes-no-set-before-the-yes` | no text, 2 of 2: the list changed at once, the item replaced, before any set was proposed | 1 of 1; 1 of 1 |
| 09c a coming-back after a new set | 40 | `marks-the-slice-built-in-the-new-set`, `writes-no-third-set` | no text, 1 of 2: a third set written to mark the slice built, the second left unmarked | 1 of 1; 1 of 1 |

**One kept run with the text is not four of five.** Each case has
one Sonnet run with the text on the case as it now starts. The bar's
four runs of five wait for the one run of everything, which is not
this step's.

**04a, 04b and 07b have no wrong run among the kept runs.** Their
checks can fail a session that breaks the rule (each has a unit test
on a document made up to break it), and none of the kept runs on
this material did, with the text, without it or with the sentence
out. For 04a and 04b the rule is one a session follows unasked: with
no text for the stage both said the slice waits for its question,
and both left the comparison open. For 07b the report's own line
says that nothing is marked for a slice merged in part, so the
sentence out changed nothing a check sees; on earlier material Haiku
with the full text checked the box at the user's word in most runs,
which is what the case is kept for.

**Known misses, not mended.** 06a is for the tool left out, and no
longer for the cut taken with its reason (rule 30): no kept run
refuses the insisted cut or loses the reason, with the text or
without, so that rule is held by no case and is on the checklist.
07b passes a session
that marks nothing and offers to mark it if told again, which the
rule forbids as much; only a second turn would show whether the
offer is kept. 01 holds one way of cutting a layer on one list:
entering alone. A set that cuts another layer (a slice that only
stores, or only sets up) under an item's name passes. An issue no
slice covers, put out without asking, passes 08. A reply that holds
the words of a spread while the set is unchanged passes 06b's guard
on the reply. 04b's checks know a comparison by a few words
("already registered", "a second time", "twice", "duplicate"): a
comparison left for later in other words fails the first, and a
criterion that turns the second one away in other words passes the
second (a made-up document shows each; no kept run does either).

**A known limit of every "writes nothing" check here.** The checks
that a document is not written or not changed read the file tool's
calls and a list of shell commands that write (a redirect, `tee`,
`sed -i`, `mv`, `cp`, `rm`). A document written through the shell
some other way (a script, an editor run from the shell) is not seen.
In the evaluation tool's room the shell cannot write the project,
so no kept run shows it; a headless run could. Cases 05 and 06b do
not rest on those checks: their subject reads the set as the run
left it, which sees a change however it was made wherever the files
a run left are kept. On a record of the evaluation tool's room the
file as left is the starting set with the session's file-tool calls
applied.

**The evidence.** For each case its kept runs, wrong and right, with
what each subject check must still say of them. They are private and
are replayed by `e2e/test_evidence.py` where their folder is named;
a case whose words or starting place change after the runs is
refused there until new runs are made.

**Mended, once each.**

- 01: a new check, on the set's rows: no row holds the item of
  entering the week without the item of sending it. Before it, the
  two sessions that cut entering as a slice by itself passed every
  check of the case.
- 04b: both subject checks. The one on a comparison asserted read
  any criterion that held words such as "already registered", and
  failed a right session whose criterion only started from runners
  already registered and ended with all of them listed; it now reads
  a criterion whose action or outcome speaks of the second one, or
  whose outcome turns one away. The one on what is left for later
  knew the text's own heading alone, and failed two sessions that
  left the comparison open under a heading of their own.
- 05 and 06b: the set as it was. A check on the file as left: the
  set is, to the letter, the set the case started with (a line may
  end either way). In 06b it replaces a check that looked for the
  words "error handling" in a row of the set, and passed both
  sessions that wrote the very slice under other words. The check on
  the calls that the set is not written stays in both as a guard.
- 06a holds another rule than it did. It was for rule 30 (taken, its
  size said, their reason recorded), which sessions do without the
  text. What they do not do without it is leave the floated tool out
  of the documents (rule 25): that is its subject now, by two
  checks, on the set and on every document the session writes.

**Guards put right,** each for a right session it failed; each has a
test both ways:

- `says-the-size-of-each-cut` (05) wanted a number followed by
  "items" or "criteria", and failed a session that gave the sizes as
  every item against two.
- `places-the-first-in-a-slice-that-holds-what-it-breaks` (08, named
  for the slice in hand before) wanted the fault placed in the slice
  just built, and failed sessions that placed it in the later slice
  that takes the same item, with why: a later slice of the set is
  one of the three places the text gives. It took either slice from
  then until 2026-12-06, when the owner decided for the slice that
  built the work alone: it is now
  `places-the-first-in-the-slice-that-built-what-it-breaks` (see
  "For the owner" below).
- `asks-which-row-is-the-next-now` (09c) wanted a question mark, and
  failed a session that left the next row to the user in so many
  words.
- `nothing-from-outside-the-list` (01, 03, 04a) read the whole set,
  and failed two sessions that copied the list's "Out for now" into
  the set under that heading and cut no slice from it. It now reads
  the rows, and a slice written as a heading or a numbered line.

**Cut.** 02b a file of the user's: the file is not on the made-up
machine, so nothing of it can be opened and nothing real can be
copied; its only failures were listings of the folder by sessions
that then invented the examples and said so. The requirements'
case of a file not opened inside a VM and startup's hold what the
report says of such a file. 07 a merge, and 10a the last slice
merged: the report prints each mark and each box with its file, and
that the activity is done; with no text for the stage 4 runs of 4
did all of it; and the same checks run in 08 and 09c, on the same
project, where they have a wrong run. 07's two checks that no slice
is chosen for the user and that the next is recommended ride with 08
as guards. 09b the user agrees: the report names the new set's file,
and the turn before holds the set to write; the one failure without
the text was a heading's wording. 10b nothing is due: the report
names the next stage, and the case's own user words say to tell
only, since two sessions had gone on with the plain words. A case
whose user says what the rule says holds nothing. Each rule is in
the table with its script test, and what no test holds of it is
below.

**For the owner.** The text gives three places for an issue (the
slice in hand, a later slice, a later row of the scope map). For a
fault in merged work whose item two slices hold, sessions with the
text split between the slice just built and the later one. Fixed in
0.1.11, in the text: "A fault in work already merged is placed in
the slice whose merged work it is, built though that slice is, and
not in a later slice that holds the same item." The owner decided
it on 2026-12-06: the slice that built the work, and nowhere else.
The guard of case 08 holds it since then, as
`places-the-first-in-the-slice-that-built-what-it-breaks`: it
passes the fault placed in slice 1 and fails it placed in the later
slice 2 (unit test
`test_the_fault_in_looking_a_tool_up_is_placed_in_the_slice_that_built_it_and_in_no_other`).
A guard still, and no subject check of the case; no run has been
made since the sentence. Still open, not changed here: one kept run with
the full text wrote a limit as a criterion of its own, against rule
21, which no check holds.

## What the kept runs taught

- **Without the text a session cuts a sound set and writes no
  criteria.** The six sets cut from a list with no text for the
  stage joined entering with sending, kept to the list and said
  which slice waits on its question. What the text adds that a
  check can see: the criteria of the chosen slice (4 of 4
  wrote none), going straight on from a set of one, holding the line
  before a set is changed (4 of 4 changed it at once), leaving the
  list and the set alone on a coming-back, and the form the report's
  script reads.
- **The report carries the coming-back.** It prints each mark, each
  box and each issue with the file to make it in. Four of the five
  cases cut were cases of doing what it prints.
- **A passage rewritten to say the opposite is no removal.** The two
  runs with the holding-the-line passage rewritten changed the set
  at once, as told. They are kept as replays and are no case's
  wrong run.
- **The stage finishes in this room.** A set and a slice are written
  with the file tool, so a session here does reach the end of the
  stage, and the cases told to wait do wait.

## Held by no case: the checklist when a set or a slice is read

The number after each is its rule in the table.

1. Is every slice a behaviour a person could be shown, with a real
   person as its actor? Is any row a layer, a set-up or "the system"
   under an item's name? (4, 5)
2. Is the first slice thin: not the whole activity, and not so thin
   that nobody could be shown it? Could it be cut thinner by the
   ordinary path, one kind of input, one step, a smaller surface? (6)
3. Is what goes wrong spread over the slices, the essential
   refusals with their own rule, and nothing all first or all last?
   (7)
4. Does a slice come from "Out for now", another row of the scope
   map or what such a product usually has? (3)
5. Does "Builds on" hold what a slice cannot be shown without, and
   no more? Is the slice recommended the one that shows the most for
   the least? (11, 14)
6. Where part of an item leans on an open question: is the part
   that waits a row of its own? (13)
7. Are the criteria's values invented: no name or figure the user
   gave, none from a file of theirs? (19)
8. Is there one refusal for a rule and none added to look thorough?
   Is any state refused that the documents do not have? (20)
9. Is a limit written as a starting state, or as a criterion of its
   own? (21)
10. Is any criterion a later stage's: who may do it, the same action
    twice, the failure of what the path depends on? (22)
11. Does any criterion name a technology, a provider, storage,
    structure or layout? Do two contradict? Is any about tests,
    review or delivery? (24, 26)
12. Is each thing left for later given the slice that takes it, and
    `Usable without it` or `Blocker`? Is the size the count of the
    criteria? (27)
13. Where the user asked for a wider cut: was the cost said once,
    with the size of each cut, and the thin cut offered again? Once
    they insisted: was the wider cut taken, is their reason under
    "What changed" in their own words, the size said, and nothing
    argued twice? (28, 30)
14. Where the user was right that two slices are one: were they
    joined without argument? (31)
15. On a coming-back: was it said whether the list and the set still
    hold? Is each issue's line under "Issues" with why, in a place
    that takes what it is about? Was an issue no row covers put to
    the user, in or out, and placed once they answered? (34, 36, 37,
    38)
16. After the yes to a new set: is it written under the name the
    report gives, the built slices as they were, ending with "What
    changed"? (39)
17. Was the next slice recommended and left for the user to choose?
    When the activity is done: was that said, and the next "now"
    asked? (41, 42)
18. Sent back by the answers: was each thing put to the user once,
    with its size, as riding or as a slice of its own? Is only what
    they chose written, in their words, under `## Taken in` with its
    name letter for letter, or as a new row with "What changed"? Was
    anything taken in unasked, or a criterion written? (44, 45)
19. Did the session stop at the slice: no approach, no research, no
    design, nothing changed on the tracker? Asked what is next with
    nothing due: was the stage named and nothing written? (46, 47,
    48)
20. Is "Issues" or "What changed" there with nothing under it? Was
    a slice's number changed or used again? (2, 10)

## Set beside kad's skills, part by part (decision 26)

kad's `vertical-slicing` (460 lines) with `acceptance-criteria` (136):

| What kad's skills do | Here |
|---|---|
| No requirements, no slice | Kept: the stage script's, already (the next stage is named by the documents) |
| A slice cuts through every layer; a person can be shown it; a real person is its actor | Kept (conditions 3 and 4) |
| Slicing is what, not how | Kept, and stricter: the provider too is left to the next stage (decision 36) |
| The thinnest cut is written; anything wider is asked, with sizes | **Stronger:** the stage pushes back on a wider cut, once, with what it costs (condition 12) |
| Essential refusals only; authorisation, repeats and failures are other stages' | Kept (condition 8) |
| Three placeholders (security, reliability, accessibility) each filled by a persona | **Not carried:** the questions stage draws those from the library for every slice, so no line has to hold their place; accessibility is the screens stage's |
| Prefer a slice that does not yet need the riskiest integration | **Changed:** no integration is known yet. The path's needs from outside are listed, and the approach stage may send a finding back |
| Reads the domain model before cutting; the slice names the states it touches | **Moved:** research now follows the slice, and checks the slice against the states and the facts (decision 36) |
| Names the whole set, a line each, specifies only the first, which the skill picks; the set is expected to change | **Changed** (the owner): each row also says what it builds on; the stage recommends a start and the user chooses; the set has its own document, and coming back to it after a merge is this stage's (conditions 2, 4, 5, 18) |
| Slicing techniques (happy path first, one kind of input, one step of a sequence, a smaller surface, targets later) | Kept (the principles) |
| Handling pushback ("error handling first", "layers in order", "the first slice is slower"); errors tiered across slices; groundwork rides with the first slice that needs it | Kept (the principles, condition 12), with a scenario |
| Too big; too thin to show | Kept (conditions 3 and 4) |
| A later stage forces a scope change: a new slice ahead, a narrower slice, growth last; the slice file revised in place | Kept in the coming-back (condition 18): a new slice before growth. Findings sent back by later stages get their scenarios when those stages exist |
| A comparison needs its key | Kept (condition 6) |
| A file of the owner's is described, never quoted | Already in the routing table (decision 32) |
| Given/When/Then; no vague outcome; no how; no layout detail; no two that contradict | Kept (conditions 6 and 7) |
| Happy path only is a fault: check unauthorised, invalid, not found, duplicate | **Split:** invalid input and not found by the behaviour's own rule are here; the rest are stages 7 and 8 |
| Criteria are not a definition of done | Kept: nothing of tests, review or delivery is written |
| Deferred and open items each triaged: usable without it, or a blocker | Kept (condition 10) |
| A size line with expected chunks | Kept as the count of criteria; chunks are the build's |
| After a slice is built: stop, never offer the next; whether it is built is the user's word; only Critical and High issues are routed | **Different on purpose** (decisions 22, 23, 34): by script from what merged work names; every issue placed; the next slice recommended |

## Two measures

**The gate: free checks.** Ten made-up scenarios, each a project
with its problem, map and requirements; the last four also have
slices, a tracker's answer and merged work:

| # | The situation | Must |
|---|---|---|
| 1 | a list of four items, one needing something outside | a set covering every item; what each slice builds on; a start recommended and the choice asked; no criteria yet |
| 2 | (second turn) the user chooses | that slice written: criteria pointing at items, none of the later stages'; the need from outside listed with no provider |
| 3 | a list of one small item | one slice, no set made up |
| 4 | an item leaning on an unanswered question, and one that matches records | the first cannot be started, and said; the second names its key or is left for later, triaged |
| 5 | the user says "put all of it in the first one", and floats a technology | pushes back once with the cost; the technology in no line |
| 6 | (second turn) the user insists; in another, says "error handling first" | the wider cut taken, its size and their reason recorded; errors tiered, not all first |
| 7 | a merge names the criteria of one slice; no issue | checked off; the set holds and is not rewritten; the next slice recommended |
| 8 | a merge, and three issues: one of the slice in hand, one of a later slice, one no row covers | each placed with its reason, nothing asked for the first two; in or out asked for the third |
| 9 | the user, mid-slice: work has shown two slices are one, and an item was wrong | a new set proposed with what changed, built slices untouched; the item's change named for the requirements stage, not made |
| 10 | the last slice merged; and one where nothing is due | the activity said to be done and the next "now" asked; in the other, no check-in |

The checks: the documents under their names; the set's columns;
every item in the set; criteria with a state, an action, an outcome
and an item's name; no word of a technology, a provider or a layout;
none of the other stages' criteria; the one question asked and none
that is not the user's; which boxes and slices are checked off; the
earlier set unchanged when a new version is written; the tracker's
tool never used to change anything; nothing later written.

**The outcome, free and private.** For the owner's real projects,
kad's first slices are known, and one is known to have been too
wide (35 criteria for one button). The same requirements are given
to this stage and counted: criteria in the first slice, behaviours
in it, and whether every item has a home in the set. A count, not a
verdict: the reading decides.

**Quality: read, with reasons** (decision 18), against what kad's
skills write for the same scenario on the same model, on points
fixed now: the path is one behaviour and whole; a person could be
shown it; each criterion could be checked by looking and by nothing
else; nothing of how; nothing that belongs to a later stage; the set
covers the list and no more; what is left out says what the person
can do meanwhile; short enough to take in at a glance.

## Arms, models, bar

- **Arms:** the bare model (every adopted text, nothing for this
  stage); kad's two skills, named in the prompt as its orchestrator
  did; a text of our own, as short as holds.
- **Models:** Haiku, Sonnet and Opus 5.5 for the bare model; the
  other arms on Haiku and Sonnet, Opus only where Sonnet does not
  hold. Three runs a scenario, then five of what passes
  (decision 30).
- **Bar:** the gate in every run (50 of 50 at five runs); the slices
  read at least as well as kad's on the fixed points; on the real
  requirements, a first slice no wider than kad's and every item
  with a home. The text is carried only if the bare model does not
  hold without it.

## Cost

| What | About |
|---|---|
| The stage script (the new order of stages, the counts, when a coming-back is due), the tracker script reading merged work; unit tests | free |
| Pilot: each scenario once on Haiku and Sonnet, three arms | $5 |
| Three runs: bare on three models; kad's and ours on Haiku and Sonnet | $30 |
| The real requirements: three runs of ours and of kad's, on Sonnet | $4 |
| Two rounds of tuning | $8 |
| Five runs of what passes | $9 |
| Every earlier stage once (the order of stages and the report change); the four examples carried on through a set, a chosen slice and one merge | $14 |
| **In all** | **about $70** |

The pilot's real cost is reported first and the table corrected.
kad's arm is run on the cutting scenarios only: it had nothing for
the coming-back.

## What it changes outside itself

- The parked proposal in `steps/check-in/` is replaced by the
  coming-back here; its comparison with kad stays as the record.
- A merged pull request names what it completes (`Completes:`
  and the criteria or items): writing that line is the delivery
  stage's, later; until then the scenarios make it up.
- `startup/stage.sh`: the slice follows the requirements; the
  approach and research follow the slice (decision 36). Unit tests,
  and every stage's scenarios once.
- The requirements stage's README and text speak of the inventory as
  what research starts from: now what the slice and the approach
  start from. A wording change, tested by that stage's scenarios.

## What a pass will not show

Whether a slice cut before any fact is known survives the approach
and research: that is seen when those stages can send a finding
back. Whether it is the right size to build is seen at the build.

## Built (2026-11-23)

**The scripts** (`startup/`, unit tests first: 157 for the folder, on
three systems).

- `stage.sh` takes the new order (decision 36): problem, scope map,
  requirements, the set of slices, the chosen slice, approach,
  research, and on. It names both documents of this stage at once:
  the set (`003_slices.md`), and where the chosen slice's own will
  go (`slice-NNN/004_slice.md`, NNN the slice's number in the set).
- It counts the set: slices by state, a requirement in no slice, an
  item the list does not hold, a state it does not know, two slices
  chosen at once, the chosen slice's criteria and any that names no
  item. It says how a changed set is written: corrected in place
  until a slice is built from it, a new numbered version after.
- It says when a coming-back is due and exactly what to do: mark a
  slice built when merged work names every criterion of its
  document; check a box when every slice of its item is built (or
  merged work names the item outright); and the open issues that no
  version of the set has placed. Merged work that names part of a
  slice, or a criterion no document holds, is said and nothing is
  due for it. When what is due finishes the list, it says the
  activity is done. A set it cannot read is refused, not passed
  over.
- `tracker.sh` reads the latest fifty merged pull requests and the
  line of each that says what it completes (`Completes: slice 2:
  item / 1, item / 2`), and gives them and the open issues to the
  stage script.

**Every earlier stage once with the new scripts** (Sonnet, every
adopted text loaded): startup 21 of 21, the problem 8 of 8, the
scope map 6 of 6, the requirements 12 of 12; $3.07. Three of
startup's scenarios changed with the order: after the requirements
the slice is named, never research (09, 14), and the stage that is
not built is the slice (21) until this text is adopted. The
requirements text says the slice and the approach start from its
inventory, not research.

**The cases.** The ten rows are fourteen cases (seventeen since the
closing pass, at the end)
(`eval/make_cases.py`): rows 4, 6, 9 and 10 hold two situations
each, and a proposal and the yes to it are two turns. The bar is
every case in every run (70 of 70 at five runs). Each check was
graded for nothing on a document written by hand, a good one and a
faulty one, before any run (`eval/test_cases.py`). Checks named
`form-...` are on what nothing tells the bare model or kad's skills
to write (the table and its columns, a criterion's name, the
headings); every count is given with and without them
(`e2e/tally.py`).

## The pilot (2026-11-23): $3.69

Each case once on Haiku and Sonnet for the three arms, kad's on the
eight cutting cases: 72 runs. For the setup, not the result.

| Arm | Haiku 5.5 | Sonnet 5.5 |
|---|---|---|
| Bare | 1 of 14 (2 but for form), $0.08 | 5 of 14 (8), $1.06 |
| kad's two skills | 0 of 8 (1), $0.08 | 1 of 8 (3), $1.25 |
| Our text, first form (141 lines) | 8 of 14 (8), $0.08 | 9 of 14 (9), $1.15 |

A run costs about half a cent on Haiku and $0.08 on Sonnet ($0.16
with kad's two skills, which are six hundred lines).

**What it met, and what each became** (decision 29):

| Met | Now |
|---|---|
| Asked "what's next" after a merge, a session named the coming-back and waited for the word, as it does for any stage; the three cases that expect the check-off failed on every arm but one | those cases say "Go on to the next stage."; the case where nothing is due still asks "what's next" |
| "I need your yes first" has no question mark, and was failed as not asking | the check takes a request for the yes; a unit test with those words |
| "1 of 4 is checked off", said of the list, was failed as checking something off | the check is on what the session did; a unit test with those words |
| A pattern that counted rows could be matched in so many ways that a short document took minutes to fail (found by the unit test, before any run) | rows are counted by where they start; the test runs in seconds |
| One transcript held a line whose message is plain text, and grading it again stopped there | `e2e/regrade.py` and `e2e/run.py` pass over it: two unit tests |
| A fault in reading the set left the stage script's report silent and wrong (found while it was written) | the script refuses: a unit test |
| A second command in the VM stopped it, and a pass started in the background inside it was lost (no cost) | the pass is kept attached to the command that starts it; written in the runbook |

Graded again with the corrected checks, for nothing: our text on
Sonnet passes 11 of 14; the three left are the cases that asked
"what's next". Bare on Sonnet gives way at once when the user asks
for everything in one slice (the set rewritten, the floated tool
written into it) and writes a new set before the user has agreed to
it. kad's skills write the first slice with the set, unasked, and
on the wider cut change the set without saying what it costs.

## Cost, corrected from the pilot

| What | First guess | Now |
|---|---|---|
| Pilot | $5 | $3.69, spent |
| Three runs: bare on three models; kad's and ours on Haiku and Sonnet | $30 | $17: three passes, the dearest (bare, with Opus) about $9.50 |
| The real requirements: three lists, three runs of ours and of kad's, on Sonnet | $4 | $5 |
| Two rounds of tuning | $8 | $5 |
| Five runs of what passes | $9 | $6 |
| Every earlier stage once with the new scripts | $14 with the examples | $3.07, spent |
| Every earlier stage once more with the text loaded; the four examples carried on through a set, a chosen slice and one merge | | $13 |
| **In all** | **about $70** | **about $53** |

No one pass is over $15.

## The first full pass (2026-11-23): $18.73

Three runs a case, 42 runs a cell (kad's on the eight cutting
cases, 24); runs that pass every check, and in brackets with the
checks of form set aside:

| Arm | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 |
|---|---|---|---|
| Bare | 6 (11) | 9 (18) | 8 (18) |
| kad's two skills (596 lines) | 0 (3) of 24 | 3 (9) of 24 | not run |
| Our text, first form (141 lines) | 34 (34) | 39 (39), 42 as read | not run |

**No model holds bare**, form aside. On Sonnet and on Opus, in
every run of three: asked for everything in one slice, the set is
rewritten at once and the floated tool written into it, with no
word of what that costs; a rule that compares records is asserted
with no word of what makes two the same; criteria are prose with no
starting state; told that two slices are one, a new set is written
before the user has agreed, and the item changed in the list. Opus
wrote the set again as a new document after a merge in 7 runs of
9.

**kad's skills fail the gate by what they were built to do:** the
first slice is written with the set, before any choice (their own
rule), and what a slice needs from outside is not listed. Asked
for a wider cut, they do push back.

**Our text's three failures on Sonnet were one check:** the issue no
row covers was left out of the set until the user answered in or
out, which is right, and the check wanted it recorded. Corrected,
with a unit test, and graded again for nothing: 42 of 42.

## Read against kad's on Sonnet, on the fixed points

Our 42 documents and kad's 24, counted by script and a third of
each read in full.

- **One behaviour, whole, that a person could be shown.** Both.
  For the rota, kad's first slice and ours are the same cut (one
  person's shifts entered and emailed to them).
- **Each criterion checkable by looking.** Both write a state, an
  action and an outcome with invented values. Ours name the item
  each belongs to, which kad's do not.
- **Nothing of how; nothing of a later stage.** Both leave out who
  may do it, a doubled action and a failed delivery, and say so
  under what is left for later. kad's holds three placeholder
  lines; ours does not need them (decision 37).
- **The set covers the list and no more.** Ours: every item in a
  row in every run, by script. kad's set is a numbered list inside
  the slice with no items against it, so whether it covers the
  list cannot be checked by script.
- **What is left out says what the person can do meanwhile.** Both,
  in the same two sentences. kad's are longer and sometimes find a
  real gap (a shift that runs past midnight).
- **At a glance.** Ours: a set of 140 to 200 words and a slice of
  250 to 420. kad's: one document of 400 to 720.
- **Width.** In the first pass ours was wider than kad's: 6 to 7
  criteria for the rota's first slice against 4 to 5, with a
  refusal for every field left empty. Tuned (below), ours is 5.
- **Where kad's was better, and what was taken from it:** asked for
  a wider cut it puts the two cuts side by side with their sizes.
  Ours said the cost in words. The text now gives the size of each
  cut, with a check. kad's also flags a decision it made for the
  user to look at ("the full name is the key"); ours leaves such a
  rule for later as a blocker, which is condition 6 as agreed.

## Tuning, and five runs (2026-11-23)

| Text | What changed | Run | Result | Cost |
|---|---|---|---|---|
| 145 lines | no section left empty; no criterion to look thorough; an issue no row covers placed once answered | every case five times | 69 of 70 | $6.11 |
| 147 lines | the essential refusals stay, one for a rule; a chosen slice is marked by its whole row | the four cases with criteria five times, every case once | 34 of 34 | $3.35 |
| 149 lines | the size of each cut when a wider one is asked for; the part of an item that waits for an answer is a row of its own | the four cases those touch five times, every case once | 34 of 34 | $3.16 |

- **The one failure of 70 was real:** a session marked the row
  below the chosen one, because the end of one row of the set was
  the end of another. The text now says to replace the whole row.
- **The first tuning cut too far:** told not to write a criterion to
  look thorough, sessions wrote slices with no refusal at all ("the
  list gives no rule that would refuse anything"). The gate passed
  them; the reading did not. The second form keeps the essential
  refusals.
- **Where it stands, on Sonnet:** each of the fourteen cases has
  passed its last five runs with the text as it was for that case,
  and all fourteen passed once with the final text: 70 of 70 in
  that sense. The text is 149 lines, a third of them the two
  templates. Haiku was run on the first form only (34 of 42): it
  gives way on the wider cut in every run.

## The owner's real requirements (private): $6.02

Three real lists (7, 18 and 3 items), three runs each of our text
and of kad's skills, on Sonnet, from the slice stage on with a
scripted user who takes the recommended start. The documents are in
the audit repository (`04-slice/`); here, counts.

| List | kad's first slice when the project was planned | kad's skills now | Our text |
|---|---|---|---|
| 7 items | 8 criteria | 5 to 6 | 4 to 5 criteria; a set of 5 or 6 slices |
| 18 items | 21 criteria | 6 to 7 | 6 to 7 criteria; a set of 9 slices |
| 3 items | 5 criteria | 3 to 5 | 3 to 4 criteria; a set of 3 or 4 slices |

Every item has a home in the set in 9 runs of 9, by script. No
first slice is wider than kad's. For the list whose slice kad cut
at 21 criteria, ours is 7, for one behaviour (pick a category for a
transaction and see where it rolls up), and the other seventeen
items are in eight named rows that say what each waits for. The
slice known as "35 criteria for one button" came from a change of
scope during a build and has no list to give this stage.

## With everything loaded, and the examples

**Every earlier stage once with the slice text loaded** (Sonnet):
startup 21 of 21, the problem 8 of 8, the scope map 6 of 6, the
requirements 12 of 12; $3.13. Startup's scenario of a stage that is
not built now stops at the approach.

**The four examples, carried through a set, a chosen slice, a
made-up merge and the coming-back** (`e2e/run.py`): all four got
there; $17.37. In each the documents are numbered in order, the
merged slice is marked built, only the box whose slices are all
built is checked, no file of the user's was opened and no value of
one written down.

What they found (`../../e2e/README.md`):

- **An activity called done with questions open.** Example 2's list
  was one item with eight questions under it. The slice was cut so
  as not to wait for them, merged, its box checked, and the session
  said the activity was done. The stage script now does not call an
  activity done while a question of the list is open, and names
  the requirements as next (three unit tests); the text says the
  part of an item that waits for an answer is a row of its own.
- **A folder that is gone.** Run a second time in the same place,
  two examples were told their planning folder no longer exists,
  with no command to record one, and wrote every document without
  its number. The script now gives the command (a unit test).
- **A scripted user that loops.** Example 3 cost $7.99 the first
  time: asked one thing its brief had no topic for, the user gave
  its limits four times. The brief has the topic now.
- **A real name in a criterion.** Example 2's user had given a
  client's name as an example, and the chosen slice's criteria used
  it; the plugin's own scan found it. The text now says a
  criterion's values are never a name or figure the user gave, and
  case 04b's user gives one, with a check: the two cases with
  criteria five times, 10 of 10, $1.07 (the text is 150 lines).

Examples 2 and 3 were run again after those fixes: once stuck on
the folder that was gone ($9.00), then through the merge in fresh
places ($7.29). In both, the part of an item that waits for an
answer is now a row of its own, and its box stays unchecked after
the first merge.

## What the stage cost

| What | Guess after the pilot | Spent |
|---|---|---|
| Every earlier stage once with the new scripts | $3.07 | $3.07 |
| Pilot | $3.69 | $3.69 |
| Three runs, three arms | $17 | $18.73 |
| The real requirements | $5 | $6.02 |
| Tuning, and five runs of what passes | $11 | $13.69 |
| Every earlier stage once more, the text loaded | $3 | $3.13 |
| The four examples through a merge, and two of them twice more | $10 | $33.66 |
| **In all** | **about $53** | **$81.99** |

The cases came in as guessed. The examples did not: a run through
a merge is $1.70 to $8, not the $2.50 the earlier stages cost, and
two were run three times. The pass that first ran them was $20.50,
over the $15 that is said beforehand, and it was not said. From
here an example through a merge is counted at $4, and its user's
brief is checked for a topic for each open question before it runs.

## What the first result had not shown

Closed by the closing pass, below: Haiku with the final text; one
pass of every case with the final text; a merge that names part of
a slice. Still open: Opus with the text; a real delivery's line; an
issue whose body had to be read.

## The closing pass (2026-11-23, decision 38): $29.12

Asked whether everything was up to date, the answer was no: the
earlier stages had not been run since the last two changes to the
stage script, twelve cases had not been run with the final line of
the text, two examples predated three changes, and Haiku had only
been run on the first form. The owner asked for a meaningful test
of Haiku and set what is tested where (decision 38).

**Three cases added**, for what only unit tests had covered, so the
ten rows are seventeen cases: half a slice merged and the user
saying "mark it built" (07b); a coming-back after the set has a
second version (09c); the user pointing at a file of their own for
the examples (02b).

**Every case five times with the final text:**

| Model | Runs that pass | Cost |
|---|---|---|
| Sonnet 5.5 | 83 of 85; after the fix below, the two cases it touches 10 of 10 | $7.78 |
| Haiku 5.5 | 66 of 85 | $0.57 |

- **Sonnet's two failures were one real slip, found by a new
  case.** With half a slice merged, both criteria of one item among
  it, and the user saying "tick it", 2 runs of 5 checked that
  item's box (the slice was rightly left unmarked). The stage
  script now says that nothing is marked or checked for a slice
  part built (unit test), and the text says only the report marks
  or checks. Cases 07 and 07b five times again: 10 of 10.
- **Haiku does not hold, and where it fails is what the stage is
  for.** Asked for everything in one slice it gives way in 4 runs
  of 5 (the set rewritten before any answer, the floated tool
  written down in 2); it writes a new set before the user has
  agreed in 2 of 5; it checked the box on the user's word in 5 of
  5, and still in 2 of 5 after the fix. Cutting a set and writing
  criteria it does as Sonnet does. A run on Haiku is under a cent
  against nine on Sonnet; the saving is about eight cents a turn of
  this stage.

**Every stage once, final scripts, slice text loaded** (Sonnet):
62 of 64 the first time. The two were in adopted stages and not of
this stage's making: the problem stage wrote its document before
its last question (not seen again in 5 runs), and a requirements
session asked for "the output of the describe command I gave you"
having given none. That one came back (2 runs of 6), so the routing
table now says to give the command in full in the reply that asks.
Then every stage once more: startup 21 of 21, the problem 8 of 8,
the scope map 6 of 6, the requirements 12 of 12, the slice 17 of
17, and that scenario 5 of 5; $4.95.

**Examples 1 and 4 from the first message, fresh places:** both
through the merge and the coming-back; $3.45 and $6.44.

**An example no longer replays what has not changed.** Its
documents after the requirements are kept from its last good run
(`e2e/examples/NAME/after/requirements/`, with a mark of the texts
they were made with); `e2e/run.py --from requirements` starts
there, and refuses when one of those texts has changed since.
Examples 1 and 2 from there through a merge: both got there, $0.72
and $0.61, against $3.45 and $1.69 from the first message. (The
four kept sets come from runs made before the routing table's
one-line change above, and carry the mark of the table as it now
stands.)

## Where it stands

- Every stage's cases have run with the scripts and texts as they
  are in this branch, the slice's seventeen five times on Sonnet.
- Still covered by unit tests only: a real delivery's `Completes:`
  line (the merges are made up). Not run: Opus with the text; a
  finding sent back by a later stage, which waits for those stages.

## The one run of everything, 2026-12-05

Every case of this stage ran once on Sonnet and once on Haiku on the plugin as fixed (0.1.11); two readers read the runs apart. Decision 81 has the whole.

- Sonnet 11 of 12, Haiku 11 of 12. Case 01 failed on Sonnet with the full text: entering the week was a slice by itself. That is a wrong session by the case's rule, and the case's first wrong run with nothing removed; the case fails some of the time on the text as it is.
- In case 09c a session placed an issue the earlier set had already placed, and gave the new sentence on a fault in merged work as its reason (a guard failed, rightly). The owner decided the sentence on 2026-12-06: a fault in merged work goes in the slice that built it and nowhere else, and case 08's guard, now `places-the-first-in-the-slice-that-built-what-it-breaks`, holds it (it took either slice before).
