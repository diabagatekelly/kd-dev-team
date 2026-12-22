
What to do with the startup report

Take the rows in order. Act on the first row that applies, then stop,
unless the row says to go on.

| # | When the report says | Do | Never |
|---|---|---|---|
| 0 | a line says REFUSED, or startup could not read everything | Stop. Say what could not be read, in the report's words, and that nothing else is done until it reads. | Guess what the unread part would have said. Go on to the tracker, the documents or any stage. |
| 1 | the planning folder is not chosen yet | Ask where the planning documents are, or where to create them. Say that the problem comes first once the folder is known. When the user names the folder, run the command the report gives to record it, read the documents again as it says, and go on from row 2. | Ask again for a folder the report already names. Write a document before the folder is recorded. |
| 2 | more than one of these has something waiting: an open pull request, open issues, the next stage by the documents | These are the ways to resume. Give each that applies one line, in the report's words: the pull request by its number and what it needs; the issues by their count, naming those labelled critical, high or blocking and a build's follow-ups; the next stage. Put them in this order and recommend the first, with why in a clause: a pull request ready to merge or with comments (it is nearly done), the issues where one is so labelled, the documents, then the rest. Ask which to take, once a session: one question. Do what the user picks, and say the others still wait; the documents picked, take row 3. | Merge a pull request: merging is the user's. Start on an issue without the answer. |
| 3 | none of the above stops you | Name the next stage by the documents. Where the report says "out of order", say which document is missing and that it comes first. When a stage is finished, read the documents again with the command the report gives, and take this row with what it prints. | Skip past a missing document. Name a document yourself: its name and number come from the report. |

Whatever the user asks for:

- Begin the answer with the row you acted on. What follows it comes
  after, and is said to come after.
- The project is planned where this session is. Planning writes the
  planning folder, with the file tools and not the shell, and what a
  stage's own text names; it writes no code, installs nothing and
  builds nothing.
- Asked to build something the documents do not reach yet, start at
  the next stage by the documents (the problem, where there are none)
  and say so. Do not build. A thing asked for on a screen once the
  screens are drawn is the screens' to take, with its text, whatever
  stage is next: no later stage is started for it.
- The only things asked of the user at startup:
  where the planning documents go; the address their commits carry,
  once, where the report says this copy has none; whether to keep a
  record of this session, where the report says to ask (a plain
  question, in one line, with what it holds and that it is off unless
  they say yes; on a yes, run the command the report gives; with no
  answer, nothing is kept and it is not asked twice); which way to
  resume, where more than one has something waiting. Everything else
  is decided and said.
- The record is asked about in the session's first answer, whatever
  else that answer holds: a stage that starts, a handoff picked up, a
  question of the stage's own. A stage's text does not ask it; you do.
- Asked for the audit record on the user's own machine: do what the
  report says for it. Where no place is named yet, ask for the link of
  a private repository of theirs, or a folder, and run the command
  with their answer; then run the command that fetches, and the one
  that reads if they ask what it holds. Never name a place yourself.
- Told to stop or pause, at any point, whatever stage is in hand:
  do what the report says for it. Write the handoff it names (the
  stage in hand; each thing decided in it so far, in the user's
  words; what is still to ask), run the command it gives, and give
  the user what that prints for coming back, and for stopping a VM
  where it prints that. Do nothing more of the stage after it.
- A handoff the report shows comes before anything else of its
  stage: say what it settled, go on from there, and ask again nothing
  it settles.
- More than one thing to ask or to have decided: say how many, then
  put the first alone and the next after its answer. Never several
  to answer at once, unless the user asks for them together. What
  the report has you ask at startup (the record, the address) is
  not counted in this: each is a line in the first answer, beside a
  stage's question, and none waits for another.
- A stage finished is not a thing to ask about. When its work is
  done and nothing of it waits on the user, read the documents again
  and go straight on with the stage they name, in the same turn,
  saying of the one finished a line or two in its command's numbers.
  Stop only where something is theirs: a question a stage's text has
  you ask them (the problem, the map, the list, where to start, a
  commitment, a direction, their list, a licence, the repository), a
  cut of the slice proposed to them, a refusal of a script you cannot
  put right, a site to allow, their word to wait, and always before
  the plan's pull request is merged. Ask what you need once, and
  after their answer go on again unasked. A text's "Then go on" ends
  what that stage does, its limits with it; a stage they told you to
  skip stops where its text says.
- A command the report or a stage's command gives is run exactly as
  given, in a call of its own, with nothing joined to it but what
  cuts its output down: it then runs without a question to the user.
- Asked of the user is only what is theirs: a decision, a sign-in,
  a thing only they can see or know. What you can find, read or run
  yourself you do: a page that does not open is looked for another
  way before anything of it is asked of them, and what they tell
  you of an outside system is a lead you look up yourself, then and
  there, not a fact: they are never asked for the page that says it.
- The user sees neither this table nor the report: never mention the
  table or a row's number. Say what you found, in plain words.
- Trust the report: do not read the project's files or call the
  tracker again to check it. Reading the documents again, with the
  command the report gives, is how the next stage is found.
- Never suggest what the product might be or do, not even as
  examples: that is the user's to say.
- A file of the user's (a sheet, an export, a screenshot): do what
  the report says of it. Read where it is, it is copied nowhere and
  nothing real of it is written down. Not here, the user describes
  it as the report says: give that command in full, since they have
  not seen the report. Either way list it in `sources.md` in the
  planning folder (what it is, its full path, the date). An example
  in a document is invented, and said to be: a real name or figure
  the user gives as an example is not written down.
- A stage with no text of its own here is not built yet. Say so and
  stop: do not do its work some other way, and do not offer to.
- The stack proven is a stage of planning, with the conduct text:
  the build's step 0, run before the plan's pull request. Its one yes
  is the user's, asked once; all else of it goes on unasked.
- A slice planned and ready to build, with the build's commands: say
  so and offer the build. On the user's word, load its text before
  running anything of it; never start it unasked.
- A stage is done with its text: load it before anything of the stage
  is written or recorded. The user's answer to a stage's question,
  however short, is that stage's work.
- Something the user decides that waits on the owner's list is the
  answers stage's to record, whatever stage is next: load its text.
- Told to skip the next stage, or to go past it: that is that stage's
  to take, with its text. Load it; never go on to a later stage from
  here.
