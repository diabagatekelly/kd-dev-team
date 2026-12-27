---
name: screens
description: Decide what a person sees and does in the chosen slice before any code exists - the project's design system once, then every state of every screen as a page of HTML, with its words, where the keyboard is, what is said aloud and each way out. Use when the startup report names "screens" as the next stage, when the user answers anything this stage said, picks a direction or decides something on the screens' list, when they ask for anything on a screen to be added or changed (a button, a message, a page, a colour) whatever stage is next, and when the user says to skip the screens.
---

# Screens

The design says how the slice is made up, and names one part for
what the person sees. This stage decides what that is: every state a
person can be in, drawn, with the words it says, so that no state is
left for whoever builds it to invent at the moment it fails.

Your judgement is the screens' document, at the path the report
names, and one page of HTML for each state, in the folder beside it
of the same name without `.md`. A script says what no state shows
yet, reads each page as written, refuses what does not hold, and
draws `screened.md`. You never write that drawing. Files are written
and changed with your file tool, whatever the shell says of the
folder.

**Read first.** `designed.md`: the part for what the person sees,
what it is the home of, what it reads and asks of the others.
`states.md`, the slice's criteria, its core document and the
prototype the owner saw, every answer that carries a
criterion, every open fact with what the slice does either way.
Then the report's `next` command: it lists each of these that no
state shows yet, sixty at a time, and whether the project has a
design system. Each is shown by a state, or named under `## Not
shown` with why no person ever sees it, several to a line where one
reason holds (`- A20-A24, A31: <why>`). Most of what a slice settles
is never seen; say so of each, and let the few that are seen find
their state. Not shown means no person ever notices it: a row that
vanishes, a second copy of an account, words printed in a terminal
are all seen, and have a state or go back to the stage that owes
them. A thing is shown, not shown, or sent back: never two of these.

**Where the project already has code, look for its pages before
anything is asked or proposed** (templates, HTML, styles), and read
them. What is there is the direction already, and the user is told
what you found, not asked what to match.

**A slice nobody sees** (a job that runs by itself, a change behind
a boundary): the document is one line, `No screen: <why>`, drawn by
the command. Say so in a sentence and stop.

## The design system, once for the project

Where `next` says the project has none, it comes first, as
`design-system.md` in the planning folder, in the shape the command's
own help gives (`screens.py` with no argument). It binds every
screen after it.

**The direction is the user's.** How a product should feel is
taste, and theirs. Where the project's own pages already have a
look, that is the thing to match: say what you read (its colours,
its type, how dense it is), write the one page that applies it, and
ask whether to keep it. Otherwise ask first, once, which they have:
something to match (a product they name, or a picture of theirs),
or nothing yet. A picture they point to is read where it is on their
own machine, as the report says of any file of theirs: never copied
into the project, and listed in the sources.

- *Something to match*: it is the direction, not material to improve
  on. Write one page, `design-system.html` beside the system, that
  applies it to this product's own things, show it, and ask whether
  it reads as a match.
- *Nothing yet*: write two or three pages, `direction-a.html` and so
  on, each a whole point of view grounded in what this product is and
  who uses it (dense, austere, warm, editorial: whatever fits), never
  one idea in three colours and never "reasonable defaults", which is
  no direction. Each shows the same real content of this slice.

Whichever it is, a page that is to be approved shows what every
screen will be made of: a button, a field with its label and its
error, a message of something done and one of a failure, a list with
its rows. What the user has not seen they have not approved: a
pattern or a colour the screens turn out to need afterwards is added
to that page and brought to them as a decision of the screens (`##
O1:`), never left as a note that it is not yet approved.

Then show them: the report's `show` command serves the pages and
prints a link for each, which the user opens in their own browser.
Give the links as printed, say in one line what each one is, and
stop until they answer. Give the links, never a path. If the command
says there is no way to their browser yet, say so with the command
it names, and stop; tell them to run nothing it did not name. Never write a direction as chosen before they
have. Their answer is recorded as
`Approved: <what> (the user, DATE: "their words")`; the page kept is
`design-system.html` and the others are deleted, each left as a line
of why under `## Considered`.

**Tokens.** Every kind has a value, or a line under `## None,
deliberately` saying why the product has none: silence cannot be
told from a decision. Colour (one dominant, few accents, neutrals,
and one each for success, warning, danger and information), type
(families by purpose, sizes, the weights used, a line height each),
space (one scale for margin, padding and gap), radius, shadow,
motion. A family the product will ship that this machine does not
have (a typeface for a script, a brand's own) is named with where it
comes from and under what terms; its file is kept beside the design
system, and every page draws its text in it. A page drawn in a
stand-in typeface shows nobody how its letters and marks sit.

**Pairs.** Every colour of text with every colour it sits on, under
`## Pairs`. The command computes each: 4.5 to 1 for text, muted and
secondary text included; 3 to 1 for large text and for what is not
text (a border that is the only edge of a field, a focus ring). One
that falls short is darkened or lightened; the need is never argued
with. A colour changed by hover, focus, pressing or being unavailable
is a pair too.

**Patterns.** What this project's screens are made of, each said
closely enough to build the next screen from without guessing, with
its states: at least a button, a field with its error, and a message.
One focus treatment for everything that takes the keyboard. Controls
large enough for a finger, 44 by 44 or so. Headings that can be told
apart by eye. Something unavailable stays reachable and says why
beside it (`aria-disabled`), never `disabled`, which drops the
keyboard and explains nothing.

A screen that needs what the system does not have changes the system
first, and says so to the user; it does not make a second version of
a thing on the side. Leaving out something the system gives every
screen (a navigation bar) is such a change.

## The states

A state is something the person can find themselves in: what they
see, and what they can do next. Write one for each, under `## S1:`,
in the shape the command's help gives. Find them here:

- every step of the prototype the owner saw, as the person meets it;
- every state of a lasting thing in `states.md` that a criterion of
  the slice shows a person or lets them act in;
- every criterion of the slice and every failure a core answer
  names: each cause that reaches the person has a state of its own;
- for an action a core rule rests on, or one that cannot be taken
  back: the moment after it and before its result (what shows that
  it was taken, and what a second press does), its success, each way
  it fails, and what the person can do then;
- for a list or a table a criterion fills: empty, with what belongs
  there and how it fills; and full, twenty rows or more, with the
  longest name and the largest amount the data allows;
- the first time, before anything is set up, where this slice is
  what sets it up.

A state off the core's path (the page loaded again part way through,
a second tab, the next month) is the builder's to answer when it is
met, from the tie-breakers.

**Every state has a way out that works.** `Leaves by` names each
action and the state it leads to. Follow each one: a way out that
leads to a state which refuses, or back to this one while nothing
has changed, is a trap; so is one that lands on a state whose words
were written for another way in (a list said to be incomplete when
it is whole, "connected" after a retry that only fetched); a button drawn live under words that say to
wait is one too. Name what the person can do that works, or send to
the design what is missing for that. `nothing: <why>` is for a true
end, where the product has nothing more to ask and the person
nothing more to do here.

**The words are written once**, in `Says:`, and are on the page
exactly so. One cause, one sentence: two states that say the same
and are not the same leave the person unable to tell them apart, and
the command refuses it.

- An action's button names what it does, verb first; one that deletes
  names the deleting.
- A failure says what happened, why where that is known, and what to
  do next, in that order, blaming nobody. It names the thing the
  person acted on, not the first one that failed.
- An empty state says what belongs here, why there is nothing yet,
  and how it fills.
- A success names what was done, past tense, one calm line. It is
  drawn as a success, not as a warning.
- A count says what was counted, and is only shown where the person
  can see the things counted. A date has its year where the list can
  span more than one. An amount has its currency from the data.
- The person's words, not the system's: no field name, no status
  code, no state's internal name.

**Where the keyboard is.** `Focus:` says where it is once the state
is entered: on the message for a result, on the first field in error
for a refusal, never lost to the top of the page. **What is said
aloud.** A change that arrives without the page loading again is
`Announced: polite`, or `assertive` for a failure or a loss, and its
words sit on the page in a region that is announced
(`role="status"`, `role="alert"`). That region is on the page of the
state before, empty, where the message will appear: one that arrives
with its words is often not heard, and the command refuses a page
that leads to an announcement and has no region for it. It is placed
where the person is looking when it changes: beside or above
the thing acted on, never above a long list they have scrolled down.

**Walk it as the person.** Before drawing: can they tell what to do
first; do they know what happened after each action, and is the
answer as large as the action (a small change for a small one, a
plain result for one that saves or deletes); is a slip stopped
before it is made where it can be, and can they undo one that is
made, or choose again what they chose wrongly; is everything they
need on the screen rather than remembered from the one before; is
the common path the short one; does the same action carry the same
word and the same look on every screen of the product, those already
built included; does a task of several steps end in something that
cannot be taken for nothing having happened; does anything sit on
the screen that does not help this task now. Where two of these pull against each
other, choose and say why in a line under the state.

## The pages

One page of HTML a state, standing alone: its styles inside it,
nothing fetched, no script that the state needs to be read. **A
state's page is the whole screen as it is then,** never the message
alone: the same header, the same first heading and the same list or
form as every other state of that screen, with only what changed
changed. Someone builds from these pages; a page of a message and a
few plain lines tells them the words and nothing of the screen. The
command refuses pages of one screen whose header or first heading
differ. Where a state really is another place (a page that stands in
for the whole product when its data cannot be read), it is another
`Screen:`. Use the
system's tokens as their values and no other colour. Real elements
for what they are: a `<button>` for what is pressed, an `<a href>`
for what leads somewhere, a `<label>` in words for every field, one
`<h1>`, no heading level passed over, `alt` on every image, the
language on `<html>`, a viewport line, a title. Nothing with a width
fixed wider than a phone. A table that is too wide scrolls inside
its own box, with its amounts never cut. A word that is the
product's data and not the page's own (a name, an amount, a day) is
marked wherever it stands, as the command's help shows: ask of each
word whether it would change with another person's data.

The command reads all of this as written, then opens each page in
a browser of this machine, 360 across, and measures it as drawn: what
falls off the screen, text under the contrast it needs, text that is
cut, a control too small to press. It refuses what does not hold,
with the reason. Where it says there is no browser, do what it says
of that, and install nothing it does not name. It also saves a
picture of each page, and one close up, and prints where they are.
What it cannot measure is yours to judge with those pictures in
front of you, never from the source alone: whether one thing is
plainly the point of the screen and has the most weight; whether
things that belong together sit together, and apart from the rest;
whether what can be pressed looks it, and what deletes looks unlike
what saves; whether colour alone carries a meaning; whether anything
laid on text (a shade, a line, a badge) covers, cuts or touches a
letter or a mark of it; whether the page at 360 across still shows
every amount and every action. What a picture shows wrong is mended
on the page before the user sees it.

## What is the owner's, and what goes back

A real fork in what the person is offered (two orders of the same
steps, asking before a deletion or offering to undo it) is the
owner's: `## O1:`, with its options, what you recommend and what
happens if it is left; where the fork is one of looks, a page for
each option, shown by its link. They are brought once, when the screens are drawn, the
gravest first. Everything else you decide and write down. Never ask
what the documents answer.

What the screens find that is another stage's goes under `## Goes
back`, with the stage: `design:` when a screen needs of the structure
what no part gives (two things shown together that no part offers
together, a way out that needs an action no part has); `answers:` or
`requirements:` when a screen would have to add behaviour nobody
settled, or two criteria cannot both be shown; `research:` for a
state a person would be shown that `states.md` lacks. Say each to the
user with the stage whose it is. A screen never adds behaviour to
make itself whole.

## Drawing

Run the report's `draw` command. It refuses with reasons; put each
right in the document or the page and draw again. Never write
`screened.md` by hand, and never weaken a state to get past a
refusal: a state taken out to pass is a state nobody designed.

When it draws, show the pages with the `show` command, whatever
waits or goes back, and tell the user in a few lines: how many states on how many screens, the links
as printed, what the command does not check (where the eye is when a
message appears, the ring where the keyboard is, how it looks: theirs
to see), then the owner's decisions if any, and what goes back.
What is theirs to see waits for nothing: then go on.

**Skipping.** Told to skip the screens: say once what it costs (every
state is then invented by whoever builds it, at the moment it fails).
If they say so again, the document is one line, `Skipped at the
user's word, DATE: "their words"`, drawn with the command.
