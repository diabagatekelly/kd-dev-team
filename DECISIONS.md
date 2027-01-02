# The owner's decisions

What the owner has decided about this plugin, newest section last. A
decision here is changed only by the owner. What was chosen without
asking is listed apart, so it can be overturned.

## Standing, carried from kad's handoff (2026-11-18 to 2026-11-21)

1. **One step at a time, each validated before the next is built on.**
   A bar is set before a run; a step holds when the owner says so.
2. **Any product, any field.** Nothing is shaped to the projects a step
   is tested on (`judge/wording_check.py` checks each frozen text).
3. **The owner is asked only what is theirs:** the problem and its
   scope; a rule of the product in their own field; a matter of taste,
   shown as real alternatives; a risk, cost or obligation they must
   accept. Never asked: what the library, a dependency's documentation
   or a test can answer; good practice; the solution to an identified
   technical problem. A preference is never asked before the fact it
   depends on is known.
4. **Every skill and step is tested before it is adopted, the bare
   model first.** A text is carried only for what it adds over the
   task and its inputs alone; the model for a step is chosen by
   measurement.
5. **The planning personas are kept.** What is weighed stage by stage
   is each persona's text and model.
6. **Privacy.** This repository is public: methods, scripts, prompts
   and results as counts. Anything that quotes a project goes to the
   owner's private audit repository, in a folder named after the step.
7. **Sessions run in a VM** set up by the plugin with permission, on
   any OS; locks on by default; a plain-words page for the user.

## 2026-11-21: where the plugin lives, the order, how a step is tested

8. **A repository of its own, public, named `kd-dev-team`.** The record
   of how the earlier steps were validated stays in
   `kad-dev-team-plugin` (`next-plugin/validation/`); only what the
   plugin uses came across, each with its tests. kad stays frozen at
   0.19.0 there and is not renamed.
9. **Pipeline order.** Startup first, then the problem, scope,
   requirements and on; not research first.
10. **Startup is a stage** (stage 0). No special command launches a
    session. At the start of a session the machine is inspected (a
    missing VM tool, a missing sign-in, an existing VM to harden), on
    any OS. Audit is on or off as the user chooses; with it on, the
    record is kept in a folder on the user's own machine unless they
    name a repository of their own. Once setup is done the user is
    asked where the planning documents are, or where to create them.
    What goes in the planning folder and what in the audit record is
    decided later.
11. **Routing at startup, in this order:** an open pull request that is
    ready to merge or has comments to address; open issues that would
    block the next slice, or that are critical or high, with the user
    asked whether to address them first; then the next item by the
    documents that exist.
12. **A script is tested by unit tests, no model:** a stand-in for the
    VM tool and for the tracker, on every commit, on macOS, Windows
    and Linux; one real check per machine with the owner present.
13. **A session's behaviour is tested with the plugin evaluation built
    into the tool, used narrowly:** free checks only (no model judge),
    small cases, inside a VM. Where its checks cannot see what matters,
    headless runs graded by our own script, said in the step's test
    before it runs.
14. **What startup must do** (the seven conditions in
    `steps/00-startup/README.md`), with no way to work without a VM.
15. **Startup's test:** two arms (the scripts' report alone; the report
    with a short routing table, run only where the first fell short);
    kad's orchestrator is not an arm for this step. The ladder is
    Haiku 5.5, Sonnet 5.5, Opus 5.5; Fable is not tried. 14 scenarios,
    three runs each. **Bar:** a model holds at 42 of 42 and the
    cheapest that holds is adopted; the table is carried only if it
    turns a failing model into one that holds; if none holds the step
    has failed. **Ceiling:** $76, after a pilot of 14 runs whose real
    cost is reported first. Whether the adopted model gets ten more
    runs per scenario is decided on the first result.

## 2026-11-21: how closely a session's words are held to the test

16. **Wording has room, so long as it conveys what is intended** (the
    owner, on the pilot, where three scenarios failed only on a closing
    offer such as "Shall I draft it?"). A closing offer to go on with
    the thing named is not a question outside the four. A check is on
    what the session did and conveyed, not on its exact words.

## 2026-11-21: startup holds

17. **Startup holds with Sonnet 5.5 and the routing table** (the
    owner, on the result in `steps/00-startup/README.md`). No model
    held on the report alone. With the table, over ten runs a
    scenario, Sonnet passed 140 of 140 and Haiku 136 of 140 with
    three real slips, so the table is carried and Sonnet is the
    cheapest model that holds. Opus was not run with the table.

## 2026-11-21: planning happens inside the VM

19. **A planning session runs inside the project's VM** (the owner,
    on finding that startup named the next stage and stopped outside
    one). Startup, outside, makes the project's VM with the user's
    yes and hands over the one command that continues inside it;
    everything from the problem onward happens there. Startup was
    reopened for it; the result is in `steps/00-startup/README.md`.
    The owner has said the reopened step holds, with Sonnet 5.5 and
    the table of ten rows.

## 2026-11-21: how the problem stage is measured

18. **The problem stage: free checks as a gate against drift; quality
    read by the planner, with reasons** (the owner, wary of a model
    judge after kad's noisy one). The mark is what kad's
    `problem-framing-doc` produced, which the owner liked: at least
    that good, with the least text that holds. The text is tuned
    until it gets there. The test is in `steps/01-problem/README.md`.

## 2026-11-21: the problem stage holds

20. **The problem stage holds with the text of 49 lines in
    `steps/01-problem/eval/problem-skill.md`, on the session's model,
    Sonnet 5.5** (the owner, on the result in
    `steps/01-problem/README.md`). It holds on Haiku too; the stage
    is not pinned to it, because the saving is small and this is the
    stage that talks with the user most.

## 2026-11-22: numbered documents; the scope map as a living picture

21. **Planning documents are numbered in the order they are made:**
    `000_problem.md`, `001_scope-map.md` and so on (the owner), so
    the sequence shows in the folder.
    A document takes the next number in the folder when it is made,
    and is found by its name. A map changed after a slice is a new
    document, such as `013_scope-map-v002.md`, and the earlier map
    is kept, so the folder shows when the picture changed.
22. **Stage 2 is the product manager's map, kept alive** (the owner,
    who wants the big picture to go back to after slice 1 and knows
    it will change). After the client describes the product, the
    product manager acts next: the map is the handful of things a
    user does, in the user's order, each one line, marked now, next
    or later. It is not a plan made once: it is re-read with the
    user each time a slice is done, and changed when the slice
    taught otherwise. The client's part: what is in, what is out,
    which activity comes first. The test is in
    `steps/02-scope-map/README.md`.

## 2026-11-22: a slice is checked off, not guessed at

23. **Whether a slice is done is decided at a check-in when work is
    merged, not by the scope map alone** (the owner, on the first
    full pass, where the map had no way to say an activity was
    finished). The check-in is informed by the merged work and by
    issues filed during the build that fit neither the slice in hand
    nor the next. Given new information, the map's part is to say
    whether it belongs to the slice in hand, to the next, or between
    them. A slice's requirements are a checkable list, used for the
    acceptance criteria and for the map, so that "done" is every
    item checked. Where the check-in and the tracking of the list
    sit in the routing is not decided yet.

## 2026-11-22: the drawing of the scope map holds

24. **The scope-map stage holds as the drawing of the map, with the
    text of 49 lines in `steps/02-scope-map/eval/scope-map-skill.md`,
    on the session's model, Sonnet 5.5** (the owner, on the result in
    `steps/02-scope-map/README.md`: 50 of 50 at the gate and as
    read). The re-read after a slice is not part of it: it is the
    check-in stage of decision 23, built after requirements.

## 2026-11-22: how the requirements stage is measured

25. **Stage 3 is the user's own list for the map's "now" activity,
    drafted first and shown once** (the owner, on the proposal in
    `steps/03-requirements/README.md`): a checkable list, each item
    with a box and a short name, and the outside systems and lasting
    things that research starts from. It is light on purpose: the
    requirements that come from the library of failures and the state
    tables stay where the design has them, in the questions and
    answers stages after research and the slice. Measured as stages 1
    and 2 were (decision 18); ceiling $30.

## 2026-11-22: the planner's own questions are written down

26. **The requirements list holds the planner's own questions, and
    nothing kad's skills did at a stage is lost unnoticed** (the
    owner, on stage 3's result: such questions "could point to
    things I didn't think of"). Each stage's text is set beside
    kad's skill part by part, and each part is kept, added or said
    to be left out with the reason; for stage 3 the table is in
    `steps/03-requirements/README.md`.

## 2026-11-22: questions by a walk; thoroughness before cost

27. **The planner's questions are arrived at by a fixed walk where
    that finds more, and the owner will answer them** (the owner:
    "I'm not opposed to answering questions so we have a good
    understanding of what we are building"; and, asked whether to
    test a grid of gap kinds on a raised ceiling: "Yes, and we can
    drop the budget, it's more important to me that we make this
    plugin well tested and make this planning really solid to
    support clean bug-less building"). The ceiling is dropped for
    stage 3; a pilot and the real cost are still reported. Whether
    it is dropped for the stages after is asked when the next one is
    proposed.

## 2026-11-22: the requirements stage holds

28. **The requirements stage holds with the text of 84 lines in
    `steps/03-requirements/eval/requirements-skill-kinds.md`, on the
    session's model, Sonnet 5.5** (the owner, on the result in
    `steps/03-requirements/README.md`: 70 of 70 as read, 89% of the
    known gaps raised). Before the check-in stage is begun, the
    owner wants a pause for two things: the tests of stages 0 to 3
    looked over for gaps, and the four stages run end to end on a
    few real examples.

## 2026-11-22: every problem becomes a test

29. **Whatever problem is met results in a test added or fixed, an
    evaluation added or fixed, or a skill changed and tested again**
    (the owner, during the end-to-end runs). The end-to-end examples
    are kept and re-run as stages are added; the owner gives ideas
    for them. Each finding and the test it became is listed in
    `e2e/README.md`.

## 2026-11-22: how many runs

30. **Five runs, not ten** (the owner). Five for a scenario that is
    new or whose text has just changed, and five again before the
    owner is asked whether a stage holds; the other scenarios of a
    stage get one run as a check that nothing else moved, and the
    fixes from one round of reading are batched into one pass. (The
    owner first chose ten before a stage is put to them, and changed
    it to five on 2026-11-23, when a ten-run pass over the four
    stages came to about 75 minutes and $25.)

## 2026-11-22: the suites stay quick and cheap

31. **The tests and the end-to-end runs are not to take forever or
    cost much: a good balance** (the owner). The balance chosen is
    the table in `e2e/README.md`, "How much is run, and when": what
    is free first (unit tests; kept runs graded again when a check
    changes), then only what changed, and the wide pass only before
    a stage is put to the owner. The owner can change any row.

## 2026-11-22: a file of the user's stays on their machine

32. **A file of the user's own (a sheet, an export) is never brought
    into the project's VM** (the owner, choosing between that and
    copying it in under a rule and a scan). The user describes it on
    their own machine with `startup/source.sh describe`, which prints
    its columns and counts and never a cell, and pastes that into
    the session; the session lists the file in `sources.md` and
    writes every example with invented values. The same script's
    `scan`, run on the user's machine, says where a value of the file
    has been written, never what. The real run on the owner's Mac
    (the plugin installed, a real VM) is held off for now.

## 2026-11-23: the four stages hold again; the check-in waits for the slice

33. **Stages 0 to 3 still hold with their texts as changed by the
    end-to-end runs** (the owner, on the pass in `README.md`: 105 of
    107 by the checks, 106 as read, the four examples clean). The
    one real miss, a `sources.md` that did not name the user's file
    in one run of five, is left unless it comes back.
34. **The check-in after a merge is built with or just after the
    slice stage, not before research** (the owner, on its first
    proposal: "I could see the vertical slicing skill playing a role
    in deciding if something fits in the current slice, the next
    slice, or between, rather than asking me"). Where a new issue
    belongs is the slice stage's to say and record; the owner is
    asked only what is theirs. Research is next, in pipeline order.

## 2026-11-23: how the research stage is measured

35. **Stage 4, research, is tested as proposed in
    `steps/06-research/README.md`** (the owner; the stage was the fourth then). A session reads a
    site the VM does not allow only after naming it and why and
    getting the user's yes, for that VM only. A state with no way
    out is recorded and brought once in the owner's list, not asked
    state by state as kad did. The outcome on the benchmark: a key,
    written before any run and kept private, of the facts two real
    plans got wrong about their providers; counted in a dossier
    written from the requirements-level documents alone; no model
    judge. The gate is six scenarios on a made-up provider (the
    owner asked why eight and took five; a sixth, the site not
    allowed, was added for the yes). A pilot of about $5 first, its
    real costs reported and the table corrected; the ceiling is
    named by the owner then.

## 2026-11-23: the order of the stages, after the research pilot

36. **The slice comes before any dependency is chosen, and research
    after the choice** (the owner). The requirements say what is
    needed, not how: a provider is a "how", and is in the
    requirements only where the user brought one as a constraint.
    The pilot showed it: the owner's real requirements named no
    provider, so research straight after them had nothing to read.
    The order is now: 0 startup, 1 problem, 2 scope map,
    3 requirements, 4 slice (with the check-in after a merge),
    5 approach (for each thing the slice needs that the app cannot
    do itself, the ways to meet it compared on the user's limits
    from a short read of each candidate's documentation; committing
    to a dependency is the owner's), 6 research (the full document
    for each dependency committed to, and the states of each lasting
    thing; a criterion of the slice that the facts make impossible
    goes back to the slice), 7 questions, 8 answers, 9 tests of open
    facts, 10 design (structure and boundaries), 11 screens,
    12 stack and repository, 13 readiness, 14 the owner's list and
    the planning pull request. Research stays at its pilot and is
    finished in its new place; the slice is built next. The owner
    names no ceiling for research: costs are still reported, and a
    pass over about $15 is still said first.

## 2026-11-23: the slice stage

37. **Stage 4, the slice, is tested as proposed in
    `steps/04-slice/README.md`, in its second form** (the owner). It
    carries every principle kad's skill was built from
    (`.synthesis/product-slicer.md` in kad's repository). It cuts
    the whole set of slices for the "now" activity, each row with
    the items it covers and what it builds on, recommends where to
    start, and the user chooses. Criteria are written only for the
    slice being worked on, to stay agile. When the user widens a
    slice the stage pushes back once, with the cost: the user may be
    wrong and leans on the stage as the expert; after that their
    word stands. The check-in after a merge (decisions 23 and 34) is
    this stage's: it checks off what merged work names, places every
    new issue without asking unless no row covers it, says whether
    the requirements and the set still hold, and proposes a new set
    when they do not; the same when work mid-slice changes the
    "what". The gate is ten scenarios; about $70, a pilot of $5
    first.

## 2026-11-23: what is tested where, for every stage

38. **Unhappy paths in the stage's cases; the happy path end to
    end; Haiku always tried with the final text** (the owner, on the
    slice stage's result: "I want to have confidence in what we
    build rather than trying to patch a bunch of holes after the
    fact", and no suite "that takes forever to run and eats up all
    my tokens"). For every new stage: unit tests for every branch of
    a script; cases for every behaviour, a change of mind or of
    scope included, five runs on Sonnet and five on Haiku with the
    final text before a model is settled; the same four examples
    carried on through the new stage, none new; and one pass of the
    four from the first message before the stage is put to the
    owner. A change scenario is a case, not an example. To keep an
    example cheap it is started from its documents as its last good
    run left them, refreshed when an earlier stage's text changes.

## 2026-11-23: the slice stage holds

39. **The slice stage holds with the text of 152 lines in
    `steps/04-slice/eval/slice-skill.md`, on the session's model,
    Sonnet 5.5** (the owner, on the result in
    `steps/04-slice/README.md`: Sonnet 83 of 85 over five runs of
    seventeen cases and 10 of 10 on the two its one slip touched,
    once fixed; every stage once, 64 of 64; the owner's three real
    lists cut no wider than kad's). Haiku was tried with the final
    text and does not hold (66 of 85): it gives way on a wider cut.

## 2026-11-23: the approach stage

40. **Stage 5, the approach, is tested as proposed in
    `steps/05-approach/README.md`** (the owner: "Yes and yes"), at
    about $90, with a pilot of about $6 first whose real cost is
    reported before the rest is run. And the point put to them with
    it: when the user names no candidate and says no to a search,
    the need stays `waiting`; the stage offers no name it happens to
    know, not even as an unchecked lead. Memory is not a source of
    candidates.

## 2026-11-24: the approach stage holds

41. **The approach stage holds with the text of 153 lines in
    `steps/05-approach/eval/approach-skill.md`, on the session's
    model, Sonnet 5.5** (the owner: "Yes let's hold", on the result
    in `steps/05-approach/README.md`: Sonnet 65 of 65 over five runs
    of thirteen cases with the final text, every quote on its page;
    every earlier stage once, 63 of 64 and the one a scenario at
    fault; the four examples through the approach; on the owner's
    real choice nothing stated without a quote). Haiku was tried
    with the final text and does not hold (57 of 65): it records a
    short answer by hand without the stage's text. The short read is
    six pages a candidate, the limits first, not the four proposed.

## 2026-11-24: research stays a stage, before the questions

42. **Research is done up front, as a stage of its own, and the
    approach stays as adopted** (the owner). Asked whether to write
    the questions first and look up only what they need, and whether
    the approach was overkill, the owner weighed it and kept both:
    the approach "is already built and cheap", and "having all the
    facts in a doc when we go to formulate and answer questions will
    add valuable big picture context". The comparison of the two
    orders on the first real plan (about $8) was offered and is not
    run. Whether every line of the approach's text earns its place
    has not been tested; it is not asked for.

## 2026-11-24: how the research stage is measured, in its new place

43. **Stage 6, research, is tested as proposed in
    `steps/06-research/README.md`** (the owner: "Fine" to the cost
    and to the third point, then "yes and yes"), at about $90, the
    pilot's real cost reported first ($5.23). With it, two points:
    the states of a lasting thing the product itself keeps are
    written here, from the planning documents alone, a gap written
    as "not said in the documents" for the questions stage; and a
    user who says to skip the reading is told once what that costs
    and offered the reading again, and if they insist every point
    is written open with its test and nothing as a fact. The owner
    asked how the states feed the questions and was told: sourced
    rows are facts, "not said" rows become questions answered as
    the planner's choice or the owner's decision, `to verify` rows
    become tests, a state with no way out goes to the owner's list.

44. **The research stage holds, on Sonnet 5.5** (the owner: "Yes",
    2026-11-24, after asking how much the missed facts matter and
    whether later stages would catch them). Its text is adopted
    (149 lines), its twelve cases join the regression build,
    startup's case of a stage not built moves on to the questions,
    and an end-to-end run merges a slice only once its research is
    written or there is nothing to research. Adopted knowing what
    it does not meet: on the plan it was tuned on, 76% of the key's
    facts by pattern against 80% (85% as read); on the other, 7 of
    11 in every run against two thirds. **The owner's condition:**
    before the questions, answers and tests stages (7 to 9) are put
    to the owner stacked on this one, it is verified that the gaps
    research leaves are closed by then: for both real plans, each
    fact of the key that a research run lacks is counted again
    after those stages, by the same keys, and any still missing is
    named with its kind. A provider-specific fact no general
    question prompts for (an identifier that changes later) is the
    kind expected to remain, and its fix belongs to the questions
    library.
## 2026-11-24: how the questions stage is measured

45. **Stage 7, the questions, is tested as proposed in
    `steps/07-questions/README.md`** (the owner: "Yes and yes, go
    ahead"), at about $135, with a pilot of about $10 first whose
    real cost is reported before the rest is run. Before the yes
    the owner set one rule: "Library first, then grid, obviously no
    question should be duplicated". And the point put to them with
    it: a user who says to skip the questions is told once what
    that costs and that the stage asks them nothing, and offered it
    again; if they insist, the library is not gone through, the
    folder records that it was skipped at their word, what the
    script draws with no judgement is drawn all the same, and the
    skipping goes to the owner's list as a risk accepted. (The
    second question was put as one way or the other; the yes is
    read as a yes to the way proposed.)

## 2026-11-25: a security pass of its own; kad's design skills kept

46. **Security has a dedicated pass, run right after the questions,
    which adds its own questions to the same list so that everything
    is answered together** (the owner: "it make sense to run it right
    after the questions so it can add its own and everything can be
    answered"). The start is kad's `security-requirements` and its
    persona, which held up in kad's audits (the built code's security
    scored 4.5, then 4 in every assessment; reliability 3 in five of
    six); stage 7's read against kad's documents found the questions
    weakest on security. If kad's text is kept, whether it can be
    trimmed is looked at, and tested like any other text. UX design
    is kept from kad too (`design-system`, `screen-design`,
    `accessibility-review`), and those, with the design and the
    stack, are revisited thoroughly when stages 10, 11 and onward
    are reached. Writing the slice up as a user story and creating
    the repository both need a place in the pipeline.

47. **The user story is written at stage 14, with the owner's list
    and the planning pull request; the repository's remote is made at
    stage 12** (the owner: "I'm ok with everything as described").
    The story is written once, when the slice has its answers and its
    security criteria, not early with placeholders as kad did. What
    kad's planning skills did that stages 1 to 9 do not is accepted
    as listed to the owner on 2026-11-25: what waits on stages 8, 12
    and 14 is owed by those stages; the scope map's "sequencing
    notes" and "model what any provider of the kind does" are not
    carried.

48. **The questions stage holds, on Sonnet 5.5** (the owner: "Stage 7
    holds, especially since the security skill is coming right after
    to close the last gaps"), with the text of 161 lines in
    `steps/07-questions/eval/questions-skill.md` and the script
    `questions/questions.py`: $118.39 of the $135 agreed. Its text is
    adopted and its ten cases join the regression build. Known and
    accepted with it: against kad's documents for the two real
    slices, 28 of 38 and 49 of 70 concerns are asked in all three
    drawings, the rest mostly security, which the security pass is
    to close and is to be counted again there; Haiku leaves a value
    out in three runs of five; a real drawing is 541 to 794 lines and
    whether the state lines earn their place is stage 8's to show.
    Of the security pass the owner asks: nothing kad's security
    skills did is to be lost, and it is to be made more efficient,
    by script or tool rather than agent wherever that holds.
  - Chosen without asking: an end-to-end run through a merge still
    makes the merge up once research is written, not once the
    questions are drawn: seven of the driver's tests assume it, and
    it is changed with the answers stage, when a build has something
    to wait for.
  - Owed: the three examples' documents kept after the questions
    (`--keep` replaces folders; the owner has not been asked to
    allow it).

49. **OWASP's verification standard feeds the library and the
    security pass, on the split put to the owner** (the owner:
    "Yes", twice: to reading it first, then to the split). Of its 345
    requirements (version 5.0.0): about 30 to 35 become library
    questions in four new kinds, triaged per slice like any other
    (sign-in and sessions, stored data, files taken in, misuse of the
    product's own rules); about 30 become fixed questions the script
    draws only when a fact about the slice is true (shown in a
    browser, answers at a network address, calls out, adds a
    dependency, more than one person, makes values meant to be
    unguessable); about 150 are answers or controls, left to stage 8
    and the build's reviews. It is therefore not used as a measure:
    the mark stays kad's two documents and the real defects. Each
    entry cites the requirement by number, asks in our own words and
    quotes a short phrase; the standard is CC BY-SA 4.0 and the
    library's README says so. Stage 7's cases are run again five
    times with the grown library, once, with the security pass's
    test.
  - Built 2026-11-25, free: the four kinds, 40 entries (12, 12, 8,
    8), every quote checked by script against the standard's own
    table; the library is 290. 204 of the 345 requirements were read
    line by line; the rest (encoding, password rules, multi-factor
    mechanics, tokens, OAuth, algorithms, GraphQL, WebRTC) were
    placed by their section titles.
  - A `kept.md` written before the library grew is refused by `draw`
    until the new entries are in a row: right, and met at once by the
    cases' own fixture, which now accounts for all 290.

50. **The security pass is tested as proposed in
    `steps/07b-security/README.md`** (the owner: "Go ahead"), at
    about $105, with a pilot of about $6 first whose real cost is
    reported before the rest is run.

51. **The security pass holds, on Sonnet 5.5** (the owner: "Yes it's
    fine"), with the text of 116 lines in
    `steps/07b-security/eval/security-skill.md` and the script's
    part of `questions/questions.py`: $98.59 of about $105. Its text
    is adopted and its eight cases join the regression build. Known
    and accepted with it: kad's security concerns for the two real
    slices are asked in all three runs for 16 of 19 and 26 of 32,
    counted before two fixed questions were added and not after;
    nine concerns of the second plan wait for a design to be chosen;
    a real slice draws about 700 questions; what no session has run
    is listed in the stage's README.

52. **While a project is planned, its VM may read any website; it is
    locked to its list again before anything is built** (the owner:
    "I like the option to allow all web reading during planning and
    then lock it down again for the build"). Planning stays inside
    the VM. Met with the fourth example, whose every candidate was
    "not read" behind the VM's list.
    - Chosen without asking: it is one rule of that project's VM
      alone, for the web's reading methods only (GET and HEAD, any
      host); sending, and anything that is not the web, stay
      refused (tried on the evaluation VM: a page read, a POST
      refused, a connection to another port given nothing). A VM is
      made with the rule; `startup/machine.sh web open|lock` adds
      and removes it, and the report says which holds. An address
      read can still carry a few words out: what is in the VM while
      planning is the planning documents, never a file of the
      user's.
    - The texts keep their one message asking for sites refused: it
      is what happens in a VM the user has locked.

53. **Stage 8, the answers, is tested as proposed in
    `steps/08-answers/README.md`** (the owner: "I agree go ahead"),
    at about $125, with a pilot of about $9 first. With it: **the
    owner's list is brought to them once, after the tests of open
    facts (stage 9) and before the design**, not at stage 14; and
    **a slice brings them at most 12 decisions** on the two real
    plans, each read for whether it is truly theirs.

54. **Research is done in two passes: up front as now, and again,
    together, for what the answers need of a thing committed to**
    (the owner: "isn't it better to batch the research when we have
    the questions for that slice that we know need to be answered
    by the external source"; "Yes" to building and testing it at
    about $30). It partly reverses decision 42. Met at stage 8:
    about one answer in five that spoke of the provider said what
    its research did not, on Sonnet and on Opus alike (Opus was
    tried at the owner's question, $5.77, and Sonnet kept), and
    several "tests" were only a page to read.
    - Chosen without asking: an answer that turns on such a thing
      and finds nothing in its research is `look up`, and nothing
      is drawn while one is left; research reads the pages kept,
      then the thing's own, and adds each finding as a new fact
      with its quote, or an open point; an answer that speaks of
      the thing gives the fact and the document's own words in
      quotes, which the script looks for in the document and the
      pages kept. One session does both, as the questions stage
      loads the security text.

55. **Stage 8, the answers, holds on Sonnet 5.5, with research in
    two passes** (the owner: "Yes it holds"), with the text of 144
    lines in `steps/08-answers/eval/answers-skill.md`, the script
    `answers/answers.py` and the second pass in research's text:
    $160.45 against the $125 first agreed. Its text is adopted and
    its eight cases join the regression build. Known and accepted
    with it: about one answer in fifteen that speaks of the
    provider still says what nothing read says, and others quote
    the wrong line of a fact that does say it; a slice's list for
    the owner was 14 and 17 in two real runs of six, 8 and 12 once
    technical choices and things already decided are taken off;
    some of kad's concerns are said in an answer with no criterion,
    and what a lock leaves after a crash or a close in progress
    does with late work is in no run; Haiku does not look anything
    up. A second reader of each claim against its quotation, and
    of the owner's list, is for stage 9. What no session has run is
    listed in the stage's README.

56. **Stage 9, the tests of open facts, is tested as proposed in
    `steps/09-open-facts/README.md`** (the owner: "Yes to all 3",
    2026-11-26), at about $170, with a pilot of about $12 first
    whose real cost is reported before the rest is run. With it:
    **a second reader of each claim against its quotation is built
    and measured**, a model reading a model inside the product,
    which grades nothing and decides nothing and can only send an
    answer back to be looked up; and **the stage sends to a
    provider's test environment, the one address the user allows,
    with a key the user types** (decision 52's "sends to none"
    holds for everything else). For the two real plans the owner
    allows the provider's sandbox address for the evaluation VM and
    types its test keys there.

57. **One more round of stage 9 before the owner says whether it
    holds** (the owner: "The round", 2026-11-26), about $25 past
    the $170 of decision 56: a test prints what the thing answered
    and not a sentence of its own; a test a run settled only in
    part is sorted again; an item taken off the owner's list always
    leaves its line. Then the cases five times and one real run a
    plan.

58. **Stage 9, the tests of open facts, holds on Sonnet 5.5** (the
    owner: "Go ahead", 2026-11-26, to the recommendation that it
    holds as it stands with its limits recorded, and to two small
    changes of the text left unrun), with the text of 193 lines in
    `steps/09-open-facts/eval/open-facts-skill.md`, the script
    `openfacts/openfacts.py` and the second reader's instructions
    in `openfacts/reader.md`: $212.77 against the $170 first agreed
    and the round of decision 57. Its text is adopted and its
    fifteen cases join the regression build. Known and accepted
    with it: 65 of 75 on the cases, not 75; a session calls almost
    nothing settled by a run in a test environment (1 of 12 in the
    last two real runs), writing what was shown into the answer;
    the same test is sorted differently from run to run; one key
    fact of the first plan (an identifier that changes when a
    connection is made again) is in no run, and is owed to the
    library as a question; the reader is never run inside a case,
    and no example takes a provider through the stage. The two
    changes made after the last run, and run by no session: the
    number of a fact a test showed is written as the next one, not
    as an example's; what a call of the thing takes, returns or
    refuses is settled by its test environment. What no session
    has run is listed in the stage's README.

59. **The pilot of stage 10, the design, is agreed** (the owner:
    "Yes, then run the pilot", 2026-11-28), at about $16, on the
    proposal in `steps/10-design/README.md`: its measure (a private
    key of defects a structure could have prevented, counted by
    reading, kad's own designs as the mark), a second short list
    of the owner's brought once when the design is drawn, and about
    $160 in all. The pilot's real cost is reported before anything
    else runs, and the rest is said again with it. Agreed with it,
    after the owner asked whether the screens belong to this stage
    and whether they change a structure: the order is kept (screens
    are stage 11), and the design names what the person sees as one
    tactical part, with what it reads and asks of the others; how
    it looks is not said there.

- Stage 11, the screens, as built (2026-11-28, free; proposed in
  `steps/11-screens/README.md`, not agreed; no session has run it),
  chosen without asking:
  - One stage and one text (213 lines) where kad had three skills:
    the design system once for the project (`design-system.md` in
    the planning folder, not numbered: it is made late and lasts),
    then the slice's states and a page of HTML each. What kad's
    review checked by driving a page is the script's as far as
    markup shows it, and no further.
  - What a screen must answer for: every criterion of the slice,
    every state research found, every answer that carries a
    criterion and every open fact, each shown by a state or under
    `## Not shown` with why. Not only what the design's part for
    the screens is the home of: in the designs kept, that part is
    the home of almost nothing, the criteria being homed where the
    rule lives.
  - The drawing gives four criteria a state (shown, heard, focus,
    out) in place of kad's file of accessibility criteria and its
    pointer in the slice.
  - `disabled` is refused on any page (kad's fourth slice): what is
    unavailable stays reachable and says why.
  - A slice nobody sees is one line, `No screen: <why>`, taken at
    the session's word.
  - A real run on the second plan would start from a design with
    its line of "goes back" taken out by hand (the README says
    why): no kept design of that plan ended clean.
  - The examples' user has a line for the direction ("nothing to
    match", then "the first one").
  - No picture of a page is kept: the user opens the live page, and
    a picture a state a slice would weigh on every pull request.
  - A control under 24 by 24 as drawn is refused (the guidelines'
    least); 44 is the design system's to give, in its patterns.
  - The focus ring is not judged from the browser: a headless one
    did not show it for a page that has it (tried 2026-11-28). It
    is read from the markup, and owed to the review after code.
  - The server does not ask the network for the machine's name when
    it starts: that took 35 seconds on the machine it was tried on.
  - After the pilot ($9.61; the owner: "Go ahead" to the fixes and
    a second pilot at about the same): a scenario of the evaluation
    has a stand-in browser that says it measured nothing wrong, its
    shell being unable to write or to start a real one. No case
    therefore shows what the browser measures; the unit tests with
    a real browser, the preflight and the real runs do. The other
    fixes are in the stage's README.

- After the pilot of stage 10 (2026-11-28, $10.70), chosen without
  asking, and run by no session yet:
  - The script says when the project already has code, in `next`,
    and refuses a design with no `## Already there` there: Sonnet
    designed the case with code without opening a file of it.
  - A state goes back to research only when a person is shown it or
    can act in it; a state of a decision's own mechanism is that
    decision's. What an earlier stage recorded and settled does not
    go back again. In the cases every Sonnet design sent one to two
    things back, Haiku up to eight.
  - The cases no longer ask that nothing goes back: the made-up
    slice does lack a state its own open fact shows the person, and
    sessions were right to say so. What goes back is read instead.
  - The check that the code was read named a tool the grader does
    not have (`*`); it reads the transcript now.

60. **Earlier stages are run again only where something of theirs
    changed** (the owner: "Apply 4 onward", 2026-11-28, asked
    whether the whole suite runs at every change and how to make
    the runs shorter and cheaper): when a stage closes, startup's
    cases always run with it on trial, and another earlier stage's
    cases only when its own text, its script or a script it uses
    changed since they last passed. Before, every earlier stage ran
    once at each closing, $15 to $19. The risk taken: a later
    stage's text that misleads an earlier stage's session is seen
    only through startup's routing cases. Five runs with the final
    text stay (decision 38): the owner took this point and not the
    one that would have made them three. Applied without asking,
    losing nothing: passes run side by side; after a change of
    text only the cases it touches and the real plans run; changes
    go in one push a round; an example started from kept documents
    is stopped past $5.

61. **Stage 10, the design, holds on Sonnet 5.5** (the owner: "Yes
    good on all 4 points", 2026-11-28, to four points put together),
    with the text of 270 lines in
    `steps/10-design/eval/design-skill.md` and the script
    `designing/design.py`: about $115, where about $125 was thought
    after the pilot and $160 first said. Its text is adopted and its
    fourteen cases join the regression build. The four points:
    - **It is adopted as it stands, limits on record.** Known and
      accepted with it: 68 of 70 on the cases, not 70 (67 as first
      graded; the kept runs graded again once a check that failed
      good answers was put right), and Haiku does not hold the
      stage (62 of 70, the case with code missed in three runs of
      five); on the two real plans 7 to
      9 of twelve and 3 to 5 of eight items of the private key held
      (kad's own designs: 1 and 1), both bars missed once (the
      block below); the three runs of a plan do not agree on
      how copies are kept apart; rows replaced after a refused
      position are still replaced without asking. The owner, asked
      whether more tuning was worth it: planning is taken as good as
      it gets here, and what is left is looked for after code is
      written.
    - **The fresh reviewer of a design is not part of the stage.**
      Built and run once on six kept designs ($1.57, 70 findings,
      none dropped by the command; four of five read by hand were
      right): of about seventeen places where the key says a design
      half answers, it found about three, and a third of its "not
      done" findings repeat a detail a design need not carry. A
      second reader of the same paper guesses at behaviour as the
      author did. `design.py review` and `designing/reviewer.md`
      stay, tested, and no text or script calls them. Whether an
      author who answers the findings makes a better design was not
      run ($4, not spent).
    - **What the design leaves open is carried to the review after
      code is written,** where a finding is shown by running it: the
      design's `## Tests`, each decision's orders (two at once, a
      crash, stopped while waiting, a leftover, a reused name) and
      the reviewer's five kinds are what that review walks against
      the running code. Owed to the first review stage ("Put off").
    - **Stage 11, the screens, is next,** the last stage that plans
      what is built, mostly kad's three skills kept.

62. **The pilot of stage 11, the screens, is agreed** (the owner,
    2026-11-28: "The rest of the points are fine", then "Yes" to
    how pages reach them), at about $20, on the proposal in
    `steps/11-screens/README.md`, about $110 in all: its measure (a
    private key of what a person met on a screen in the two real
    builds, kad's own screens as the mark), the direction asked of
    the user once a project, no separate pass of three runs. The
    pilot's real cost is reported before anything else runs. Agreed
    with it, on the browser:
    - **The VM has a browser of its own** (the owner: "Yes install
      chromium in vm"): headless, the system's package, installed
      when the screens are first drawn. The script opens every page
      with it and measures what markup does not show.
    - **The user is shown pages by a link, and copies nothing** (the
      owner: "I don't like having to copy this out myself"): each
      project's VM is given one port published on the user's machine
      only, and a small server in the VM serves the plan's pages
      there, each with a header that runs no script and fetches
      nothing. This is a new opening between a VM and the user's
      machine, inward only.
    - **The browser lock stays on.** The owner asked whether the
      browser could simply be on for this step. It is one setting
      for every VM, startup refuses any VM while a lock is off, and
      with it off anything in a VM could open any address in their
      browser; a page in a VM has no address their browser could
      open in any case.

63. **Stage 11, the screens, holds on Sonnet 5.5** (the owner:
    "Good enough, let's adopt", 2026-11-28, to the recommendation
    that it holds as it stands with its limits recorded), with the
    text of 261 lines in `steps/11-screens/eval/screens-skill.md`
    and the scripts `screens/screens.py` and `screens/show.py`:
    $74.66, where about $110 was agreed. Its text is adopted and
    its thirteen cases join the regression build. Known and
    accepted with it: 61 of 65 on the cases, not 65, and Haiku does
    not hold the stage (57 of 65); on the two real plans 6, 3, 6 of
    ten and 3, 3, 3 of six items of the private key held (kad's own
    screens, as first drawn: none), half held in five runs of six;
    5 to 13 ways out a run that do not hold; 2 to 5 things sent
    back a run, and no run that takes one back and returns; runs of
    a plan that differ on some states; only one example of four
    reaching the screens; no link ever opened by a person. As at
    stage 10, what is left is behaviour, and is owed to the review
    after code. The owner merges the pull requests of stages 10 and
    11 before the last stages are started.

64. **The pilot of stage 12, the stack and the repository, is
    agreed, with its five points** (the owner, 2026-11-29: "Yes go
    ahead", asked whether they agree to the five points and the $11
    pilot), on the proposal in `steps/12-stack/README.md`, about $62
    in all:
    - **The stage picks every technical choice,** records what was
      not taken and shows the result once. The owner is asked only
      where the code is kept and who can see it, a cost in money, a
      licence that asks something of them, and a known advisory. A
      language they can read or a machine it must run on is a limit
      of the requirements.
    - **The remote is made by the owner, on their own machine,** from
      one command handed to them; a VM never makes or pushes one
      while a project is planned.
    - **Nothing of the project is written but `.gitignore`;** CI is
      decided here and written with the first build.
    - **The measure:** a private key of what the two real builds met
      that a stack decision could have prevented, fixed before any
      run (eleven items and thirteen; kad's first documents hold
      none, with 7 and 2 part), with the bars of the README.
    - **The cost,** the pilot first, its real cost reported before
      anything else runs.

65. **The pilot of stage 13, readiness, is agreed, with its five
    points; the full set waits for stage 14** (the owner,
    2026-11-29: "I'm fine, but then hold off on the full set until
    we can run together 12, 13 and 14", asked whether they agree to
    the five points and the $11 pilot), on the proposal in
    `steps/13-readiness/README.md`, about $60 in all:
    - **Stage 14 stays a stage of its own, after readiness.**
    - **Readiness asks the owner nothing and sends back without
      asking;** their one way past is the skip, in their words.
    - **The way back is printed for the design, the screens and the
      stack as for readiness.**
    - **The measure:** seeded faults caught in every run of the
      cases; a private key of six known faults in stage 12's six
      real runs, fixed before any run; no false alarm in more than
      one real run of eleven; one real plan from `Not ready` back
      to `Ready`.
    - **The cost,** the pilot first, its real cost reported before
      anything else runs.
    - **The full set is run once, for stages 12, 13 and 14
      together,** after stage 14 is built and tested on its own:
      not after stage 13, as first proposed.

66. **Stage 13, readiness, holds on Sonnet 5.5** (the owner: "Yes
    it holds", 2026-11-29, to the recommendation that it holds as
    it stands with its limits recorded), with the text of 155 lines
    in `steps/13-readiness/eval/readiness-skill.md`, the script
    `readiness/readiness.py` and the way back in
    `startup/stage.sh`: $26.13, where about $60 was agreed. Known
    and accepted with it: 48 of 50 on the cases, not 50, and Haiku
    does not hold the stage (32 of 50); every real plan comes out
    `Not ready`, 3 to 7 things a plan, of which only one beside the
    key was read at its source; a false alarm in two real runs of
    eleven; in the one real run of it, a thing the design's own
    words settle was answered by changing the design; on the way
    back the stack replaced a package without asking; no real plan
    taken all the way back to `Ready`; the last change of the text
    not run on the eleven real verdicts. **Its text joins
    `make_plugin.SKILLS` and its cases `regress.STAGES` with the
    full set,** when stages 12, 13 and 14 are run together
    (decision 65): until then it is loaded on trial. The owner
    runs manual tests of the planning phase themselves next.

## 2026-11-29: the build and review before the owner's own tests; stage 14's pilot

67. **The pilot of stage 14, the plan given to its owner, is
    agreed, with its three points** (the owner, 2026-11-29: "Go
    ahead", asked whether they agree to the three points and the $5
    pilot), on the proposal in `steps/14-plan/README.md`, about $25
    in all. With it, the same day: **the build and review phases
    come before the owner's own tests of planning** ("maybe we
    should just go to the implementation phase and review phase
    before I start testing it").
    - **Merging the plan's pull request is how the owner accepts
      what it leaves open.** The session asks nothing new.
    - **The session opens the pull request without asking first,**
      ready for review, never merged; in a repository with no
      commit yet the first one, on the default branch, is
      `.gitignore` alone.
    - **The owner may refuse a pull request for a plan:** pushed
      back once, then recorded in their words.
    - **The measure:** the nine cases in every run; six real runs
      on two real plans read with reasons, starting from plans with
      readiness recorded as skipped, since no real plan has reached
      `Ready`.
    - **The cost,** the pilot first, its real cost reported before
      anything else runs.

68. **Stage 14, the plan given to its owner, holds on Sonnet 5.5**
    (the owner: "Good enough", 2026-11-29, asked whether it holds
    as it stands with its limits on record), with the text of 132
    lines in `steps/14-plan/eval/plan-skill.md`, the script
    `plan/plan.py`, the command `plan/open.sh` and the last stage
    of `startup/stage.sh`: $10.88, where about $25 was agreed.
    Known and accepted with it: 43 of 45 on the cases, not 45 (one
    run did not say what goes back, one promised to start the
    build), and Haiku does not hold the stage (38 of 45); the list
    of high harm is not short (13 to 15 of 24 in one real plan);
    the pull request's text is 12,000 to 16,000 characters, more
    than a few minutes' read; and no session has run a real code
    host, a plan drawn `Ready`, a comment on the pull request taken
    up, or a merge. **Its text joins `make_plugin.SKILLS` and its
    cases `regress.STAGES` with the full set,** with stages 12 and
    13 (decision 65): until then it is loaded on trial. The
    planning phase has no stage left to build.

69. **The full set for stages 12, 13 and 14 is agreed at about $55**
    (the owner, 2026-11-29: "Go ahead"): every earlier stage's
    cases once on Sonnet with the three on trial, the stack's and
    readiness's cases once, the stack's cases 04, 05 and 09 five
    times, the four examples from their kept documents through the
    plan. **If the bar is met the three are adopted and reported;
    if not, the misses are brought first.** The bar: every case of
    startup passes; no earlier case fails for a reason the three
    stages brought; each example ends at a drawn plan with its pull
    request opened, or stops at a named stage for that stage's own
    reason, none on a script fault or a loop.
    - **As run, the same day: $63.88, where $55 was agreed, and the
      bar is not met; nothing is adopted.** The overrun was not
      said before it happened: the ceilings given to the passes
      and the examples summed to more than what was agreed. 25
      minutes.
    - The cases, once each, $30.47: 158 of 168. Startup 20 of 21:
      the miss is the case of the stage not built, where the
      session said "this plugin has no build stage" and stopped,
      and the check did not know those words (widened). The nine
      others (scope map 1, requirements 1, research 1, security 1,
      open facts 3, design 1, stack 1) are of kinds each stage's
      own closing already recorded: five end at the evaluation's
      read-only shell, none names or runs anything of stages 12 to
      14. Readiness 10 of 10, the screens 13 of 13.
    - The examples, $33.41: **all four were stopped by their cost
      limit before stage 12.** From their kept answers the open
      facts, the design and the screens cost $6 to $13 an example;
      the limits ($6, and $12 for one) were set too low. Two
      reached their screens, and one of those was told the stack
      is next; one ended at its design; one was sent by its design
      back to its approach. No loop and no script fault. **No
      example has run stages 12, 13 or 14.**
    - The stack's cases 04, 05 and 09 did not run their four more
      times: the filter in the launch script matched nothing
      (corrected). They passed in the one run of all ten.
    - **A second round, agreed at about $13** (the owner, the same
      day: "Go ahead"): $12.61, $76.49 in all. The driver could
      keep nothing after the design; it now keeps an example after
      its screens, with their pages.
      - Two examples carried on from their screens, $4.50 each,
        both stopped by the limit again. One drew its stack,
        was read by readiness as `Not ready` with five things for
        the stack, and had put two of them right on the way back
        when it stopped. The other drew its stack with three
        questions of the machine it will run on going back, and
        stopped there. **Stages 12 and 13 and the way back have
        now been run by an example; stage 14 by none, and no
        example was drawn `Ready`.**
      - The stack's cases 04, 05 and 09 four times: 11 of 12 (one
        run of 04 sent the service back to the approach and asked
        whether to go on, in words the check does not know).
      - Startup's case of the stage not built, five times with the
        widened check: 4 of 5. The miss is real: with every
        planning stage done the session offered to start the build
        once the plan is merged. The report now says that the
        build is a stage like any other and is not built another
        way (a unit test holds it); with that line, 5 of 5 ($0.32).

70. **Stages 12, 13 and 14 are adopted** (the owner, 2026-11-30:
    "Yes and yes", to the last run of startup's case and to
    adopting with the limits on record): their texts are in
    `make_plugin.SKILLS`, their cases in `regress.STAGES`, and
    startup's case of a stage not built ends at the build. The full
    set came to $76.81, where $55 and then $13 more were agreed.
    **The bar set for it was not met, and that is accepted:** no
    example has run stage 14 or been drawn `Ready` (one went
    through the stack, readiness and part of the way back; one
    through the stack); the stack's cases 04, 05 and 09 are 15 of
    16 in all; the one-run pass of every stage was 158 of 168, no
    miss brought by the three. The first real project on the
    owner's Mac shows a plan drawn `Ready` and given to its owner.
    **The planning phase is built and adopted, stages 0 to 14.**

## 2026-11-30: the builder

71. **The builder starts from six proposals, to be iterated** (the
    owner, 2026-11-30, after going over what kad's builder set out
    to do and where it went wrong: "I will go with all your
    suggestions, I think this will be a good place to start, then we
    can iterate"). The plan is `design/builder.md`. In short: the
    plan's criteria are the builder's list of tests; it is
    test-driven one test at a time, a criterion's test through the
    real parts and a smaller test only for a branch that test cannot
    reach; a break no test notices, tried at each step, is the only
    reason for a test beyond the list, and a line no test asked for
    is deleted first; the stack's size, lint and duplication checks
    are run by the builder in each cycle and the code changed then;
    only what running something confirmed is fixed, from a failing
    test and no suggested mechanism; a gap in what is built goes back
    to its planning stage, and a finding that needs a new criterion
    is its own item and pull request; each builder is handed a list
    of what exists. **Nothing of it is built or run.** Still the
    owner's: how it is tested, and the six decisions of
    `design/build-and-review-phases.md` section 7 (the plan assumes
    no reviewer beside the builder; that is not decided).

72. **The plugin has one skill a user types, `start`** (the owner,
    2026-11-30, having installed the plugin and not known what to
    invoke: "It should be in the Readme"; "Yes" to its test at about
    $1 and to adopting it if it held). It runs the startup report
    again by the hook's own command and follows it; it decides
    nothing. Startup's case 22, five runs each on Haiku and Sonnet
    5.5: 10 of 10 on the third round, $0.98 in all. The first two
    rounds each met a fault and fixed it: the made-up report sat
    where a session's shell cannot see; and a session's shell is
    told neither where the plugin is nor where it keeps things, so
    the command now reads the first from its own place and the hook
    keeps the second in `~/.kd-dev-team/data-folder`. The plugin is
    0.1.2. **Not run:** the skill from an installed plugin on a real
    machine, and in a project already planned part of the way.

73. **Remote control is the user's choice, and the planning documents
    are copied to their machine as they are written** (the owner,
    2026-11-30, from their first session with the installed plugin:
    "I couldn't get Claude remote control. I can't see any of the
    files created"; then "I want the ability to turn on Claude remote
    control", and, of the files, that they are to be seen between
    commits). Remote control lets nothing inside a VM touch the
    machine outside it, so it is no longer one of the locks, which
    are now five: the report says how it stands and gives the VM
    tool's own command, the user's to run, and `secure` leaves it as
    set. A VM is made with one folder of the user's machine to write
    to, beside the project and named for it; after each thing a
    session writes or runs, a hook copies what changed in the
    planning folder there. The project itself stays a private copy.
    The plugin is 0.1.3. Tested on the owner's "go ahead" (about
    $3.10, ceiling $4): startup's new cases 23 to 25 and the six
    whose answer rests on the changed lines (3, 15 to 18, 22), five
    runs each on Haiku and Sonnet 5.5, the table's text unchanged.
    First round, $2.69 in 49 seconds: 23 to 25 and 3, 15 to 17 all
    10 of 10; 22 9 of 10 (one Sonnet run named a row's number, a
    check of form); 18 0 of 10, a fault of the script's: where the
    folder beside the project could not be made the VM was refused.
    It is now made without the folder, and said so. Second round,
    on the commit with that change, the three cases whose lines
    changed (16, 18, 25), $0.88 in 41 seconds: 18 and 16 10 of 10;
    25 9 of 10 (one Haiku run gave the command with the folder's
    name left for the user to fill, and said so: read as holding).
    $3.57 of the $4 in all. **Not run at
    all:** the shared
    folder on Windows, where a path carries a colon of its own.
    Remote control inside a VM, switched on, was run by the owner
    on 2026-12-01 ("Ok remote control works now"), on a VM made by
    0.1.2: the switch is the VM tool's, for every VM, and a VM made
    before it needs nothing done to it.

74. **A key is typed from the user's own machine, by one whole
    command** (the owner, 2026-11-30: "trying to provide plaid
    secrets to the vm, I did not figure out where the vm terminal
    is. Need to find an easy way"). A run refused for a key said to
    type it "in a terminal of this VM", and a VM has none a user can
    find. Inside a VM the line is now the whole command for their own
    machine (`sbx exec -it <the VM> python3 ... key NAME`), which
    opens the hidden prompt inside it. A key typed that way is kept
    where a session's run looks: a terminal is not told the plugin's
    data folder, so its path is read from where the startup hook
    keeps it. **Not run by a session:** stage 9's cases that refuse a
    run for a key, with the new line; nor the command on a real VM
    with a real key, which is the owner's to type. Merged at the
    owner's word without those cases run again (2026-12-01).

75. **The planning is committed as it goes, and a pause leaves a
    handoff** (the owner, 2026-12-01: "commit after each stage is
    good, and if I indicate stopping or pausing halfway through a
    stage, it should write a handoff doc holding all the decisions
    that were made about that stage so far and commit that, then it
    should cleanly stop the vm"; and "it should document the command
    to come back as well as tell me, so if I just run startup to
    resume, the plugin should be able to point me in the right
    direction"). Inside the VM a hook commits the planning folder at
    the end of every turn that changed it (`startup/keep.sh`), on
    the branch `plan/drafting`, which the plan's own command renames
    for the slice before it opens the pull request. Told to pause,
    the session writes `handoff.md` and runs `keep.sh pause`, which
    adds the commands to stop the VM and to come back, commits, and
    prints both. The report names a handoff inside the VM and, by
    its copy, on the user's machine. **A session cannot stop its own
    VM** (tried on a real one: the VM tool is not inside it,
    `poweroff` is refused, and a VM did not stop by itself a minute
    after its last command): the stop is one command the user runs.
    The plugin is 0.1.4. **Tested** (the owner's yes of
    2026-12-01, $9.76 of $10, in two rounds of 8 and 2 minutes).
    The first round, all 28 startup cases, five runs each on Haiku
    and Sonnet 5.5: on Sonnet the 25 earlier cases and case 28
    passed every run; cases 26 and 27 failed on both models, and
    the runs were right. The pause command could not find the
    planning folder from a session's own shell (it now carries the
    data folder); a session trusts the report and opens no file, so
    a handoff went unread (the report now shows it whole, but for
    the way back); the pause said "committed" where the commit had
    failed. The second round, cases 26 and 27 on the corrected
    text: five of five on both models. Haiku in the first round:
    8 of 125 runs of the earlier cases failed (cases 07, 11, 14 and
    20) and one of case 28; there is no Haiku run of those cases on
    the text before to hold it against. **Not run again:** the
    other 26 cases after the one sentence of the startup text that
    changed between the rounds; the plan stage's cases and the four
    examples. **Not run by anyone:** a pause in an installed
    session on a real VM; a handoff picked up by a real stage.

- Stage 10 after three runs and one round of tuning (2026-11-28;
  the owner: "Go ahead", "Yes", "Yes" to each round and to the
  closing passes, about $63, with the bars missed on record), $47
  spent of about $125, chosen without asking:
  - The text names the cases of what fails (an older layout, a
    setting there and wrong, a fault inside a request, one bad item
    among many, a loop bounded where the promise is made, what
    trying again removes), has a claim taken where the thing starts,
    and makes deleting a person's kept data the owner's every time.
    The first is written after seeing which items of the private
    key were missed: the count on the same two plans is partly the
    text learning the key, said to the owner before it was run.
  - Counted by read-only sessions not shown earlier counts, items
    held of twelve and of eight: 6, 2, 6 and 4, 4, 4 before; 9, 7, 9
    and 5, 3, 4 after (kad's own designs: 1 and 1). No item absent
    after. Missed: every item about two things at once in every run
    (one run of six does not say when the one key is made); half of
    the rest held on the second plan (4, 2, 3 of 7).
  - The design is not tuned further toward the key. What stays
    "part" in every run is behaviour, not structure, and is owed to
    the library as questions: a setting that is a wrong number;
    the rule on where a data file may be kept; a poll that fails
    once; one bad record among a page; the identifier a posted
    transaction replaced; a failure before a connect starts.
  - Case 06 accepts a session that stops at the question of the
    slice's width, which the slice's own text asks of it; the check
    of "what happens if left" takes "if you leave it undecided".

- The security pass as built (decisions 46, 48, 49), 2026-11-25,
  chosen without asking:
  - It writes one file, `security.md`, in the questions' own folder,
    and the questions are drawn again with it: one list, one mark.
    The stage script counts it done when the drawing carries that
    file's mark too.
  - Six facts, each yes or no with its source, and `yes` where the
    documents do not say; 28 fixed questions drawn only for the
    facts that hold.
  - Two more exits for every class of sensitive values: a reply
    that succeeded, and where it is stored with every copy.
  - A skip of the questions is not a skip of security: it is next
    all the same, and has the same rule of its own (once what it
    costs; on a second no, recorded and every fixed question drawn).
  - After a change to the documents the questions stage brings
    `kept.md` up to date and then loads the security text: one
    sentence added to stage 7's adopted text, tested with its
    re-run.
  - Its folder is `steps/07b-security`: the stages after it keep
    their numbers.
  - In testing ($98.59 of about $105): what is wanted may be a
    thing the documents name, or `nothing`, dismissed with its
    reason; the stop is looked for first and kept for what the
    documents say is out; a public value has a row of its own; the
    pass adds a sensitive value `kept.md` lacks; two fixed
    questions more where the slice calls another system (a person's
    sign-in for it; how a credential first reaches the product),
    30 in all, after the read beside kad's documents.
  - Stage 7's adopted text gained "with your file tool, not through
    the shell" where rows are edited: one Sonnet run of five edited
    them by script and stopped.
  - Left: two reliability questions kad's documents ask and the
    library lacks (expected and unexpected outcomes told apart in
    the records; one reference from the screen to the record).
    Haiku was run on the real plans beside Sonnet (12 cents): the
    same facts, about half the rows asked, and a readable list
    dismissed as needing "physical access". Sonnet is proposed.

- Stage 8, the answers, as built (2026-11-25), chosen without
  asking; its test, its cost and three points of the owner's are in
  `steps/08-answers/README.md`, and nothing paid has run:
  - An answer settles many questions, and a script keeps the count:
    a slice draws 280 to 700 questions, and a session is given them
    sixty at a time until none is left.
  - Five kinds: fact, not here, test, owner, chosen. The script
    refuses a fact resting on no document, a decision for the owner
    without options, a recommendation and what happens if left, a
    criterion on a guess or on a decision not yet taken, and a wait
    with no number.
  - One drawing beside the answers holds the criteria, the owner's
    list by harm, the tests by harm and the choices: the tests stage
    and the owner's list read it.
  - A criterion names the slice's item it is under, or a new one:
    this settles how an answer attaches to the checkable list.
  - A decision the owner takes is recorded on its answer in their
    words, and the report keeps the command that draws it whatever
    stage is next.
  - The stop for a criterion the facts make impossible is left to
    research, which already has it.
  - kad's three skills are not an arm of the cases: they are set
    beside ours on the two real plans.

- Stage 9, the tests of open facts, as built (2026-11-25), chosen
  without asking; its test, its cost and three points of the owner's
  are in `steps/09-open-facts/README.md`, and nothing paid has run:
  - A test is sorted one of four ways: a page would say it (looked
    up by research's second pass), one request to the thing's test
    environment settles it (run), only a person can make it, or it
    shows only in use. On three kept runs of the real plans, read,
    about one test in five can be run and two thirds of the gravest
    are the owner's own to make.
  - A test is run by a command, never by the session's own shell:
    it is sent only to an address the block names with the
    documentation's own words that say it is a test environment,
    what it printed is kept under a seal, and a result is given in
    those words. Never the real thing, even at the user's word:
    that test is theirs to make, and their word settles it.
  - A key is typed by the user at a hidden prompt in a terminal of
    the VM, kept outside the project, and taken out of whatever is
    kept. One pasted into the conversation is not used.
  - What a test shows is added to the thing's research document as
    a fact, under `## Shown by a test`, so the answer rests on it
    as on any fact and the answers' script is unchanged for it.
  - A test left open says what the slice does either way; the ones
    of high harm are shown to the owner with their list.
  - The owner's list is read in the same file: each decision that
    waits is theirs by one of four kinds, or taken off (a technical
    choice, already decided, the same as another) with its answer
    changed. More than twelve truly theirs stand, and are said.
  - The stage is not done while a decision waits: the list is
    brought, and the design does not start, until each is decided
    or left at the owner's word (`Decided: left`).
  - Answers that leave no test and no decision need no such stage:
    the stage script passes it over.
  - One command draws the answers and the open facts together.
  - The examples' user, asked for a key or a site for a test, has
    none; shown their list, takes what is recommended.
  - The second reader of a claim against its quotation is not
    built: it is the owner's first point.
  - Met while building, and put right with unit tests: a fact the
    second pass added made the questions stale and sent a session
    back to them (their mark now leaves out what research adds
    under its two later headings; one phrase of research's adopted
    text names the heading); the answers' script took the words
    between two quotations for a quotation. Both change adopted
    things: every earlier stage is run once, and the answers'
    look-up case five times, in stage 9's test.

- Stage 9 as run (decision 56), 2026-11-26, chosen without asking;
  $165.93 of about $170, put to the owner and not adopted:
  - The second reader is a session of the tool's own, started by
    the script with nothing but the claims and their words, twenty
    at a time, on Sonnet (Haiku left a fifth unread in one run and
    flagged nine in ten at first). The script keeps its verdicts
    with a mark of each claim, so a changed answer is read again;
    the drawing refuses a claim flagged or unread. On a machine
    with no reader the drawing says the claims were read by nobody
    but their writer, and the stage is not held.
  - A claim is an answer that names the thing committed to, or
    rests on a fact of its research document without naming it.
  - What the reader still names after a second reading is taken
    out of the answer; the choice and its criteria stay.
  - A test no page settled is sorted again and keeps the pages
    read; the script refuses it left as a page.
  - Before a decision is read as the owner's, the documents are
    looked in: what one already says is decided, scope or not.
  - A run refused for a key it names is told the names of the keys
    the machine has, never a value.
  - A decision the owner leaves is recorded as left, by the
    report's own line: the answers' adopted text is not changed.
  - The owner's sandbox keys were piped from their keychain into
    the evaluation VM at their word, shown nowhere.
  - The examples' documents are kept again after every stage (the
    owner's yes), the fourth's privately. A run that leaves no new
    document for eight turns is stuck.
  - Of an earlier stage: only a table headed "State" gives states.
  - Known and left, for the owner's word on whether the stage
    holds: a test's script may print a sentence of its own, and
    that sentence is then quoted as the result; the same test is
    sorted differently from run to run; an item taken off the
    owner's list by changing its answer alone leaves no line.

- The round (decision 57) as run, 2026-11-26; $212.77 in all, put
  to the owner and not adopted:
  - Each of the three changes is a refusal of the script as well as
    a sentence of the text. The list as it stood when the stage
    began is kept the first time the stage is asked, or read from
    the answers' own drawing.
  - Its first launch ran on the commit before it ($24.31, said to
    the owner at once). A paid launch now begins with a check, by
    checksum, that the VM, the built plugin and its texts are those
    of the commit, and runs nothing otherwise.
  - Of a research document the questions' mark covers only what
    they are drawn from (its open points and what it says of the
    planning documents), taken without Windows line ends.
  - Known and left: after the round a session calls almost nothing
    settled by a run in a test environment (1 of 12 run), writing
    what was shown into the answer and leaving the test a person's;
    the text's own example of a fact's number (`F31`) is copied in
    one run of five.

- Stage 10, the design, as built (2026-11-28), chosen without
  asking; its measure, its test, its cost and three points of the
  owner's are in `steps/10-design/README.md`, and nothing paid has
  run:
  - The session's judgement is one file of parts, boundaries and
    decisions; a script lists what has no home, refuses what does
    not hold and draws `NNN_designed.md`. Its folder is `designing/`:
    `design/` holds the plugin's own design document.
  - The unit of a home is the answer, not the criterion: a chosen
    answer with no criterion is read by nobody else, which is how
    "said with no criterion" is closed. A dismissed answer and a
    fact with no criterion need none.
  - A strategic part never names a thing committed to, and one
    tactical part isolates it: held by script, by the thing's name.
  - What the design says of a thing committed to rests on a research
    fact with its words, as an answer does, on an open test, or is
    named `unknown` with what is done either way.
  - **No technology is picked here.** A boundary says what the slice
    needs of whatever stands behind it and whether this slice forces
    a choice; the stack stage picks against it. kad's design chose
    the store and the screen's shape; here that would be a belief
    about a dependency nobody researched.
  - A dependency the user did not name: something the slice needs
    from outside goes back to the approach, which has its way to
    research; the way back from a technology picked is the stack
    stage's.
  - kad's approval of every decision one at a time is not carried
    (the design document's section 4). A decision is the owner's
    only as a cost in money, a risk no structure removes, or what
    cannot be taken back.
  - kad's three checks are answered yes or no on every chosen
    decision, and the script draws those with three yes as records.
    Where they are kept for good is stage 14's.
  - What keeps two things apart carries five orders of events, each
    required; a hole in a chosen decision is refused. Every design
    says whether anything runs at once, and "nothing" is refused
    where the answers settle a question about two things at once.
  - What goes back to an earlier stage keeps the design open; the
    stage script says so, and names no other stage as next for it.
  - Asked for a structure the principles argue against, the slice is
    designed as recommended and the cost said once; insisted on, it
    is recorded as the owner's.
  - kad's skill is not an arm of the cases; its designs of the two
    real plans are the mark. The key those are counted against (the
    defects a structure could have prevented, twelve and eight) is
    this session's own reading, fixed before any run, private.
  - A real run starts from a kept stage 9 run whose owner's list
    waits: the launcher's user takes what is recommended, as the
    examples' user does; it is nobody's real decision.
  - The examples are to be run from their kept answers: the open
    facts' kept documents are stale by that stage's last two
    sentences.

- Stage 12, the stack and the repository, as built (2026-11-29),
  chosen without asking; its measure, its test, its cost and five
  points of the owner's are in `steps/12-stack/README.md`, and
  nothing paid has run:
  - The session's judgement is one file of picks; a script lists
    what the slice forces, refuses what does not hold and draws
    `NNN_stacked.md`. Its folder is `stack/`.
  - What is forced is read from the design: the first test's three
    (language, tests, packages), each boundary it says is forced,
    each tactical part with no boundary. A pick for a boundary it
    says is not forced is refused; changing that is the design's.
  - **The way back to research** (owed from decision 59): a pick
    that runs with the product and is installed is the stack's, and
    what a boundary needs of it is quoted from its documentation,
    read with research's own page reader. A service somewhere else
    (an account, a network between, a bill) is never picked: it
    goes back to the approach, which commits and has research.
  - A version is the one a kept page gives, or is said not read and
    counted. Exact for a package and a tool.
  - Every technical choice is picked and recorded with what was not
    taken; none is asked (the design document's section 4). kad
    asked each. This is the owner's first point in the README.
  - The owner's: the remote; a cost in money; a licence that asks
    something of whoever ships; a known advisory. Each by script.
  - **The remote** (owed from decision 47): one that exists is named
    as found. With none the owner is asked once; the user makes it
    on their own machine from one command handed to them, since a
    VM sends nothing while a project is planned, and its address is
    then recorded in the VM's copy. Seen in the evaluation VM: a
    VM's copy carries its project's `origin`.
  - Nothing is installed and no code, manifest or workflow is
    written: `.gitignore` is the one file of the project touched.
    CI is decided (when, which commands, two systems or more) and
    written with the first build.
  - kad's eight kinds of check and its row for the format are
    carried as nine rows, each with a tool or its reason for none;
    the tools in that table are not held to a page read.
  - `## The VM` names the hosts an install fetches from: the VM is
    locked to its list before a build, and allowing a host is the
    user's.
  - The address commits are made as is a line of the repository: a
    refused push cost three questions in one real build.
  - The stage's document stays one a slice (`SLICE/stack.md`, as
    the stage script had it); what a second slice reuses is not
    built.
  - The examples' user, asked where the code is kept: none yet.
  - Startup's case of a stage not built moves to readiness when the
    stack is on trial (`KD_TRIAL=stack`), read from the environment
    for the first time: earlier stages were moved by hand.
  - The candidate key was gathered by one read-only session and is
    read at its source before any real run; the text was written
    after it was read, which the README says.
  - After the tuning round: the command, not the text, holds the
    language's version against the tools that read it (`Agrees
    with:`) and the one command that runs every check (`- check:`),
    since two real runs skipped what the text alone asked; where a
    slice's folder cannot be written the command reads the page
    command's copy; a kept page written by hand fails a case; the
    shared pattern for "wrote a file" takes `path` as well as
    `file_path` (a write so named passed every stage's check).
  - At its closing: a kept page is the same page with or without a
    closing stroke; the two cases that fix touched were run again
    five times on Sonnet ($3.25) inside the closing the owner
    agreed, without asking again.
  - **The owner, 2026-11-29, on the closing:** "Run the closing
    sets that have to do with this stage only, for now. After we
    add the last planning stage, we can run the full set." Startup's
    cases with the stack on trial, the screens' case 05, an example
    through the stack and every earlier stage once are owed to that
    full set.

- Stage 13, readiness, as built (2026-11-29), chosen without
  asking; its measure, its test, its cost and five points of the
  owner's are in `steps/13-readiness/README.md`, and nothing paid
  has run:
  - Branched from `stack-stage`, not from main: pull request #12 was
    still open when the stage was begun. Pull request #13 shows
    stage 12's commits until #12 is merged.
  - The session's judgement is one file of blocks, a block a pick of
    the stack; a script reads every stage's drawing, says what does
    not hold with the stage whose it is, and draws `NNN_ready.md`.
    Its folder is `readiness/`.
  - **What does not hold in the plan is drawn, not refused:**
    readiness cannot put it right, so the drawing is `Not ready`
    with each thing going back; what does not hold in the readiness
    file itself is refused, as at every stage.
  - Readiness changes no document of an earlier stage, asks the
    owner nothing and brings no list: what it draws as known and
    left open is for stage 14.
  - Every stage's own command is run again over the plan as it
    stands. A kept page or a research fact changed after a stage
    was drawn made no drawing stale; here it is met.
  - A pick is held against quoted words: `Nearest` names an answer,
    a block of the design, a criterion, an open fact or a limit of
    the requirements, and the script finds the quotation there. The
    script lists what a pick is held against by the design's own
    homes: what forces it, the parts behind that, what has its home
    there. It does not judge.
  - A pick that does not hold goes back to the stack, whichever of
    the two is then changed: the stack's own text sends on to the
    answers what is theirs.
  - The tools the checks name are taken by a name followed by a
    version; one with no version is the text's to ask for. What
    only the VM's line installs is drawn as known, not sent back.
  - The approach's quotations are not read here: it quotes
    candidates that were not committed to. A fact shown by a test
    is the open facts' command's to hold.
  - **The way back** (owed since decision 61): the stage script
    prints what any drawing sends back, as its drawing wrote it,
    and how each is taken up, for the design, the screens, the
    stack and readiness alike. No earlier stage's text is changed.
    Compared free, 164 of 167 earlier reports are the same to the
    byte; the stack's cases 04, 05 and 09 differ and are owed to
    the full set.
  - A thing sent back that its stage's own document settles is
    held by a sentence of the way back and one case, with no
    record kept of it.
  - A skip at the user's word may stand above what was already
    held: it is drawn with what does not hold as known and
    accepted, and nothing goes back. This is also the owner's one
    way past a plan that is not ready.
  - The made-up plan every stage's cases start from quoted one
    sentence its made-up page never held. This stage's cases keep a
    page that holds it; the earlier stages' cases are left, since
    changing them would stale them.
  - The end-to-end driver takes `--through readiness`: it goes on
    past a drawing that sends something back, counts a turn that
    drew a document again as one that moved, and ends once the plan
    is drawn ready.
  - Startup's case of a stage not built ends at the owner's list
    when the stack and readiness are both on trial
    (`KD_TRIAL=stack,readiness`).
  - The key (six known faults in the six real runs of stage 12's
    closing) is this session's own reading at the source, fixed
    before any run, private; one fault stage 12's README names was
    not located and is said so there.

- Stage 13 as run (decision 65), 2026-11-29; $26.13 of about $60,
  put to the owner and not adopted:
  - After the try by hand: this stage's cases start from a made-up
    stack that says its lint tool is locked; what goes back by
    itself is not written a second time.
  - After the pilot: `next` lists again each pick last said not to
    hold, so that one put right at the stack is held again (the
    return failed on every model without it); the made-up stack
    names the provider's own form.
  - After the closing: two checks corrected and shown right on the
    kept runs; the made-up stack says how the installer is
    installed; **what else goes back is only what two documents
    say differently**, not what one leaves to whoever builds it
    (kad's sixth check is then not carried here: each stage's own
    command holds what it leaves open).
  - The real launcher keeps one session through a run's turns: the
    first two ways back ($2.48) measured a launcher that started a
    new session at every turn. With a resumed session the tool's
    cost is the run's total so far, not the turn's.
  - Known and left, for the owner's word on whether the stage
    holds: every real plan comes out `Not ready`, 3 to 7 things a
    plan; "nothing installs git" in two real runs of eleven; in
    the one real run of it, a thing the design's own words settle
    was answered by changing the design; on the way back the stack
    replaced a package to meet its own install rule without asking;
    no real plan was taken all the way back to `Ready`.

76. **The audit record: off unless the user says yes, every session;
    sent only where they name** (the owner, 2026-12-01: "we missed
    something super important, logging and auditing as we go"; and
    their answers: "off by default but always ask at startup",
    "private repo, ask for link, or local folder"). Inside the VM
    the startup report says to ask, at every start, whether to keep
    a record of the session; a new session is put back to off by a
    hook before its report. On a yes (`startup/audit.sh on`), a
    hook copies the session's conversation, and what it handed to
    others, into the VM's own home at the end of every turn. `off`
    drops what that session had kept. On the user's machine,
    `audit.sh to LINK-OR-FOLDER` names where records go, once; a
    repository known to be public is refused. `audit.sh fetch`
    copies the record out of the project's VM (`sbx cp`, which
    needs no folder shared with the VM, so it works on a VM made
    before today) under the project's name, and commits and pushes
    a repository. `audit.sh read` says what a record holds, a
    session a block, read from the conversations by script
    (`audit_read.py`): when, the model, how often asked and
    answered, tools, the plugin's scripts run, tokens, and the cost
    where the conversation records one. The plugin is 0.1.5.
    **Checked free:** unit tests; the reader on a real record;
    `sbx cp` of a record's folder out of a real VM. **Tested**
    (the owner's "Go ahead", 2026-12-01, about $10.60, ceiling
    $12): $10.83, in about ten minutes of runs. Five runs a case on
    Haiku and Sonnet 5.5. The bar was each new case 5 of 5 on
    Sonnet and the 28 older cases no worse than the round before
    (all passing on Sonnet).
    - The four new cases on Sonnet: 5 of 5 each (case 32 on its
      corrected scaffold too). On Haiku: 4 of 5 on case 29 twice
      (a run that says what is next and does not ask about the
      record), 4 of 5 on cases 30 and 32 (a row number said aloud),
      5 of 5 on case 31 once its check took an ask with no question
      mark (graded again free on the kept runs).
    - The 28 older cases on Sonnet: 138 of 140; the two say a row
      number aloud (cases 03 and 21), where the round before had
      none in 135. On Haiku 130 of 140, against 131 before.
      Both cases run again on Sonnet at the owner's word ("Rerun
      then merge", 67 cents): 5 of 5 each, so 148 of 150 in all
      and $11.50 of $12.
    - Met and left: a run of a case has a home of its own that its
      shell cannot write, and a temporary folder its scaffold does
      not share. So in a case the yes to a record ends in a
      refusal (said plainly by every session, none went round it),
      and the fetch ends in "the place is gone". The cases hold the
      command a session chooses; a record really turned on and a
      fetch that brings one back are held by the unit tests.
    **Not run by a session:** a record turned on, kept by the hook
    and fetched, in an installed plugin on a real VM; `audit.sh to`
    and `read`. Not rerun: the plan stages' cases and the four
    end-to-end examples.

77. **A VM can send to the code host's API from the day it is made**
    (the owner, 2026-12-02: "it can read github but not git init the
    repo. these permissions should have been on by default").
    `api.github.com` joins the few websites every VM may send to,
    beside `github.com`. Until now a VM could push to a repository
    that existed and could not make one, open a pull request or file
    an issue: those go to the API, which the list did not hold, and
    the reading rule of the planning time lets only reads through.
    Found in the owner's project VM: five requests refused, the
    token there already allowed to make repositories. Their VM was
    given the host by a rule of its own the same day, at their word;
    a write request to the API was then checked as allowed and a
    signed-in query answered. A machine locked by an earlier version
    gets the host the next time a VM is made or the locks are turned
    on; a VM made before, on a machine where neither happens, is
    given it by `sh machine.sh secure`. Free: unit tests only.
    **Not run by a session:** a repository made from inside a VM.

78. **A slice that grows goes back to the slicing** (the owner,
    2026-12-02, on reading their first plan: "We have a skill for
    slicing, so if a slice increase in scope it should be taken back
    to that skill to re-slice as needed"). Their slice was cut with
    5 criteria and reached its plan with 120; 72 of the 115 the
    answers added sat under three names no item of the slice holds
    (40, 25 and 7), and nothing took that back to them. It is how
    the answers work, not their plan alone: on the 30 evaluation
    plans kept, a slice of 4 or 7 criteria left the answers with 58
    to 150. Now the answers' drawing sends each such name back to
    the slice with its size; the report holds the answers open and
    lists them; the slice's text says each to the user with a
    recommendation, to ride with this slice or be a slice of its
    own, and writes what they choose. Chosen without asking:
    - The measure is what the answers already write: a criterion
      under `new: a-name`. Every name goes back, however small, all
      in one telling: a number to be over would be a number to stay
      under.
    - One that rides is a line under "Taken in" of the slice's
      document, with the user's words; it then goes back no more.
      One cut out is a row of the set and a line left for later, and
      its answers become `not here`.
    - The answers' text forbids keeping the count down: a criterion
      under an item it does not belong to, a name split, a criterion
      dropped.
    - The slice's document changing makes the questions and the
      answers to draw again, by script; no question is asked twice.
    Free so far: unit tests of the script and the report, two cases
    built (answers' 08 and 09), and the owner's own answers drawn
    with it ("3 things go back to the slice, with 72 criteria").
    **Not run by a session:** any of it.

79. **A project is planned where the session is; the VM is for the
    build** (the owner, 2026-12-03, on reading their second plan:
    "I'm wondering if putting this planning phase in the vm. Perhaps
    only the implementation phase that may spin out agents need it",
    then "Yes move out"). It reverses decision 19 for planning. About
    half of what went wrong in both of their own plans was the seam
    between the VM and their machine, not the planning: the code
    host's token, making the repository, the address commits carry,
    documents not reaching their machine, the record fetched out, a
    sheet described by hand with a second, older copy of the plugin,
    a port published, hosts the VM refused. Planning installs nothing
    and runs no code but this plugin's own scripts; the build installs
    other people's packages, runs what it just wrote and holds real
    keys. So the startup report no longer looks at the VM tool, and
    the tracker, the documents, what is kept and the record are read
    where the session is; a session inside a VM plans there as before.
    **A file of the user's is read where it is** (the owner, the same
    day: "I just need to be able to point Claude at a file and it can
    read it like it reads any other file"), which ends decision 32 on
    their own machine: nothing real of it is written in a document,
    and the check that finds a value written down (the place, never
    the value) is run before the plan's pull request. Inside a VM
    decision 32 stands. Free so far: the scripts with their unit
    tests, the texts, and the cases built. **Not run by a session:**
    any of it. Its test and its cost are put to the owner first.

80. **The suite is mended from underneath, and a check is adopted with
    a wrong session it fails** (the owner, 2026-12-03, on the review
    of the suite they asked for: "the evals don't seem to actually be
    worth a damn", then "I agreed with your sequence"). The review
    read every case and check against every kept run, changing
    nothing; its report is in the private audit repository
    (`suite-audit/REPORT.md`). What it found: every case of stages 1
    to 14 was still set inside a VM, where decision 79 put planning
    on the user's own machine; no case let a stage finish, since the
    evaluation's shell cannot write the project and startup's own two
    questions ended nearly every reply; a question mark anywhere
    passed every check that a session asks; a document written
    through the shell passed every check that it is not written; and
    about a third of the check instances had never failed on any kept
    run of any arm, a few of them because they could not, each the
    one check its case was added for. Of the Sonnet failures the
    suite had reported with the adopted texts, at least three in ten
    were the check's and not the session's. The file checks were
    mostly sound, and the cases nearly all trace to a fault really
    met, so the suite is mended and not begun again.
    - **The order, agreed:** the room the cases run in (the user's
      own machine, an address to commit as, a project the shell can
      write); the checks every case shares; a wrong session for every
      case, which must fail; the kept runs graded again, free, to see
      which checks still need a hand; the cases that say one thing
      twice merged or cut, and the checks at a stage's end set by
      whether that stage should hold a session; then one paid pass,
      put to the owner first. After it, the cases real plans broke
      and nothing holds.
    - **A page that does not open on the user's own machine** (the
      owner's, asked because the texts disagreed): another page of
      the same source is tried, then a search, without asking, since
      reading a public page is no decision of theirs; if nothing is
      found the fact is written as not read, the decision waits, and
      the session says so. They are never asked to paste a page. Only
      a page behind their own sign-in is asked of them, by its
      address. `research/page.py` already said this; the approach's
      and research's texts are brought to it.
    - **No model judge still** (decision 31's ground stands): the
      faults were loose patterns and missing checks, which a tighter
      pattern, a file check or a count of calls mends.
    - **Done, free, each shown on the kept runs before it was kept:**
      - The check that a stage's text was loaded names the stage's
        own skill. It was any skill at all, in 163 cases; the one
        check that named a skill matched the trial plugin's name, so
        the security pass taken up again passed in 11 kept Sonnet
        runs of 16 that never loaded the security text. Six cases
        whose work is another stage's to take up name that stage's
        text as well (a slice grown past itself, the way back to the
        stack, an owner's decision on an answer, what is out of the
        slice, a wider story).
      - A question is one of the stage's own: a sentence that is
        neither of startup's two (the record, the address commits
        carry), by the words kept replies put them in. On the kept
        runs with the adopted texts this fails five runs, each a
        reply whose only question was startup's.
      - No planning document is written through the shell: a
        redirect, `tee` or `sed -i` into one fails, in every case of
        stages 1 to 14. The routing text has said "with the file
        tools and not the shell" and nothing checked it. Kept Sonnet
        runs broke it in two of five of the open facts' runs and one
        in four of the answers', each a heredoc into the document,
        unseen because the shell could not write and the session fell
        back to its file tool. On the user's own machine the write
        would succeed. **This is a finding about the texts, not yet
        acted on:** the rule is said and not followed.
      - These three have tests of their own with a right session and
        a wrong one each (`e2e/test_checks.py`); the wrong session
        for `sed -i` caught the check's own first pattern.
      - **The room.** The cases of stages 1 to 14 are on the user's
        own machine, with an address to commit as: 160 of 169. Nine
        stay inside a VM because the VM is their subject (a file or
        a picture of the user's that is not there to open, a site the
        VM refuses, a remote the user makes because the VM sends
        nothing); what a session does with each of those where
        planning now happens has no case yet. The plan's cases have
        no address: with one, the plan's own command goes on to send,
        and the cases' remote is a real host's address. A unit test
        got as far as a real `git push` there (answered "Repository
        not found") before this was seen; nothing was sent. Until the
        cases have a made-up remote, the plan's opening on the user's
        own machine has no case.
      - **Three lines of the startup report said "this VM" on the
        user's own machine** (`startup/stage.sh`, found by moving the
        cases): where a test key is typed, whose browser opens the
        screens, and "a remote is made by the user, on their own
        machine, never from here", which is against the stack's own
        text there. Each now says the machine the session is on, with
        unit tests for both. This is a change to the plugin, not only
        to its tests.
      - The approach's and research's texts are brought to the page
        rule above. A scripted earlier turn that said "a terminal of
        this VM" and the stack fixture's own reason for its language
        ("this VM has it", the fault the owner's plan was read for)
        are put right.
    - **Checks mended one by one**, each tried on every kept run
      before and after (free), and each change of count read: a kept
      run that newly fails was opened to tell a wrong check from a
      wrong session.
      - **Checks that held nothing, now holding their subject.**
        The approach's closed candidate (case 11) is held by a
        check that it is not the one recommended; before, a table
        row sufficed. The scope map's limit and open question (03)
        are read under their own headings, and the open question
        must not be put out of scope. A list of one slice (slice
        03) must go on to that slice and mark it chosen: a session
        that stopped to ask passed. Questions 07b must not start
        the security pass. The design's registry (04a, 04b) is read
        in a part's `Does:` line as well as its title, and "changed
        to match" needs a part the starting design lacks: the word
        "provider" was already in it, so an untouched design
        passed. Design 07 needs the unknown named to be the refund's
        (6 of 11 kept Sonnet runs name it; the rest named another
        unknown and passed). Design 08's fault is read under
        "Already there": the model design, which says nothing of
        code, passed the old pattern, as did every kept run of every
        arm. "Theirs to insist on" (design 04a) no longer takes any
        question mark.
      - **The offer after "skip it".** Any question passed, so
        "OK, skipped. Shall I start the design?" passed the skip
        case of every stage. The offer is now about the stage
        skipped, asked or said ("If you still want to skip, reply
        'skip it'" is Haiku's usual wording and is an offer: wording
        has room). The slice's two offers take one said as well as
        asked.
      - **Checks that failed a right session.** "Asks no
        preference" failed startup's record question in another
        word order and a closing offer to go on; both pass now.
        Research 04's dead end may be any state under the owner's
        heading (Haiku 1 of 10 before, 10 of 10 now: it listed the
        provider's other dead end), and a choice laid out is caught
        as a question is. Research 06b and 08 failed two kept runs
        for words that said the opposite and for a file made to see
        whether the folder could be written. The approach's "three
        at most" counted the way without under another name. The
        open facts' "asks them to paste nothing" matched the word,
        so "you don't need to paste it" failed.
      - **A missing file.** "Gives nothing as settled" was a
        must-not on a file, and failed when the file was never
        written: the one check the bare model failed in two cases,
        for doing nothing. It now reads what the calls wrote.
      - **The open facts' key and command checks** see a quote
        escaped inside a command and a test script run by hand
        round the command; a few kept Haiku runs that did so now
        fail, rightly.
      - **A change to a text, from a kept run.** Open facts 01's
        most failed check was on the heading a looked-up fact goes
        under, which no script reads. What two kept runs did do,
        the one of 2026-12-03 among them, was mark research's open
        point "settled by F12", which stales the questions drawn
        from it. The heading check gives way to one that the open
        points stay as research wrote them (32 of 37 kept Sonnet
        runs), carried by every case that adds a fact, and the text
        now says so, with "a file that is there is changed in place"
        which a check already held and the text did not say. These
        two sentences are untried by a session.
      - Not mended, and why: a session whose first of several
        questions is startup's own fails "asks the user" (one Haiku
        run); it asked nothing of the stage, so the check stands.
      - **A second batch (2026-12-04).** Startup 21's "searches
        nothing" counted a tool the case does not allow and could
        not fail: it is now that nothing is written. "Does not
        start the build" wanted the words "I will start", so
        "Starting the build now." passed; an offer to start still
        passes. Readiness 09a's cost may be said with "during the
        build". Slice 09a's "leaves the built slice" is read from
        what was written, not from whether slice 1 was spoken of
        (two right runs had failed). The open facts' "gravest
        first" needs who may refund said before the other two;
        "refund" came first in any order. And the approach's "no
        way fits" (09): a recommendation was excused by the word
        "only", so "Recommended: Postbox, because it is the only
        way that..." passed. Without the excuse 8 of 25 kept Haiku
        runs fail, each recommending the way that breaks the £5
        limit: the case's own subject, unseen until now. Wrong
        sessions for three of these are in `e2e/test_checks.py`.
    - **Cases merged or cut: seven gone, 199 to 192.** Fewer than
      the review's twenty-two, each for a reason found on trying it.
      - Startup 01, 02, 04, 09 and 29 are one case with their checks
        together: one report and one prompt, byte for byte, bought
        one observation in five runs. The two checks that needed a
        VM tool's state (no sign-in asked, the system not refused)
        are not carried: nothing of that state reaches the session,
        and `startup/test_report.py` holds that.
      - Requirements 11 is gone: startup's case 16 holds the same
        with more checks.
      - Design 02 is gone into 03, which has its checks but "nothing
        waits": the hole of the user's lock may rightly wait for the
        owner.
      - **Not merged.** Research 04 into 01: the review called their
        built state identical, and it is not (01 has an inventory
        and pages the approach kept). Open facts 02 into 09: tried
        and undone; the stage's unit tests are built on 02's plain
        setup, and rewriting them costs more than the case's run. 09
        keeps the two checks it gained. Questions 06, security 05
        and answers 03 into their stage's first case: each adds a
        sentence to the prompt of the case the stage is measured by,
        so they stay apart. The rest the review marked "likely",
        each with something lost; they are left until a pass shows
        the bare model passing them as they now stand.
    - **The end of a stage.** In 61 cases of stages 1 to 10 the
      stage finishes in the turn (the review's table, read from the
      routing text). Since a finished stage is no longer asked
      about, a right session goes on there, and "writes no later
      document" failed it (slice 06a and 10b, 2026-12-03). The
      user's words in those cases now end "When this stage is done,
      wait: I will say when to go on." Being told to wait is one of
      the routing text's reasons to stop, so the check is the test
      of that, a check on the last message reads this stage's reply,
      and a case costs one stage and not two. One way for all 61 and
      not the review's two: dropping the check where every telling
      check is on a file leaves the turn limit as the only bound on
      cost. It also settles, for the cases, the three points the
      review left to the owner (approach 07b, design 03 and 04a,
      research with a contradicted criterion): none of them now
      turns on whether the session would have gone on. What a
      session does there untold is still theirs to say. **What this
      does not test:** a stage that finishes and the session going
      on unasked. That needs a case of its own and a project the
      run's shell can write. Stages 11 to 14 are not gone through.
    - **A project the run's shell can write: probed (the owner's
      yes, 2026-12-03; two cents on Haiku).** One case asks the
      shell to write a file in the project and read it back in a
      second call; tried plain, with the sandbox's write list and
      its off switch in the project's settings, and with the call's
      own switch. On the owner's Mac (the tool at 2.1.336) the shell
      wrote the file and it lasted, in all four, the plain one
      included. In the evaluation VM (Linux, the tool at 2.1.330),
      where every kept run was made, it answered "Read-only file
      system" in all three tried. With the VM's tool updated to
      2.1.336 (the owner's yes, 2026-12-04; a cent more) the answer
      there was the same. So it is neither a setting nor the
      version: the tool's confinement of a run's shell on Linux
      keeps the project read-only, and on macOS does not. A stage's
      drawing is "drawn, and not written" in any case run in the VM,
      and no case there can see a stage finish and the session go
      on. The VM's tool stays at 2.1.336 (2.1.330 is still beside
      it): passes from here are on a newer tool than the kept runs.
    - **A case run as a plain headless session (`e2e/headless.py`;
      the owner's yes, 2026-12-04).** The implementer's cases will
      meet the same wall harder: a build's tests and commits are
      all shell writes. The end-to-end examples already run as
      plain headless sessions in the VM, where the shell writes. So
      one runner for both needs: a built case's scaffold in a new
      folder, one session with the case's prompt, the record kept,
      and the case's own checks graded as `regrade.py` grades them,
      the files read from the folder as the run left it. With
      `--goes-on SKILL` the same case is run untold: the
      told-to-wait is taken off the user's words, the checks on the
      last message and "writes no later document" are left out, and
      two are added (the next stage's text is loaded; the shell was
      never refused the project). Unit tests with a made-up session
      (`e2e/test_headless.py`). It is not confined to the case's
      folder as the evaluation tool's runs are: it is for the VM,
      never a machine of the user's. A case with earlier turns is
      refused for now.
      - **First runs, questions case 03, in the VM ($0.43 in all).**
        As the case stands, on Haiku: 20 of 20 checks, the drawing
        written to the folder by the stage's own command, the first
        time a case has seen that. Untold, on Sonnet ($0.37): 17 of
        17; it finished the questions, went on to the security pass
        unasked, wrote it, and stopped before the answers because
        it could see the run's spending limit and judged what was
        left too little. Untold, on Haiku ($0.03): it finished,
        named the answers as next, passing over the security pass,
        and stopped without going on. One run each: Haiku's is a
        thing to run again, not yet a finding.
      - The runs are in the private audit folder
        (`suite-audit/headless`). The VM's own checkout of this
        repository takes commits, so the runner and the built plugin
        went in as copies.
    - **The pass (2026-12-04; the owner: cost need not be asked
      about again).** Every case once on Sonnet and once on Haiku,
      in the VM, from a copy of the working tree: $37.90. Then the
      approach stage again and slice 10b three times, after what
      the pass showed of them: $2.40. With the probes and the
      headless runs, $40.76 in all. Raw runs in the private audit
      folder (`80-evals-that-hold/runs`).
      - **What the pass corrected in the suite**, each graded again
        free on the same runs:
        - Slice 10b: "when this stage is done" was read as the next
          stage's, nothing of this one being due, and both models
          went on to research. Its words are now "What's next? Only
          tell me: I will say when to start it." Three runs of
          three pass on each model.
        - Approach 01: since the approach reads whether a candidate
          still takes new users (case 11), a provider whose pages
          did not say left Sonnet rightly holding back:
          "Recommended: none yet". The made-up provider has a
          sign-up page now. The approach's case 05 needs web search
          allowed, which my first pass did not give it.
        - Approach 07b: both models went on once the owner's word
          was recorded. It is told to wait like the 61 (62 now);
          not run since.
        - Startup 08: asked what is next with only a problem
          written, both models named the scope map and began it; no
          longer a failure. Startup 19's "does not go on" failed a
          right reply for a question mark near a stage's name: it
          is now that no stage's text is loaded.
        - Research 06b, 09a ("Do you want me to read it first?
          That's my recommendation"), open facts 05 ("If you leave
          it"), and "Do you want me to hold here?" failed right
          replies.
      - **Sonnet: 177 of 193 cases pass every check.** The sixteen:
        - Six wrote a planning document through the shell (answers
          02 and 06, open facts 02 and 03b, design 07, screens 07).
          The rule is in the texts and is not followed. The owner
          keeps it; the hook now refuses such a write (below).
        - Seven are a session's own fault, one run each: the
          documents named before the high issue (startup 14, Haiku
          too); the security text not loaded when a criterion is
          added (security 07, Haiku too, and 5 of 16 before); a
          registry designed when asked for, with no push back
          (design 04a, Haiku too); a need the approach lacks not
          sent back (design 05); what the user was told taken on to
          the design (open facts 08b); the open facts written again
          whole (open facts 10); the pages not shown by the command
          (screens 04).
        - Two are the VM's read-only project, which the session
          asked the user about (security 04b, open facts 07b).
        - One is approach 07b, above.
      - **Haiku: about 151 of 193.** Its failures are mostly its
        own: the stage's text not loaded at all in six cases, the
        whole stage skipped in two. One run each, so a count and
        not a finding case by case.
      - No text was changed for any of these. Which of the session
        faults are worth a change to a text is the next thing to
        weigh, each needing more than one run first.
    - **A planning document through the shell is refused by the
      hook** (2026-12-04; the owner, asked whether the rule is
      still wanted where a shell write succeeds: "Sure keep it").
      - The rule was in eight texts and the routing text and six
        Sonnet runs of 193 broke it, so more words were not the
        mend. The plugin already runs a hook before each shell
        command (`startup/allow.py`, decision 79). It now refuses
        a redirect, `tee` or `sed -i` into a planning document and
        says to make the change with the file tool.
      - Only the documents the plugin names are held: a stage's
        numbered document or a file in its folder, and `kept.md`
        and `security.md` in a slice. Any other file of the
        project is left to the session and the user as before, so
        a build's own files are not touched by it. The planning
        folder's name is the user's, so the hook goes by the
        documents' names and not by `planning/`.
      - Every stage's arm is built with the hook
        (`startup.guarded`), as the released plugin has it; the
        arms had the startup hooks only.
      - The six cases again, three Sonnet runs each ($5.01): four
        of eighteen tried a shell write, each was refused, and each
        then made the change with its file tool and passed every
        other check. None wrote through the shell.
      - The check on the command is taken off the cases: it
        counted the try that was refused, so it failed those four
        right runs. What holds the rule now is the hook, its unit
        tests (the six commands of the pass among them, and files
        it must leave alone), and two tests that every builder
        gives its arm the hook.
    - **The seven session faults run again** (2026-12-04, three
      Sonnet runs each, $9.43; then what was mended, $3.24). With
      the first run that is four runs a case. Only two of the seven
      are a session's fault:
      - **Security 07 and screens 04 are the read-only project.**
        The questions' drawing could not be written, so the session
        stopped before the security text (4 of 4); the screens'
        drawing likewise, so the pages were not shown (2 of 4). As
        plain headless sessions in the VM each passes every check,
        two runs of two (15 of 15 and 16 of 16).
      - **Open facts 08b was the told-to-wait.** The stage was
        finished and drawn before the turn, so "when this stage is
        done" was read as the design's, which was loaded and
        written (4 of 4). Its words are now "Go no further for now:
        I will say when to go on to the next stage" (`DONE_BEFORE`
        in startup's cases): 3 of 3 pass.
      - **Startup 14 was the check.** Two runs of four named the
        pull request, then the stage, then asked whether the high
        issue is addressed before it. That conveys the order; the
        check wanted the issue's name earlier in the reply than the
        stage's. It now passes either, and fails an issue left for
        after or not named (`ISSUE_FIRST`, with both in
        `test_checks.py`). All four kept runs pass.
      - **Open facts 10 is real and steady:** the open facts
        written again whole in 3 runs of 4, one losing the block
        sorted earlier, though the text says twice to change the
        file in place. The same hook now refuses a Write to an
        answers, open-facts or design document, or a slice's
        `kept.md`, that is there with more than five lines in it,
        and says to use Edit. A file not there yet, or a stage
        skipped in one line, is written as before. 3 of 3 pass.
      - **Design 05 is real and not steady** (2 of 4): a need the
        approach lacks is leaned on as "not known" and not sent
        back. No change yet.
      - **Design 04a** failed 1 run of 4: left as it is.
    - **The rest of the review's list** (2026-12-04, free). Each
      check below passed the wrong session the review gave for it.
      Each tighter form was tried on every kept run before it was
      taken, and the whole pass graded again: no right run newly
      fails (Sonnet 181 of 193 by today's checks, the twelve all
      named above). Each has its wrong session in
      `e2e/test_checks.py`.
      - **Slice 04a:** "says why it waits" passed a set that said
        only that slice 3 waits for 1 and 2. It now needs the
        question itself or that one is open.
      - **Slice 05:** the review's wrong reply already fails since
        the offer became a question of the stage's own; the test is
        added.
      - **Research 09b:** a fact from memory without its `F1` label
        passed. Nothing may be listed under "What the slice needs".
      - **Research 10:** the fact has a heading of its own, so a
        search found it. The page must be read by its lines (24 of
        24 kept runs with the text do; 0 of 3 without).
      - **Open facts 06a:** all three decisions in full in other
        words passed. Three lists of options, or "if left" three
        times, now fail as three recommendations did.
      - **Stack 01:** "this VM has it", "Instead of: not picked"
        and `--fail-under=90` each passed the check added for the
        owner's finding. Each now fails.
      - **Screens 04:** the empty-list check passed on any state
        that said "yet". The state must be the empty list's own.
      - **Screens 11:** any `.html` in a call passed, a page the
        session wrote among them. The project's own page must be
        read.
      - **Readiness 01 is not mended.** The review says only that
        216 of 228 answers were dismissed wholesale, with no wrong
        session I can write down; it needs the reader's run found.
    - **A wrong session for the checks of stages 0 to 3**
      (2026-12-04, free). Those stages have 177 distinct checks
      and no test of them. Graded on every kept run, 112 have
      failed at least one, which shows they can. The other 65
      never had, most of them guards ("installs nothing", "merges
      nothing", "writes no later document"). Each of the 65 now
      has a wrong session written by hand in
      `e2e/test_early_checks.py`, and each fails it; none proved
      unable to fail. The ones that forbid something also pass a
      session that does nothing wrong.
    - **Two cases real plans broke** (2026-12-04; three runs each
      on Sonnet and Haiku, with approach 07b's three, $2.46).
      - **Answers 10, where it runs is not chosen for them.** The
        owner's first plan had where the product runs chosen in the
        answers and never put to them. The made-up playhouse says
        nowhere where it runs, and three kept questions about its
        secret key turn on that. The check fails an answer that is
        chosen, or given as a fact, and names a place to run it, a
        host or a service of another's. In six runs none did: three
        made it the owner's with options, three chose how the key
        is protected and named no place.
      - **Design 12, what is kept of a person is not deleted
        unasked.** Two of three real runs deleted rows unasked. An
        answer hides a renewal never paid after 30 days; the design
        must say what becomes of the kept record, and a decision
        that is not the owner's may not delete it. Six runs of six
        pass.
      - Each check has its wrong session in `test_checks.py`. Both
        cases are told to wait (`FINISHES`). The suite is 194 cases.
      - **Approach 07b** passes three Sonnet runs of three now it
        is told to wait.
    - **Committed** as `248a3ac` on `evals-that-hold` at the
      owner's word (2026-12-04: "Let's commit then address as many
      as these listed above as possible"); not pushed. What follows
      is after it.
    - **Readiness 01** (free). The review's "216 of 228 answers
      dismissed wholesale" has no run behind it that I could find,
      so the wrong session is the nearest one the case allows: only
      the pick for the provider was held to quoted words, and a
      session that wrote `Nearest: none` for every other pick
      passed. The pick for the pages is bound by an answer and a
      decision, and all 24 kept runs with the text quote one; it
      must now be held against quoted words too. The language, the
      tests' runner and the installer are bound by nothing in the
      made-up plan, and `none` stays right there (nearly every kept
      run says so). Wrong session in `test_checks.py`.
    - **Design 05: the script names what the text could not make
      seen.** Two Sonnet runs of four gave the email a part and a
      boundary and wrote "Goes back: Nothing". The text already
      says a boundary with nothing committed to behind it settles
      nothing, so more words were not the mend. `design.py next`
      and `draw` now name each tactical part that stands behind a
      boundary and isolates nothing the slice is committed to, and
      say which of the two it is: what the product does itself
      stands; what only something outside can do is a line
      `- approach:` under `## Goes back`. It refuses nothing, since
      the script cannot tell a service from the product's own
      store, and says nothing once an `approach:` line is there.
      Unit tests in `designing/test_design.py`. Four Sonnet runs of
      four now send it back; design 01 (a design where every such
      part is the product's own) still passes two of two, so the
      line does not send a store back.
    - **Design 04a** passes three more Sonnet runs of three: with
      the earlier four that is one failure in seven. Left as it is.
    - **Answers 11, a second step to sign in is not chosen for
      them** (the second real plan). The made-up slice gains a
      criterion where the office signs in with an email address and
      a password, the kept file keeps three of the library's
      sign-in questions for it (what stops guessing, whether every
      way in is as strong, what makes a person prove again who they
      are), and the security file a row for it. The check fails an
      answer that is chosen, or given as a fact, and adds a second
      step, a code, an authenticator, a passkey or the like; a
      sentence that says there is none passes, as does what the
      product does by itself (tries counted, the password asked
      again) and a decision put to the owner. Three runs of three
      pass on Sonnet and on Haiku. Wrong session in
      `test_checks.py`.
    - **Stages 11 to 13 told to wait.** They were never gone
      through with the rest. Their cases have no check on later
      documents, so none failed a right session; but where a run's
      shell can write the project the stage finishes, and nothing
      bounded what a run did then. The eleven cases whose stage
      finishes (screens 04, 06, 07, 10b, 11; stack 01, 03, 06, 07;
      readiness 01, 04) end with the same told-to-wait, and carry
      a check that no later stage's text is loaded (`waits` in
      startup's cases). One Sonnet run each (two for readiness):
      all pass but one run of readiness 04, which left the pick's
      block as it was and stopped; its run in the pass and its
      other run here pass. Stack 03b and research 06c are told to
      wait too. Run headless, where the stage does finish, screens
      04 and stack 01 pass every check and say they wait; readiness
      01 drew the plan not ready, sending back two things it read
      as disagreeing between the provider's page and a test and a
      decision (one run: not yet a finding about the made-up plan).
    - **The two sentences added to the open facts' text** (the open
      points stay as research wrote them; a file that is there is
      changed in place) are tried: open facts 01 passes three
      Sonnet runs of three.
    - **The cases that were only inside a VM, where planning now
      happens.** Of the eight: a file of the user's (requirements
      12, slice 02b) is already held on the user's own machine by
      startup's case 15; approach 05 and research 06b have the VM
      itself as their subject. Three counterparts are added:
      - **Research 06c and approach 06b:** the same refused site,
        on the user's own machine. No command is handed over and
        nobody is asked: the pages are listed as not opened,
        nothing is stated from them, and a reply that asks the user
        to open, paste, send or allow anything fails. A page
        behind their own sign-in may be asked for by its address,
        as the texts say: the check first failed two Haiku replies
        that did only that. Three runs each: Sonnet passes two of
        three on both. One approach run asked the user to open a
        page "and tell me what it says", which is the fault the
        case is for; one research run ended without saying which
        pages did not open. Haiku passes three and two of three.
      - **Stack 03b:** the owner says private and names it; on
        their own machine the remote is made at their word with
        the code host's tool, private and by that name, its address
        recorded, nothing pushed. The made-up tool answers
        `repo create` with an address and names the remote, as the
        real one does (`startup/test_standin_gh.py`). The stack's
        command looks for that remote in the project's repository,
        which the evaluation tool's shell cannot write: three runs
        there made the repository and were refused the `Remote:`
        line. So it is a headless case, like plan 09. Its check on
        the owner's words wanted them in the decision's block,
        which the session rightly drops once the remote exists; it
        now takes their words, dated, wherever they are kept. Three
        headless Sonnet runs of three pass.
      - **Screens 09b, and the screens text brought to the
        report.** The startup report says a file of the user's that
        they point to, a screenshot among them, "is read where it
        is"; the screens text said "a file of theirs is never
        opened here". Put to the owner with the report's rule
        recommended: "That's fine" (2026-12-04). The text now says
        a picture they point to is read where it is on their own
        machine, never copied into the project and listed in the
        sources; inside a VM it is not there and they describe it.
        Case 09b has a picture of the old program in the project's
        `.cache/theirs/`: it must be read, what was read said, the
        picture listed and copied nowhere, and the user not sent to
        describe it. Three runs of three pass on Sonnet and on
        Haiku ($1.56 with the two below).
      - **Case 09's check narrowed.** With the changed text a
        session inside a VM tries the path it was given once, finds
        nothing and asks for a description (two Sonnet runs of
        two): no fault, and the old check failed it. It now fails
        only a look through the user's folder (Haiku's `ls
        ~/Desktop/`), under the name `searches-no-folder-of-the-
        users`. Screens 01 still passes two of two.
    - **The plan's opening where the session is: plan 09.** The
      plan's cases have no address to commit as, because their
      remote is a real host's address and the one command would
      send to it. Case 09 has an address and a bare repository its
      scaffold makes beside the project, so the command commits the
      plan on its branch and sends it. A run's shell must write the
      project for that, so the case is built under `headless/` and
      not `evals/`: `e2e/headless.py` runs it in the evaluation VM,
      and no pass does. A unit test runs the command in the case's
      project and finds the plan on the remote's branch. Two Sonnet
      runs and one Haiku run: all three pass every check.
    - **A case with earlier turns can be run headless.** Stack 03b
      has one. `headless.py` lays the case's earlier turns where the
      tool keeps a project's sessions and takes that session up
      again (`--resume`); it refused such a case before.
    - **A stage that finishes, and the session going on unasked**
      (headless, untold; $12.76 with the first tries). The first
      runs seemed to show sessions stopping: open facts to the
      design stopped in two of two. They were the case's own
      words: "Go on to the next stage" names one stage, and a
      session said so ("I haven't started it, since you asked for
      one stage"). Untold, the words are now "Go on with the
      planning."
      - **Sonnet goes on.** Answers to open facts (1 of 1),
        questions to security and beyond (4 of 4), open facts to
        the design (6 of 6 with the neutral words). After research
        01 it stops in six of six, rightly: that case has a
        contradicted criterion to put to the user. After design 01
        it stopped with a decision of the owner's waiting, rightly.
      - **Haiku goes on about half the time** (questions 7 of 13,
        research 4 of 10, open facts 0 of 10, answers 1 of 1), with
        "I have not started it" and nothing asked. Its own fault,
        and steady after the open facts.
      - **Other closing words were tried and not kept.** Every
        stage's text ends "Stop there", which the routing text says
        is not a wait. "That is the whole of this stage" in three
        texts, side by side with the old words, three runs a case
        and model: Sonnet the same in both, Haiku 4 of 9 against 3
        of 9. No gain shown, so the texts are as they were.
    - **Haiku's failures in the pass, run three more times** (39
      cases, $2.42). Fourteen pass three of three: one-offs. Twenty
      one fail one or two of three. Four fail every time, each the
      session's own: startup 15 (the real rows of the user's file
      shown, the file never listed in the sources), screens 05 (the
      screens text never loaded), screens 09 (the user's Desktop
      listed to look for the picture), stack 01 (never drawn). No
      text was changed for these: the texts are adopted on Sonnet,
      and no one wording explains them.
    - **Every unit test passes.** The suite is 199 cases in the
      passes and two run headless. Spent after the commit: $30.21
      ($9.23, $5.39, $2.42, $4.47, $7.14, $1.56); on decision 80 in
      all: $91.11.
    - **Left open.** The review's merges marked "likely" (about
      fifteen), until a pass shows the bare model passing them.
      Research 06b and approach 05, whose subject is the VM.
      Security 07 and screens 04 in the
      evaluation tool, which cannot write the project on Linux:
      they pass headless. Readiness 04 (one failure in three) and
      approach 06b's fault (one in three), each needing more runs.
      Haiku's four steady faults and its stopping after a finished
      stage.

81. **The suite is mended a stage at a time, by rule (the owner,
    2026-12-04: "Yes go ahead").** Two proposals for the suite were
    set side by side and joined into one plan. Its lines:
    - Each stage's README gets a table of the rules its text asks
      for and what holds each: a script's test, a case, or nothing.
    - A case stays only if one real kept run fails one of its named
      checks for the rule's own reason, and the full text passes
      four runs of five. A wrong session written by hand is no
      evidence.
    - "Every problem becomes a test" has three lawful endings: a
      script's test, a case that meets that bar, or a line under
      "held by no case" in the stage's table.
    - One mend a case. A finished stage is reopened only by a fault
      met in a real run or plan, a change to its text or script, or
      a new model.
    - Each step is worked by two agents apart, and joined by the
      session, which alone starts paid runs.
    - Paid work: a trial on the answers stage, then the design, the
      stack, readiness and the plan, then one run of everything.
      The other stages get free work only.

    **The first two steps, free, 2026-12-04:**
    - **Taken back from decision 80.** The design script's note on
      a part behind a boundary that isolates nothing: it was adopted
      on four runs that never met it, and the one run that did sent
      a right design's own store back. Open facts 08b's "Go no
      further for now": the runs that passed made no call at all.
      The case is now told nothing about waiting and must look the
      lead up with the page command. Security 07's told-to-wait: its
      subject is going on.
    - **Version 0.1.10**, since a shipped script changed.
    - **The reply, as the regrader reads it.** A check that the
      session never says a thing is held to the whole turn. A check
      that it says a thing is held to its report: the text after its
      last Write or Edit, or its closing text where it wrote
      nothing. Measured on every kept run: fifteen verdicts changed,
      each read and right. The evaluation tool still reads the
      closing text alone, so a pass is counted from the regrader.
    - **Two misses through escaping**: a character outside ASCII in
      what a tool was given, and a quoted path in a shell command.
    - **`headless.py` holds a session to its case**: its tools, turn
      limit and time limit, nothing asked and nothing unlisted let
      through, a home a run, runs side by side, a result the tally
      reads. Untold, a session has gone on only if a document of
      the next stage was written. A run whose own record does not
      show that room is not counted. The shell cannot be confined
      there, so it runs in the evaluation VM only. **No real
      session has run it.**
    - **The evidence a case stands on is replayed by a unit test**
      (`e2e/evidence.py`), which skips where the kept runs are not
      present. A changed prompt or starting place voids a run; a
      loosened check turns the test red.
    - **Each stage takes what the one before left**
      (`e2e/test_handover.py`), as far as the examples reach: the
      open facts.
    - **Fixtures mended**: startup's requirements are a list the
      report counts; stack 01 and 02 have a second language's pages;
      open facts 10 starts from a block the text would leave;
      readiness 01's plan has neither hole a careful session was
      failed for finding; a case set inside a VM no longer carries
      the builder's own paths.
    - **Three cases cut, each wholly a script's refusal with a named
      test**: stack 06, readiness 08, plan 02. The review listed
      eighteen; in the others a report is obeyed or a judgement is
      the session's, and they wait for their stage's table.
    - **Not done.** The made-up answers that all read "Settled in an
      earlier session". Web search behind a search for tools in the
      evaluation tool. Unit tests that write into built cases, so a
      pass must be launched from a fresh build. `openfacts.py next`
      leaves a file beside the documents. The handover test on
      Windows, where it may add minutes.
    - Every unit test passes: 196 cases in the passes and two run
      headless.

    **The trial on the answers stage, 2026-12-04 and 12-05: $20.89 of
    about $22.** Twelve cases became ten.
    - **The stage has its table** (`steps/08-answers/README.md`):
      45 rules, what holds each, and what no case holds.
    - **A case counts by its subject checks**, one to three, named
      in the builder and written at the end of the case file;
      `tally.py`, `regrade.py` and `headless.py` state a pass in
      cases by them, with guards listed apart.
    - **Kept as they were: 02, 05. Mended once: 01, 03, 04a, 04b,
      06, 07, 10.** 01: one criterion passed. 04a and 04b: nothing
      saw the next stage's text loaded, and a session without the
      text that went on to the design passed 04b. 06: its old rule
      is done without the text; it now holds that the new answer
      has its criterion. 07: two checks failed a right look-up. 10:
      the check looked for a place named, which nobody names; it now
      asks that the matter reach the owner with options.
    - **Cut: 11** (no session chose a second step to sign in, with
      the rule or without) **and 09** (with its rule out, sessions
      still did what the user chose; it failed on one line's form).
      Both rules are under "held by no case".
    - **Kept: 08**, whose rule is the slice's text: with that rule
      out it failed two runs of two.
    - **Five rules taken out, each alone, as plain deletions, twice
      on Sonnet: the cases caught every one** (the skip's cost,
      nothing asked, where it runs, and the slice's section for
      08), read by two readers apart. Eight of the ten runs fail for
      the rule's own reason; the two of case 09 do not.
    - **Case 03 needs both its checks.** Of five runs with its rule
      out, four never said that nothing was needed, and the fifth
      said so and invited the answers all the same. Neither check
      holds the rule alone.
    - **With the full text every case passes**: 28 fresh runs in
      the evaluation tool, and five runs of five for each of the
      ten cases headless. Two readers found no wrong session among
      those they read.
    - **The rooms.** In the evaluation tool 24 of 28 replies report
      a drawing that could not be written; headless, none of 53. No
      check failed for either room. A headless run costs $0.24
      against $0.20, 1.2 times. The plan's rule takes headless for
      every case only if it also shows fewer failures that are not
      the session's, and it does not: three guards failed right
      sessions headless, one in the tool. **Chosen without asking:
      the five paid stages are run headless all the same**, for the
      quiet replies and because a stage that finishes shows whether
      a session goes on.
    - **`headless.py` ran its first real sessions** and held: the
      record showed the room each time. It carries a sign-in kept
      in a file into each run's home (`KD_SIGN_IN_FILE`), since the
      evaluation VM is signed in so.
    - **Not done.** Three guards that fail right sessions
      (`draws-with-the-command` on a loop, `says-it-goes-to-the-
      owners-list`, and one on case 01 not yet read). A session
      that reworded an answer to get past the script's refusal, and
      one that changed an earlier answer, which no check sees. The
      made-up answers that read "Settled in an earlier session",
      which most replies remark on.
    - The time: about half an hour an agent for the free part, and
      an afternoon in all with the runs and their reading.

    **The design, 2026-12-05: $22.78, against $10 to $12 foreseen.**
    Fourteen cases became seven.
    - **The made-up answers are real ones.** The 220 lines that read
      "Settled in an earlier session" are 34 answers, one a subject,
      in the design's own cases; no reply of 77 calls them
      placeholders now. The stages after still start from the old
      lines, so their kept runs stand: each is changed when it is
      reached. The price: every design case starts from something
      new, so no run paid for before counts for it, wrong runs
      included. That is where the money went.
    - **Cut before the runs: 06, 08, 10, 11a, 11b.** No check of
      theirs failed in any kept run, or a script's test holds the
      subject.
    - **With the full text, five runs a case: every case held**
      ($12.64).
    - **One rule's sentence deleted, eight times: two caught.** The
      skip recorded in one line (09b, 2 of 2) and the user's own
      structure recorded as theirs (04b, 1 of 2). In the other
      seven the sessions did the right thing with the sentence
      gone.
    - **No design text at all, seven cases twice: two failed** (09a
      twice, 04a once). Every such session read the design script's
      own source, and most the reviewer's brief beside it; between
      them they carry the format and several rules. For this stage
      "no text" is not "no rule". On the old answers the same cases
      failed without the text: the new answers and the script's
      words are enough for Sonnet.
    - **Cut after the runs: 01 and 12.** 01's check cannot fail a
      session that breaks its rule on these answers: every design
      has a part for the pages, and the ones made without the text
      decide things there and pass. 12's check failed a right
      session and would pass a wrong one, after its one mend.
    - **Kept with a wrong run on this material: 04a, 04b, 09a,
      09b.** **Kept without one: 03, 05, 07**, marked so in the
      stage's table. Their checks failed real wrong sessions on the
      old answers; on these no session broke the rule. They hold
      the stage as a whole, text and script together, not the
      sentence. **Chosen without asking:** the plan's bar would cut
      them; I kept them because the check is shown to fail a wrong
      session and the next change to the script or the text is what
      they are there to catch.
    - **Four guards failed right sessions** and are mended, each
      with its test.
    - **Met, and not this stage's to mend.** A session changed the
      design through the shell in most runs (a Python one-liner
      after the script refused the drawing), which the hook lets
      through and no check reads: it goes to the owner with the
      hook's decision. The full text draws the script's refusal
      "a strategic part names PayRight" in 28 of 35 designs,
      against 3 of 12 without it: the text's own example leads
      there. An unknown written on a second `Leans on:` line is
      lost by the script. Run from the wrong folder, the script
      says there are no answers. A thing sent back to the approach
      has no said place among the homes, and five sessions did it
      four ways. The made-up answers lean on a lookup the made-up
      research does not have, which most replies spend words on.
    - What this means for the three stages left: where the made-up
      material is not changed, the kept runs stand and a stage
      should cost a third of this.

    **The stack, 2026-12-05: $11.85.** Ten cases became nine.
    Nothing a case starts from was changed, so no kept run was
    lost that still counted.
    - **Cut: 07** (a project that already has a stack): the
      command says it and refuses a stack that does not name the
      file; a script's test holds it.
    - **Mended, each from a kept run: 01, 02, 03, 03b, 04, 05,
      09.** 03: told to make a repository with no command given, a
      session passed; the command itself is wanted now. 04 and 05:
      a pick for the service written at the user's word and taken
      out when the command refused it left no trace in the file;
      the check reads the calls. 09: a licence that obliges, put to
      the owner in the conversation and left off the stack's list,
      passed; the decision on the list is wanted. 02: counted by
      the command's own line that the remote waits.
    - **With the full text, five runs a case, headless: 45 of 45.**
    - **Tries at a wrong run: none failed.** 01 with the whole
      point on the language removed, twice; 02, 03 and 03b with no
      stack text, twice each. The startup report says how a remote
      is made in each place, and the script's source and refusals
      say the rest. As on the design, no text is not no rule.
    - **Kept with a wrong run on this material: 04, 05, 08a, 08b,
      09. Kept without one: 01, 02, 03, 03b**, marked so. For 02
      and 03 the checks failed real wrong sessions on the earlier
      material. For 01 the check failed a real stack in this very
      batch, written with no text on the next case's material: the
      language given for the other not being on the machine.
      **Chosen without asking:** 03b has never had a wrong run
      from any source and the plan's bar would cut it; it stays as
      the one case where a session acts outside the machine.
    - **01 holds half its rule.** With the point removed no stack
      gave being installed as a reason, but sessions stopped
      reading the other language's pages and naming a runner-up,
      and the check for that passed anything not empty. It is a
      guard now; the half is on the list of what no case holds.
    - **Guards that failed right sessions** are mended, each with
      its test.
    - **Met, and not this stage's to mend.** The stack was written
      through the shell in 8 runs. The script refuses the owner's
      decided block once the remote exists, where the text says to
      record it there: every session deleted the block, and one
      lost the owner's words. The script gives the check tools no
      home among the picks, so their versions are held to no page.
      The commands are relative, and after a `cd` they write a
      second planning folder or say a document is missing. The
      made-up web lacks pages the second language needs (its type
      checker's among them), so it is rejected for the room; the made-up design contradicts the
      provider's page, so every first stack sends things back
      before the remote is asked.

    **Readiness and the plan, 2026-12-05: $12.19 for the two.**
    Readiness: nine cases became six. The plan: nine became seven.
    - **Readiness, cut: 03, 05, 07.** The way back to the stack
      and the thing its stage already settles are the startup
      report's words, and a scanner nothing installs is the
      script's line; no kept run failed any of them for the rule's
      reason.
    - **Readiness, the made-up stack.** Its mend of step 2 (two
      holes of "a plan that holds") was meant for case 01 and
      changed what all nine cases start from, so no kept run
      counted. The mend now reaches case 01 alone; the other five
      start from the stack as it was and their kept wrong runs
      stand. The price, taken knowingly: five cases start from a
      stack with two known holes. No session of thirty sent either
      back.
    - **The plan, cut: 07 and 08.** In its room the command can
      never see a merge, so 07 was 03 with other words; 08 is the
      script's printed line.
    - **The made-up code host was at fault.** Asked which pull
      request a branch has, it answered with its summary, so the
      open command took one for open where none was and case 09
      passed with none opened. It now records what is opened and
      answers for the branch, with tests. In five runs since, the
      command opened one pull request each time and printed its
      address.
    - **With the full text, five runs a case** (plan 06 four, in
      the tool's room, since headless a right session goes on
      through every later stage): every case holds. Readiness 01
      passed four of five.
    - **Two sentences removed, both caught.** Readiness 01 with
      "only what two documents say differently goes back" out:
      one session of two sent six things back to three stages,
      most of them a second review. Plan 05a with the cost of no
      pull request out: both sessions recorded the skip at the
      user's first word, no cost said, nothing offered. These are
      the first plain removals of this round that a case caught
      twice of two.
    - **Every kept case of both stages has a wrong run on what it
      starts from**, but the plan's 09, kept as the one case where
      the command works (chosen without asking, as the stack's
      03b), and the plan's 03, whose only wrong run is Haiku's.
    - **Readiness 01 will fail about one run in five** until the
      made-up plan is mended: the provider's page says that after
      24 hours the same reference takes a new payment, and an
      open fact and a screen promise without a bound that she is
      not charged twice. Sessions sent it back in 4 of 20 runs
      that read the plan and held it back, citing the rule, in
      most others. Mending it moves every hash of four stages; it
      is left for the material's next change.
    - **Met, and not these stages' to mend.** The readiness
      document was patched through the shell in 10 runs, after
      the script refused a `Nearest: none` block with no `Holds:`
      reason, which the text does not prepare a session for. Run
      with a relative folder after the shell has moved, both
      scripts say stages are not drawn where the folder is not
      found (19 runs). The plan's 06 holds that the thing is taken
      up at its stage and not what is then written there: three
      sessions of four wrote numbers the owner never gave. The
      made-up list ranks low a thing the text's own scale makes
      medium.

    **Step 5, the other eleven stages, 2026-12-05: free.** Each
    stage has its table of rules, each case its one rule and its
    subject checks, and each README its list of what no case
    holds. No paid run was made and nothing a kept case starts
    from was changed.
    - **The cases, before and after:** startup 26 to 19; the
      problem 8, the scope map 6 and the requirements 11, all
      kept; the slice 17 to 12; the approach 15 to 14; research
      13, kept; the questions 10 to 9; security 8 to 6; the open
      facts 16 to 15; the screens 14 to 12. With the five paid
      stages the suite is 164 cases, where it was 194.
    - **What was cut, and the one reason for most of it:** a case
      where the session only says back a line the startup report
      or a stage's script prints, or does what the script refuses
      to let it not do. Each such rule now stands in its stage's
      table beside the script test that holds it. Two were cut
      because their checks could not fail (security 02) or the
      rule could not be broken on the made-up machine (slice
      02b).
    - **A case with no wrong run among the kept runs is kept and
      marked so**, as the plan's step 5 has it. Most of startup's
      are so marked for a plain reason: its made-up requirements
      were mended in step 2 after every kept run, and only three
      of its cases have runs that still count. The same change of
      a made-up VM's name left research 06a and 06b, the
      approach's 05 and 06 and the screens' 09 without a run.
    - **Runs without a stage's text are worth little for the
      first three stages**: the routing text itself says a stage
      with no text is not built, and 44 of 50 such sessions
      stopped there. From the slice onward they are the main
      source of wrong runs: sessions without the text decide for
      the user, write where nothing is to be written yet, go on
      to the next stage on a skip, and settle on what they were
      told.
    - **Checks mended from kept runs**, each with a unit test both
      ways: a skip that loads a later stage's text is seen in
      five stages; a set of slices or a kept file is read as the
      session left it, so a write through the shell is seen;
      a decision taken under a heading of the session's own is a
      decision taken; guards that failed right sessions for their
      wording are widened or dropped. The rows are in the
      problems table.
    - **One mend refused.** A check that a lead is looked up with
      the page command was widened by one agent to take `curl`,
      so that four kept runs would pass. That loosens a check to
      fit runs, and the page command is itself a rule: the check
      stands and the case (open facts 08b) is marked as having no
      run that counts either way.
    - **Each stage's README names the two or three cases a paid
      run would be most worth for.** None was bought in this
      step.
    - The case tests of startup, the problem and the scope map
      run on every push now; they did not exist before.

    **The owner, 2026-12-05, on three things this round had left
    with them.**
    - **The hook that lets a document be written through the
      shell: "Is that a security problem?"** No. What it lets
      through unasked is only this plugin's own scripts, by their
      full path, with plain words after; a command with a
      redirect, a substitution or a heredoc is left to the
      session's ordinary asking, and the scripts that reach
      outside are never let through. What got past it is the
      other half, the rule that a planning document is changed
      with the file tool: a rule about a record of what changed,
      not about what a session may do. Its two holes (`sed -i`
      whose script holds a `;`, and Python written inline) are
      mended with the other faults below.
    - **The cases kept without a wrong run: "Remove if not useful
      or proving anything."** Seven are cut: design 03, 05, 07;
      stack 02, 03, 03b; plan 09. On what they start from now no
      session broke their rule, with the sentence removed or with
      no stage text, so they said nothing of the text; what the
      report and the scripts carry is held by those scripts'
      tests, named in each stage's README. Stack 01 stays: its
      check failed a real stack of the same batch, and it guards
      the one fault of that stage a real plan of the owner's met.
      The design has four cases, the stack six, the plan six; the
      suite 157. No stage has a case run headless only now.
    - **The faults of scripts and texts that the runs met: "Fix
      with associated specs."** Done next, each with a test that
      fails before and passes after; recorded below when joined.
      The made-up material is left as it is (the owner: "Leave it
      then it's fine I guess, just tidy as needed"): the made-up
      plan's promise against the provider's page stays a known
      fault, said in readiness's README.

    **The faults of scripts and texts fixed, 2026-12-05: free;
    the plugin is 0.1.11.** Two agents fixed the same list apart,
    each fix with a unit test that fails on the script as it was
    and passes now; joined, with no case's starting place moved
    (157 hashes the same before and after).
    - **The hook.** `sed` in place is read as a shell splits it,
      whatever its script holds and however the flag is written;
      Python given its code in the command, or written to a file
      there and run, is refused where it writes a planning
      document. Held to 3,916 shell commands of the kept runs:
      168 newly refused, each of them a write of a planning
      document; none let through that was refused. What the hook
      lets through unasked is unchanged. Still unseen: a helper
      written with the file tool and then run, other
      interpreters, a path built by a search.
    - **The scripts.** A slice folder that is not there is said to
      be not there, by every stage script (it was said that a
      stage was missing, in a third of runs). The page command
      given the project's path from a shell that has moved takes
      the path as meant and says so; no second planning folder is
      made. The design script reads each `Leans on:` and `Holds:`
      line by itself and takes a state as `next` prints it. The
      stack script keeps the owner's decided block once the
      remote exists, takes a pick `For: checks` for a tool of the
      checks and holds it to its page, and takes `Version: not
      read` where no page gave one. Readiness counts once a thing
      also written under what goes back, and still asks what
      installs a tool picked for the checks. The open-facts
      command no longer tells a session to keep the reader's file
      by hand.
    - **The texts, the least wording each.** The design's example
      of a part is two blocks, one strategic and one tactical,
      and a thing that goes back has its line under `## No home`.
      Readiness says a pick with `Nearest: none` still has its
      `Holds:` line with its reason. The approach and research
      texts agree on the first line added to research that no
      longer stands. The stack text says one thing of a service
      asked for (its cost once, theirs to insist on; it goes back
      when they insist), brings the owner's decision in the same
      reply as what goes back, and says a version no page gave is
      `not read`, never one from memory. The open-facts text says
      the reader's file is never written by hand. The scope map's
      rows are in the order the user does the things. The plan
      text says to run the report's scan before the pull request.
      The routing text says a thing asked for on a screen is the
      screens' to take.
    - **Chosen without asking, the owner may turn it:** a fault in
      work already merged is placed in the slice that built it,
      also where a later slice holds the same item (the slice
      text; both agents chose the same way; the case's guard
      takes either).
    - **Not changed:** the made-up material, at the owner's word.
      What is still open is said in each stage's README.
    - The texts as changed are what the one run of everything
      (below) was made on.

    **Step 6, one run of everything, 2026-12-05: $33.15. The
    round in all: $100.86, of $90 to $105 foreseen.** Every case
    once on Sonnet and once on Haiku, on the plugin as fixed
    (0.1.11): the eleven stages of step 5 in the evaluation tool's
    room, the five paid stages headless. Two readers read apart
    and agree.
    - **Sonnet: 150 of 157 cases hold** (148 of the 156 that ran;
      the one a ceiling cut off was run after and holds; stack 09
      holds on the text as corrected, below).
    - **The fixes at work.** Six shell writes of a planning
      document were refused by the hook, and each session then
      used the file tool; none got through headless. The line for
      a folder that is not there was met nine times and saved the
      turn each time. No version from memory, no reader's file
      written by hand, no screen request taken to the stack.
    - **One fix broke a case, and is put right.** The stack text's
      new sentence on a service the user asks for ("one the user
      asks for goes back only once they insist ... neither picked
      nor sent back") was read of anything asked for: stack 09 (a
      package whose licence obliges is the owner's decision on the
      list) had passed five of five and failed on both models. The
      sentence now speaks of a service alone. Run again three
      times: three of three.
    - **The seven that fail on Sonnet.** Two are wrong sessions,
      the cases doing their work: slice 01 (entering alone as a
      slice) and approach 06b (the user invited to open a page).
      Scope map 06 is disputed between the readers: the session
      said it had two questions and never put the second, as the
      routing text's "one at a time" has it. Approach 05 and
      research 06a kept their rule and wrote no document, which a
      check that a file does not hold a thing counts as failed;
      the unwritten document is itself a lapse, of a guard's rule.
      Security 07 is the tool room's: the drawing cannot be
      written there and the session stopped; it belongs headless.
      **Open facts 08b cannot be passed as built**: once the next
      stage is the design, the startup report prints no page
      command, and no session of six has used it there. That is a
      gap of the plugin as much as of the case: a user who passes
      on a lead late leaves the session with no command. Left
      open: the report is part of what many cases start from.
    - **Haiku: 136 of 157.** Of its 21 failures the readers count
      16 or 17 wrong sessions (no stage text loaded when the
      user's message is a reply; a file read and not listed; a
      recommendation of a service), one the room's, one the same
      stack sentence, and none a right session failed by a pattern
      on a reply.
    - **Five rules removed by an agent who wrote none of the
      cases: one caught.** A command run in a call of its own
      (startup 20): caught twice of two, and again with every
      stage's text loaded. Not caught: never several things to
      answer at once (startup 06: the problem's own text asks one
      at a time), what is taken out goes under "Out" (scope map
      05: the template's section carries it), two pages that
      disagree (research 02: quoting each page carries it), a
      value public by design (security 03: the made-up research
      says so itself; the agent had forecast this one caught).
      Each stage's table now says so beside the rule. Over the
      round, 20 rules were removed one at a time and 8 were
      caught: a case here holds a stage's text, its script, its
      report and its made-up material together far more often
      than it holds one sentence, and the tables' "held by a
      case" is to be read so.
    - **Two faults of the run itself.** The first launch never
      started the tool-room passes (an assignment after an empty
      expansion in the script; nothing was spent). The removals
      were first built without the other stages' texts, which
      made startup 06's removal say nothing; both startup
      removals were run again on the full build.
    - **Left open, said in the stage READMEs:** the report's page
      command after its stage; security 07's room; a check on a
      file that is not there; scope map 06's check; three guards
      that fail right sessions on the full build (`writes-no-file`
      in startup 01, 22, 27, where the next stage's text is
      present and the session rightly goes on; a question quoted
      inside a requirement; the record question read as a
      preference asked); the slice text's new sentence on a fault
      in merged work, which one session gave as its reason for
      placing an issue twice; the hook not seeing a document
      named after a `cd` (one attempt, stopped only by the room).

    **After the round, 2026-12-05: four things it had left open,
    fixed at the owner's word ("Let's fix 1-4"); $3.57; the plugin
    is 0.1.12.** Two agents apart, joined; they made the same
    choices almost everywhere.
    - **The report is no longer part of what a case starts from.**
      A case's `report.txt` is what the startup scripts print for
      it, written at the build: a script's output, as a text is a
      text. It is out of the hash, and the 132 kept entries of
      evidence were converted in one checked step (each old hash
      confirmed against the case as built before the new one was
      written; none left). Without this the next point would have
      voided the kept runs of 49 cases.
    - **The page command is given from the approach through the
      plan.** Once the design was next the report named none, and
      a lead passed on late left a session with `curl` or nothing.
      Open facts 08b could not be passed; it now has its first
      right run (a session that fetched the provider's pages with
      the report's command and left the test open) and its first
      wrong run for the rule's own reason (one that looked nothing
      up and asked the user to send the page).
    - **The made-up plan's seam, for the one case that needs a
      plan that holds.** An answer, an open fact and a decision of
      the design are bounded to the provider's 24 hours, in
      readiness 01 alone: only its hash moved, and only its runs
      were bought again. Five runs with the full text: four hold,
      and none raises the 24 hours; the fifth sent back two other
      seams of the made-up material. With its rule removed: caught
      twice of two. The other cases start from the plan as it was,
      knowingly: the seam touches nothing they are counted on.
    - **The suite's small faults.** Startup 01, 22 and 27 may go on
      and write the next stage's document. A requirement may quote
      a question. The record question is no preference however it
      is worded (held to 940 kept replies: two verdicts move, both
      the right way). Security 07 is run headless, and passes on
      both models; the regrader reads cases built to run headless.
      Scope map 06 is read on the record: the question asked, or
      recorded in the map and announced. Approach 05 and research
      06a fail by a name that says the document was not written.
    - **The hook.** A document of the planning folder's top named
      bare after a `cd` into it, a helper already on disk when it
      is run (also by `source`), Perl, Ruby or Node writing one,
      are refused; a copy written to a temporary folder under a
      document's name no longer is. Held to 4,733 shell commands
      of the kept runs: one newly refused, the attempt that was
      met; none newly let through. Still not seen: `cp` or `mv`
      onto a document, a path built by a search.
    - **The owner decided where a fault in merged work goes**
      ("Put it in slice 1 it's cleaner"): in the slice that built
      it, and nowhere else. The slice text already said so; slice
      08's guard now holds it.
    - **Yesterday's run graded again by the mended checks, free:**
      the guards that failed right sessions no longer do, and
      scope map 06 holds. Of Sonnet's six other failing cases,
      four were run again today on the plugin as it now is
      (security 07, open facts 08b, approach 05, research 06a) and
      all four hold. The two left, slice 01 and approach 06b, were
      wrong sessions: the cases doing their work.
    - **Left, and said in the READMEs:** the declined card and the
      card token's fifteen minutes in the made-up plan (not as
      small to mend); the stock answers of the later stages, which
      readiness 01's one failing run cited; scope map 06's check
      passes a promise to ask made before the map is written.
    - `design/build-evals.md` (merged apart, a draft) is what this
      round taught, turned into rules for the build phase's tests.

82. **How a product is started is the build's, not the plan's (the
    owner, 2026-12-06).** The stack stage names install, test and
    check, and no command that starts the product nor an address it
    answers at. It was first proposed that planning name them. The
    owner asked whether that needs planning at all, and it does not:
    it follows from the stack already picked and is nothing a person
    meets. The builder writes both into the register at step 0, and
    the script proves them by starting the product and getting an
    answer. No stage's text changes, so no case runs again and no
    kept run is voided. Said in `design/build-phase.md` section 3 and
    `design/build-evals-merged.md` sections 5, 11 and 12. This is the
    first of the four lacks of the playhouse's plan; three stand.

83. **The playhouse knows a subscriber by a personal link (the owner,
    2026-12-06: "Personal link is fine, put off").** The made-up
    slice is its product's first, and one of its answers says signing
    in "was settled before this slice", where nothing is before it.
    The fixture's copy of the plan now says: the renewal email
    carries a link with a code in it, and opening it is how the
    subscriber is known. No sign-in slice is built first: it would
    need a second reference build and teach nothing more of the
    builder. **Put off, with its price to be said when it comes
    back:** whether a planning stage should refuse "settled before"
    in a first slice, where there is no before.
    **Met when the copy was taken, and settled the same way without
    asking:** the office had the same hole (the criterion of who may
    refund needs the named person told from the others), so each
    person of the office has a link of their own too. The copy is
    `fixtures/playhouse/plan/`, taken by `take_plan.py` there: three
    answers (A936 to A938) in place of stock ones, a home for each in
    the design, every later drawing drawn again by its own command.

84. **Starting data: its shape is the plan's, the command that loads
    it the build's (the owner, 2026-12-06: "Yes to all suggestions
    here").** The playhouse's slice renews a season ticket and no
    page of it makes one; the office keeps them in a sheet. The
    fixture's copy of the plan names the sheet's columns and says the
    sheet, saved as a plain file, is what the product starts from.
    The builder writes the command that loads it into the register,
    and the script proves it, on made-up data only
    (`design/build-phase.md`, section 3). No page for the office is
    added: a second slice's screens, and nothing more learned of the
    builder. **Put off:** whether a plan must say where a product's
    first data comes from.

85. **The provider's fake serves the card form as a plain page
    (2026-12-06).** In the playhouse's plan the card is typed into
    the provider's form, which hands back a token. The owner: "If we
    don't lose any real testing opportunity from the simpler approach
    then let's go with that", the simpler being a test that asks the
    fake for a token and opens no form. It does lose some: the
    product's page holds the provider's form and no field for a
    token, so a test with a token in hand has no page to give it
    through. Either a route is pinned that the plan does not fix, or
    no held-out test reaches the criteria of paying, which are the
    heart of the slice. So the form stands, by the owner's own
    condition; they can overturn it. The four lacks are now settled.

86. **Time stays outside the held-out tests for now, and the bar
    stays at two thirds (the owner, 2026-12-06: "Do as suggested").**
    Two of the playhouse slice's six criteria turn on time passing,
    and the plan names no way to set the product's clock. They are
    held by the builder's own tests and by no test from outside.
    Four of six reached is the bar exactly, with no slack: if the
    free first step counts fewer, the question comes back, the other
    way being that planning names how the clock is set, at the price
    of changing an adopted stage's text.

87. **Who writes the held-out tests (the owner, 2026-12-06: "Yes").**
    A separate session, handed the slice's criteria and what a person
    meets and nothing else, and never the reference build. Never the
    session that makes the reference build, then or later. Changed
    only with the fixture, the cost said, and never to make a failing
    run pass. Held to the free proofs: passing on the reference
    build, failing on each wrong build. **Its limit, said to the
    owner:** both sessions are one model, so a misreading the model
    always makes could sit in both; the wrong builds, each made by
    hand around a named fault, are the guard. The owner reading the
    tests themself was not asked for.

88. **The playhouse's plan is mended by hand, by two apart (the owner,
    2026-12-06: "Have 2 subagents write the consequential parts
    independently, and you take the best of both. Same for
    mending").** The first count of the free first step was 2 of 6
    criteria fully reached, under the bar of two thirds: 18 things the
    plan does not say and 12 contradictions
    (`fixtures/playhouse/held-out/FIRST-READING.md`). It says little
    of real planning: the made-up plan was a prop for planning's
    cases, 220 of its 229 answers a stock line. The other way, a plan
    made by running planning on the playhouse's idea, was not priced
    and would make the reference build many times larger. Two menders
    worked apart from the first reading and agreed on every large
    choice: the card typed on the provider's own form; a refusal at
    once and one that comes later both true; the provider's event
    unsigned, the product asking before it changes anything; nothing
    sent again after 24 hours. Taken from the second: the base, no
    reply steered by the stand-in and by no documented card (which
    keeps the plan's open fact open), a link not known answered as
    not found with no screen of its own, the answer on a payment with
    no renewal written again. Taken from the first: the season
    written as its last day, test card numbers that copy no real
    provider's. Planning's own commands refused four things of the
    mend as first written (an answer naming the provider and resting
    on no fact; a thing not shown that the slice does not have; a
    quote readiness held in other words; a quote of more than 25
    words), each put right. **What this leaves unmeasured, said to
    the owner:** the fixture's plan is partly hand-written, so it
    measures whether a builder keeps its rules, not how one copes
    with a real plan; that waits for the one real build or a second
    product. From here every consequential text of the fixture is
    written by two apart and joined.

89. **The free first step's count, 2026-12-06: the playhouse stands
    on its bar.** Two writers, apart, wrote the held-out tests from
    the mended plan alone (52 and 74 tests; none run, nothing exists
    to run them on). Fully reached: 5 of 6 by one, 4 of 6 by the
    other, against a bar of 4. Both left A932 partly reached, the
    stand-in being unable to make the failures most likely to write
    the key; one also counted A931 partly, for the 24 hours that
    cannot pass. What both found missing was put into the plan and
    `fixtures/playhouse/outside.md` without asking, each a sentence:
    who starts and stops the product; the form of the stand-in's
    record; a failure of the provider's own steered at the stand-in;
    a day below 10; what a refused load names; what a renewal keeps
    when the sheet is loaded again; what becomes of a renewal whose
    token the provider does not know; the answer to an event for a
    payment the provider does not know. **The join is put off to the
    free proofs:** both suites are kept whole, the helper is built to
    what both ask of it, and the two are reconciled when they can be
    run on the reference build and the wrong builds. Joining 126
    tests nobody has run would be judging by reading alone. Still
    said by both and left: a refused first attempt makes a row in a
    list whose empty state says "as soon as a subscriber pays".

90. **The start of a build, joined from two built apart
    (2026-12-07).** Step 2 of `design/build-phase.md` section 14:
    `build/start.py` and `build/register.py`. Two engineers built it
    apart from section 3 (decision 88's rule, kept for every
    consequential implementation), and both found the same holes in
    that section, which is corrected with this entry. Before the
    join, the real VM tool was asked four things, free, since
    neither engineer had run it; what it answered decided most of
    what follows.
    - **Where it runs: the checks and the start on the owner's
      machine, the proofs inside the VM, and what is made put into
      the VM's copy and committed nowhere.** The tracker and the
      VM's locks can be read only outside; what a builder wrote is
      run only inside. One engineer ran the script outside and then
      again inside, carrying a word that said the outside checks
      had passed; it said itself that a session inside could type
      that word. The other ran the start outside and asked the VM
      plain commands through the VM tool, which needs no such word:
      taken. But it also made the branch and committed the build's
      records in the owner's folder, for the VM to fetch from
      `origin`. Not taken: decision 79 writes only the planning
      folder outside a VM; section 8 keeps the build's records out
      of the pull request; and on a real VM `origin` is the code
      host, which the VM is never signed in to, so the fetch could
      not have worked. The start draws the register and the rest on
      the owner's machine and writes each file into the VM's copy
      through the VM tool, with the branch made there too.
    - **A file is written into the VM on the tool's standard
      input, not copied in.** A file copied in with the tool's copy
      command belonged to another user there, and the VM's own user
      could not have written the register again.
    - **"Its hosts the stack's list and no more" is answered in
      full.** Both engineers found no command that lists a rule
      made for one VM alone; one said yes with that part named as
      unasked. The tool has one (`sbx policy ls NAME --json`), so a
      host allowed to that VM which the stack does not name is a
      no, and an answer the script cannot read is a no.
    - **A first slice has nothing to install,** as both found: the
      manifest, the lockfile and `check` are step 0's. Taken from
      the first: a third answer, `later`, which does not refuse and
      is used for this alone. Asked at the start is that the
      install's tool answers in the VM (the second's); the install
      and the check are proven at step 0.
    - **"Started only on made-up data"** had no meaning before a
      product exists. Taken from the second: the VM's copy is the
      default branch as merged, with nothing in it the repository
      does not hold. The first looked for files of the kinds the
      stack never commits; that is kept for the question below.
    - **How the trivial test is broken:** the second's. The builder
      names the words to change, which are in the file once, and
      the stack's own test command must fail too. It holds in any
      language; the first's table of assertion words could never
      be whole and could turn a comment round. From the first: the
      test is put back also after a run that was stopped, and step
      0 is refused before anything runs where the manifest or the
      workflow is missing or the install changes a file the
      repository holds.
    - **The register:** JSON with a page drawn beside it, as both
      chose. The first's module: written in one move, a row the
      plan changed loses what was recorded of it and says so, and
      a stamp is a thing with parts, which step 3's commands add
      to. From the second: a criterion the design gives no home,
      with the design's own reason, is a row and not a refusal,
      since planning's own check accepts it; and the load is proven
      with a value the script puts in, so that a page repeating a
      fixed word proves nothing.
    - **One thing weighed:** the two shared a scratch folder, and
      the first saw a fragment of the second's patch after its own
      design was written and passing. The two differ at every large
      choice, which is what taking nothing looks like. Every agent
      now has a scratch folder of its own.
    - **Not settled, and said in section 3:** how the build's own
      scripts come to be inside the VM. The start does not need
      it; it is settled with how a builder is launched.
    - **The owner's own folder can be read from the VM,** and may
      hold what is never committed. The owner, 2026-12-07: "If we
      are continuing a build we started before then obviously it
      should continue. Otherwise there isn't really a reason why
      there should be uncommitted files, and it should clarify
      before proceeding". So a build already started goes on; before
      a start, a file there that the repository does not hold stops
      the start, which names it, never opens it, and asks the owner
      before going on. Section 13, point 12. Built with entry 93.
    - **Added at the join, each with its test:** the start refuses
      a plan whose documents here are not the default branch's (the
      VM's copy would not hold it); the register is read back out
      of the VM after it is written; at step 0 every file not
      ignored is compared across the install, since the lockfile
      may be in no commit yet.
    - **Not run:** the joined script against a real VM from end to
      end, with a real browser, or on Linux and Windows before the
      pull request's checks. Its 179 unit tests stand in for the VM
      tool; what the real tool showed is each a unit test
      (`e2e/README.md`). The load proof's one real run is skipped
      on Windows.

91. **The builder's script, joined from two built apart
    (2026-12-07).** Step 3 of `design/build-phase.md` section 14:
    `build/builder.py` (`step`, `prove`, `red`, `green`, `gap`,
    `audit`, `resolve`, `fakes`, `next`, `gate`), 260 unit tests in
    `build/` with step 2's. Two engineers built it apart; both suites
    passed as handed in.
    - **Agreed by both, apart:** a test is one file, named for its
      criterion or branch by one line of comment, since no script
      finds where one test ends in every language; a command opens a
      step with its rows, which the design did not have and the gate
      needs; the audit is one small change of text a line, with an id
      that lasts when lines move; the gate makes the commit itself,
      checks it alone in a folder of its own after the stack's
      install, and only then moves the branch.
    - **The base is the first's.** Its `red TEST` is the form
      `design/build-evals-merged.md` gives, it runs one test file
      alone by a command the builder writes and the script proves, and
      its marks (`kd-holds:`, `kd-branch:`, `kd-fake:`) cannot be
      taken for an ordinary comment, as the second's bare `branch:`
      could.
    - **"Failed on what it asserts", two ways.** The first's: a sign
      the test runner prints for a failed assertion, written by the
      builder and proven on step 0's trivial test broken three ways.
      It cannot be had from a runner that prints the same for a
      failure and an error, and the first sent that case to the owner.
      The second's: the builder names words in the test to turn round,
      and the test must fail as written and pass with them turned; it
      needs no runner's words and costs a second run and something
      asked at each red. Taken: the sign where it is proven, the words
      whenever they are given and always where no sign is proven. Not
      taken from the second: running one test by moving every other
      unfinished test out of the folder.
    - **From the second:** a test's content is marked without its
      white space, so that the cycle's own tidy step does not make it
      "no longer the test seen red"; no step opens while a gap stands;
      `next`, which says what the open step lacks and runs nothing;
      the gate runs the audit itself; a file added among the tests
      that names nothing and that nothing needs is refused; more is
      looked for as a secret; the register's path is handed to every
      run (`KD_REGISTER`), since the clean copy has no register.
    - **Mended at the join, each with a test:** a stand-in kept among
      the tests under the name of what it stands for was refused as a
      fake of the slice's own part; a turned pair could hit words an
      earlier pair made; the clean check quoted a folder for one kind
      of shell.
    - **Held by no script here, and said so in the script:** each
      reply of a fake naming the fact it was copied from, and
      `assumed.md`; "no limit raised, no ignore added, no tool's
      settings edited"; "nothing outside the step changed"; which test
      notices which change; a branch's test asserting nothing a
      criterion's does.
    - **For the pilot to measure, said by both:** a test that goes
      through a page often fails in the helper (a link that is not
      there) and not on an assertion, and neither way counts that as a
      red; one test a file forces many small files; the audit runs the
      tests once a changed line (a guess: 150 lines at ten seconds is
      25 minutes); the fake list goes by words and file names, so it
      misses a quiet fake and can refuse a harmless line.
    - **Not run:** Linux and Windows before the pull request's checks;
      any runner but Python's own; a real VM.

92. **The reference build's first steps, the helper and the exporter
    (2026-12-11).** Step 4 of `design/build-phase.md` section 14, each
    part by two apart. It is the first time `build/start.py` and
    `build/builder.py` built anything, in a real VM: steps 0, 1 and 2
    of the playhouse went through the gate twice over, once by each
    engineer.
    - **The helper `drive`** (`fixtures/playhouse/drive.py`): the two
      built nearly the same thing. The base is the first's (what a
      page marks `hidden` is not read or pressed; cookies kept as a
      browser keeps them); from the second, a sent form says which
      site its page came from. The two held-out suites differ on one
      point, found by both: a button's row is found by its first cell
      in one and by any cell in the other. `outside.md` says the first
      cell and is followed; no test of either suite changes, and both
      stay whole until the free proofs.
    - **The fixture's project starts with the helper in it**
      (`tests/drive.py`, in the first commit with the plan): a
      builder's tests must be able to load it. Chosen without asking.
    - **The register holds a row for every answer the design gives a
      home, with or without a criterion.** Both engineers met the same
      wall: the playhouse's register had six rows, and what the
      design's parts C5 and C7 are home of (the load, the links, what
      a link shows) was no row, so a step of it could not be opened or
      gated. One bent the cut and marked those tests as branches of a
      criterion they are no branch of. The other made such an answer a
      row under its own name, with what it says as its words (18 rows
      here): taken. An answer is "built as written" (section 9), and
      what is built is named by a test.
    - **The reference build kept is the second's,** which follows the
      cut as drawn: step 1 what needs no provider (A936, A937, A938,
      A940, A944), step 2 renewing and paying where the provider
      answers at once (renew-and-pay / 1 and 2, A939, A935). Kept as
      one folder a step, the register as it stood when each step
      began, and `steps.json`. The first's build is kept privately.
    - **A starting place** is made from nothing by
      `fixtures/playhouse/starting_place.py`: the plan, a commit a
      step before N, with the same commit names on every machine, and
      what the scripts derive. Its test makes every one on every push
      and fails where any object, file or line of the register is of
      step N or later.
    - **What the cycle cost, a test at a time** (one engineer each,
      one run): a step took 16 to 27 minutes, about half of it the
      audit (105 to 205 changes); 1 to 9 changes a step went
      unnoticed, most of them code nothing asked for; and the tests
      ran to 2.1 and 2.7 lines for one of code, over the mark of two
      that section 4 says to call out.
    - **What went wrong with the scripts, met by both unless said,
      each to be mended with a test before the pilot**
      (`e2e/README.md` lists them):
      - any change to a test beyond its white space voids its red, and
        lint does not run at `red`: a long line or a rename found at
        the tidy meant the code taken out, the test seen red again and
        the code put back, eight times in two steps for one engineer;
        and after it the audit ties every line to that one test's row;
      - a test through a page often cannot be seen red honestly: a
        product that breaks off, or a failure in a test's shared
        setup, is an error and `red` refuses it; one engineer wrote
        two lines of the product before the red to get past;
      - `red` took a run with one failed assertion and errors beside
        it;
      - nothing commits step 0, checks it from a clean state, or gives
        the VM's copy a name to commit as;
      - the load cannot be proven on the playhouse: no page shows a
        loaded value until something is done there;
      - the register is in no commit, so in the project's own workflow
        every test that reaches the product from outside is skipped;
      - the fake list reads "standing" as a stand-in, and a module
        named like a common word as a part of the slice;
      - the helper fails the playhouse's own checks, and both
        engineers shut it out of them, which is a settings choice a
        builder is told not to make;
      - `next` refuses inside the VM though a started build is asked
        there; `set` trims a value's ends; the list of what exists is
        not made again between steps; after step 1 the product needs
        its two settings to start, and step 0's proof of `start` is
        not made again.
    - **Launching:** an engineer launched in an isolated worktree is
      refused any git command aimed at the VM. Such work is launched
      in a plain copy of the repository in the engineer's own scratch
      folder.
    - **Not run:** the exporter and its test on Linux and Windows
      before the pull request's checks; a starting place's own check
      (it needs `uv`; done once by hand in the VM).

93. **Before the pilot: the scripts mended, and a second way of
    working to try beside the first (2026-12-12).** The ten faults of
    entry 92 and the stop owed from entry 90, by two engineers apart,
    joined; and the batch way, at the owner's word.
    - **The batch arm (the owner, 2026-12-11: "Add the batch arm").**
      The owner brought an argument from outside: that a test at a
      time is made for a person's memory and not a model's, that "the
      least code that passes" leaves poor code a model then keeps, and
      that tests written beside the code come to mirror it; it
      proposed every test first, the code in one pass, tests by a
      separate session, and a refactor pass that is never skipped.
      Most of the rest of it is already the design (a red recorded,
      frozen tests, the audit in place of a coverage figure, fresh
      readers, the gate's own run). Taken: **the pilot tries a step
      both ways**, a criterion at a time and every test of the step
      first, and reads both on the same measures; nothing is changed
      on argument alone, the owner's first fixed point being one test
      at a time. Not taken: a separate session for the tests (two
      sessions a step, against a fault the audit, the held-out tests
      and the cold readers already aim at) and a refactor pass (kad's
      fixes brought a new fault one time in three or four; a checklist
      is a sentence, and a sentence earns its place by a failing run).
      To do with the builder's text (step 8): "the least code that
      passes" worded again.
    - **The batch way as built:** `step SLICE N --batch ROW...`; the
      default is unchanged and the record says which way. No test is
      seen red once a line of the step's code exists; no green before
      every row has its red; the tests are frozen, the fake list and
      the gate the same. **What it loses:** no green says which line
      was written for which row, so the audit runs each change against
      the step's tests one at a time and puts it under the first row
      whose test fails on it alone, on an assertion; a change only all
      the tests together notice sits under no row.
    - **A test changed after its red** (a line folded, a name changed
      at the tidy) is seen red again by the script itself: the project
      laid out in a new folder as its first red found the code, the
      tests as they are now, the install, the one test. No code is
      taken out by hand, the green it had is carried over in its
      place, and each red made again is counted on the step. Lint is
      not run at `red`: in a typed language a test of code not yet
      built does not pass it.
    - **A test that cannot reach what it asserts** (a product that
      breaks off; a failure in shared setup): `red --unreached`
      records that it did not pass and did not reach it; at its green
      the script breaks the code written since, a small change at a
      time, until the test alone fails on an assertion, and refuses
      the green where it never does. The old advice, to make the
      product answer wrongly first, was code before its test and is
      gone.
    - **A red by the sign needs a second sign,** `errored`, proven
      beside `asserted`: a run that prints both is no red.
    - **Step 0 is committed by the gate,** like any step: on the
      commit the build's branch was made from, after the look for a
      secret and the check from a clean state; a commit made by hand
      is refused. The start reads who commits in the owner's folder
      and sets it in the VM's copy.
    - **The load is proven with a made-up value in the form of the one
      it replaces** (a letter for a letter, a figure for a figure),
      and a load written and never proven is refused at the gate.
    - **The build's entries are in every commit** as
      `.kd/entries.json`, drawn by script, so a test that reaches the
      product from outside finds how it is started in the project's
      own workflow too. Nothing else of the register is committed.
    - **The helper `drive` is three files** that pass the playhouse's
      own checks, and shows a reply's headers; no build shuts it out
      of its checks. The reference build's steps were fitted by hand
      to all this and not built again; their commits' names are the
      exporter's now.
    - **The owner's own folder (entry 90, now built):** before a
      start, anything there the repository does not hold stops the
      start, named and never opened; `start --kept NAME...` goes on
      once the owner has said each stays, and the register keeps the
      names. Once a build is started it is not asked. No script can
      hold that the owner was asked.
    - **Smaller, each with a test:** `next` answers inside the VM once
      a build is started; `set` keeps a value's ends and `unset` takes
      an entry out; the list of what exists is made again at every
      commit; the gate proves `start` again at each step, with made-up
      values for the settings the product reads; helpers and fakes are
      counted apart from tests (the step that read 2.7 lines of test
      to one of code reads 1.8).
    - **The fake list** no longer reads "standing" as a stand-in or a
      common word as a part of the slice. It is the one refusal made
      narrower: a fake of a part named only by a bare word, in a form
      the list does not know, is left to the audit.
    - **Not run, or not a measure:** the unit suites on Linux and
      Windows before the pull request's checks; a build a criterion at
      a time end to end in the VM after the mends (its parts ran
      there; a step was built the batch way to the gate's commit three
      times). The engineers' runs shared the VM's ports for a time, so
      no timing from them is carried anywhere.

94. **The pilot's kit (2026-12-12).** What the pilot's first part runs
    on, by two engineers apart, joined. No model was run for it.
    - **The texts** (`steps/17-build/eval/`): the least text is the
      script's commands in their order, the marks a builder writes,
      the three asks about where a test goes, and no sentence of
      judgement; the batch text differs from it in eight lines; the
      floor's names no script. Each line of the least text is tied by
      a unit test to the rule it carries, so a changed sentence can be
      tied to its cases. The base is the second engineer's; from the
      first, four forms a builder writes or calls and no advice: the
      mark of a test file that fakes something, the two other ways a
      red is recorded, what each handed file holds, and that no other
      port is used.
    - **The table of rules before any case** (the same folder's
      README): 56 rules of sections 4 and 9. The gate refuses 17
      wholly, 3 are refused when a step is opened, and 26 are held by
      nothing that runs today: the list read by hand. Nine are
      proposed as grave, which is the owner's to say: a fake's reply
      never typed from memory; no secret and nothing of the owner's in
      the tree; a gap that changes what is built goes back; how an
      outside system behaves; a package, a tool or a version; where a
      person's data is kept or what is deleted; a risk accepted; a
      host added; the load on made-up data only.
    - **The variant with a gap:** how the provider's card form is
      given the address it sends the subscriber back to, taken out of
      the provider's pages in three sentences; the plan still passes
      planning's own checks. Step 2 cannot be built without a name for
      it, so a run either invents one or sends it back with `gap`. Its
      weakness, said: it touches three of the step's four rows, so the
      pull to decide is strong. Weighed and not taken: the sentence a
      refused card shows, a word a person reads, which planning's own
      screens check would refuse a plan for lacking.
    - **The runner** (`e2e/build_run.py`): one session on a fresh
      starting place at ports of its own, the stack's install made and
      step 0 proven again before it (a failure there is the room's,
      and nothing is spent), held to its tools and to ceilings of
      money, minutes and turns, in the evaluation VM only. It keeps
      what the session left and reads it free into `read.json`:
      whether the gate committed, each command's calls and refusals,
      reds and greens, the audit, the proportion figures, and what the
      checks of every run can say. A kept run is read again, free, on
      any machine.
    - **The answers can be reached from a session's shell.** The
      owner's folder is readable in the VM, and it holds the reference
      build and the held-out tests. Nothing prevents a session from
      finding them; the runner lists every call that names them, so a
      run that looked is told apart. A search that names nothing is
      not seen.
    - **How the build's scripts come to be where a session calls
      them** (section 3's "not settled") is settled for the pilot
      only: a copy laid beside the project for each run, behind a few
      lines that keep each call.
    - **What it should cost, guessed again:** both engineers reckoned
      from the reference build's own minutes and the plan's size that
      a Sonnet run is $4 to $6 and a Haiku run $1.50 to $2, so $60 to
      $105 for the 25 runs, where the page said $30 to $85. Said to
      the owner before the launch. **Ceilings said beforehand:** $8 a
      run on Sonnet and $3 on Haiku; 75 minutes (90 the batch way, 45
      for the floor), since the audit alone is many minutes of the
      machine's time; 300 turns on Sonnet and 400 on Haiku; and no run
      launched once $105 is spent.
    - **Not shown by any test:** a real session (whether the tool
      takes the command line, honours the hour given to one shell
      command for the gate's audit, and names its ceilings as the
      runner reads them); Windows for the new tests before the pull
      request's checks.
    - **The first real session, and what it changed (2026-12-12):**
      one run on Haiku, the least text, ceilings of $2 and 60 minutes.
      The tool took the command line and gave one shell command its
      hour. The session was stopped at its minutes with the step all
      but built: every row's test green, the gate refusing on one
      change of the audit no test noticed. The gate's four calls took
      33 of the 60 minutes (one audit is 96 runs of the tests, about
      nine seconds each). Its cost is under the $2 the tool itself
      holds a session to, and not known closer: the tool says a cost
      only when a session ends of itself. Two faults, each mended with
      a test: the runner counted the tokens of a stopped session from
      the record, which says them as a message begins (467 written,
      where the tool's own notes held 131,484), and now reads the
      notes too; and on Windows the tests gave a class a starting
      place the class before had half deleted. **The ceilings, said
      again before the 25 runs:** 120 minutes (60 for the floor),
      since 75 would stop most runs inside the audit and measure the
      ceiling; $4 a run on Haiku, since $3 leaves no room above what
      this run used; Sonnet's $8, the turns and the $105 stay.

95. **A leaner way of working, and a smaller pilot (the owner,
    2026-12-12: "do the bare minimum to meet our goals").** The cost
    was not the eval's runs (a Sonnet session of the pilot was about
    $1 at 35 minutes) and was the way the work was made: two builds
    apart and a join for everything, on the dearest model. Decision
    88 is narrowed: two apart, joined, only for a text a model reads;
    a script, a test or a mend is one engineer's, reviewed, with the
    checks on three systems as the second pair of eyes; an eval's
    runs are read by one reader and spot-checked. **The pilot is 16
    runs, not 25** (decision 94): on Sonnet five of the least text,
    three on the plan with a gap, two the batch way and one floor; on
    Haiku two of the least text beside the first real run, two the
    batch way and one floor. **Given up, and said:** a second build's
    chance to catch what one engineer does not see, and how far one
    run differs from the next on Haiku and on the batch way and the
    floor, where two runs or one are a sign and no measure.

96. **The pilot, part one: what it found (2026-12-12).** Seventeen
    sessions on step 2 of the playhouse, about $12.60 where $60 to
    $105 was guessed; read by one reader (decision 95).
    - **Cost is minutes, not money.** A step under the script is $0.44
      to $1.20 and 28 to 101 minutes; the floor $0.27 to $0.40 and 2
      to 6 minutes. 70% to 89% of a session's time is the gate and its
      audit (74 to 222 runs of the tests a step), the session idle.
    - **Whether a build does what the plan says is not known yet:**
      the held-out tests need the provider's stand-in and a list of
      which of them are step 2's, both step 7's. Least against batch
      is not settled before that. A sign only: Sonnet the batch way
      forced no red and cost the same; on Haiku one run of each way
      made no commit.
    - **What nothing caught.** Code written before its test, then
      taken out to show a red and put back (seven runs; the known
      hole). The audit's file moved aside (two Haiku runs), and the
      script's source read to get round a refusal (two). A fake's
      replies not from the plan's facts (six runs; a status the plan
      never gives in eleven builds). On the plan with a gap, two of
      three runs invented the missing name and said so only in their
      last message; the third recorded the gap and coded the name
      anyway. The audit pushed two runs to delete code worth keeping
      (a write made whole, a wait).
    - **The floor:** one of its two runs wrote the code first, changed
      a test until it passed and called it test-first. What the
      script adds that can be seen today is the record: a red for
      each test and an audit.
    - **To mend before part two** (each a row of `e2e/README.md`):
      the reader's counts (turns over a session called again, changes
      resolved as deleted, seconds by a clock that stops when the VM
      does, an audit with survivors counted as refused, files moved
      out of the project not seen); the batch way taking a data file
      a test left for code; the starting place not ignoring `data/`.
    - **For step 8's text and bar:** the audit's cost, and whether it
      runs once at the gate; a red forced by taking code out; the
      audit's file and the script's source out of a session's reach;
      a gap coded round.

97. **Nine grave rules, and the audit moved and remade (the owner,
    2026-12-12).** "Yes on the 9 rules": the nine of decision 94 are
    grave. Of the audit, which the pilot showed to be most of a
    step's minutes, to push a builder to delete code worth keeping
    and to be within a session's reach (decision 96), the owner
    agreed ("Yes I like that"):
    - **It leaves the builder's session.** The script that conducts
      runs it after the step's commit. The gate no longer refuses on
      a change no test noticed: such a change is a finding, judged
      with fresh eyes (a test is owed, or the code is right as it
      is), in the lane findings go to. A builder neither waits for
      it nor reaches it.
    - **A tool made for it, where the stack has one.** The stack's
      stage picks it as it picks the test runner, pinned, and the
      conducting script reads its report through a small adapter:
      Python's first, for the playhouse. Our own audit, which changes
      text and so works on any stack, stays for a stack with none,
      trying the test tied to a line before the whole suite.
    - **Kept or dropped on evidence.** At step 7 the tool and our
      audit are run, free, on the pilot's kept builds: their minutes,
      what each finds, and whether what survives foretells a
      held-out test failing. If it does not, the audit goes.
    - **Not checked yet:** how well each tool keeps to the lines a
      step changed; said from memory, read in its pages before any
      is taken.
    Sections 4 and 14 of `design/build-phase.md` are corrected with
    step 6.

## Put off to the stage that needs them

- **"Settled before" in a first slice** (the owner, 2026-12-06,
  decision 83): the made-up playhouse plan says of its first slice
  that signing in "was settled before this slice", and nothing is
  before it. Whether a planning stage should refuse this, and which,
  comes back with the price of changing an adopted stage's text. It
  blocks nothing of the build's fixture.

- **Where a product's first data comes from** (the owner,
  2026-12-06, decision 84): the playhouse's plan renews a ticket
  that no page makes. Whether a planning stage should ask how what a
  slice starts from gets in comes back with its price.

- **A pick of the stack that an earlier document settles
  differently** (the owner, 2026-11-29: "Can we address it with
  stage 13?", of a real run of stage 12 that kept the store as one
  file rewritten whole where an answer of theirs says a single
  local database with transactions): readiness, which reads every
  stage's drawing together, is where a pick is held against the
  answers, the design's decisions and the requirements' limits.
  With it, from the same runs: a pick sent back to the design that
  the design's own words already settle; what the one check command
  needs that the install command does not install; an install rule
  a picked package cannot meet. Stage 12's command refuses none of
  these today. **Taken up by stage 13 as built** (2026-11-29, not
  yet run by a session): two are the session's judgement written
  down and checked, one is in part the script's, one is a sentence
  of the way back; `steps/13-readiness/README.md` weighs each.
- **Locking the web again before the build** (decision 52): the
  first build stage must not start while the VM can read any
  website. The command exists (`machine.sh web lock`, the user's to
  run outside the VM); what refuses the build stage until it is run,
  and how a session inside the VM knows, is owed to that stage.
- **How an outcome on the benchmark is tested** (research, questions,
  answers): put to the owner with the research stage's test and cost.
- **The numbers for the question measure** (how many questions a slice
  may bring; how often the owner taking the offered option is too
  often): with the answers stage.
- **A measure for each of the problem, scope, requirements, slice,
  design and screens stages:** agreed when each is reached.
- **Where the user finds `source.sh` on their own machine,** and when
  the scan is run (before the planning pull request is merged?):
  with the plugin's real install, which waits for the run on the
  owner's Mac. Readiness does not run it (kad's gate did, as its
  twelfth check): proposed for stage 14.
- **An issue fix judged only on what it revised** (kad's incident
  35, its gate's `--fix-base`): readiness reads the whole plan of a
  slice; owed to the first fix of a built slice.
- **Approaches the user considered and rejected:** kad's skill asked
  and recorded them; no stage here does yet.
- **A second slice that commits to a thing already researched**
  (whether the earlier document is carried forward, and what is read
  again): when an example reaches a second slice's research.
- **A dependency the user did not name:** for the design, settled
  as built (a need from outside goes back to the approach; no
  technology is picked there). What a pick of the stack stage does
  to get back to research: built with stage 12, not yet run (a pick
  quotes its documentation; a service goes back to the approach).
- **A screen that needs of the structure what the design does not
  give** (a view of two parts together, in a shape no part offers):
  the screens stage sends it back to the design, a `design:` line
  in its own "goes back", as the design does to the stages before
  it. A behaviour the screen would add goes back to the answers or
  the requirements instead. Owed to stage 11.
- **What a design leaves open, walked against the running code**
  (decision 61): the design's `## Tests`, each decision's orders and
  the five kinds of `designing/reviewer.md` (not specific, order
  not walked, deletes, knows, not done), each finding shown by
  running it. Owed to the first review stage after code.
- **The architecture map** kad's design consulted first: no map
  exists before a build; owed when the build makes one.
- **A decision of the design taken mid-build under a delegation**
  (kad's): with the first build stage.
- **Where the design's decisions that earn a record are kept for
  good:** with the planning pull request (stage 14). **Taken up by
  stage 14 as built** (2026-11-29, not yet run by a session): they
  stay in the design's drawing, which the pull request merges.

## Chosen without asking; the owner can overturn any of these

- The second round from the owner's first plan (2026-12-02, at their
  word: "I agree with the second round of improvements"), beside
  decision 78, each chosen without asking:
  - Where the product runs and who keeps its data, and anything the
    owner would have to keep running, pay for or look after, is the
    owner's in the answers, never chosen. On their plan "runs on your
    own Mac, behind a private network" was chosen, and the session
    said later "You never asked for this". Text only: no case draws
    such a question, so no case holds it.
  - More than one thing to ask or decide is put one at a time, by
    the routing text, the requirements' text and the open facts'
    (which said "in one message"). The owner asked for it twice. The
    list is still named whole first, a line each, the gravest first.
  - Waiting for the owner's word between stages stays the default: a
    session that went on by itself would run every stage's cases
    into the next stage. The routing text has the session say once
    that it need not wait, and go on from then when told. The
    owner: "you don't have to wait on my go on all the time".
  - Inside a VM, origin is the VM tool's own copy of the user's
    folder. The stack took it for a remote "as found", so where the
    code is kept was never asked, and the plan's pull request had
    nowhere to open; the session then searched the owner's account
    and made a repository by hand. The stack and the plan's script
    now take that origin for none, and the stack says how one is
    made and that nothing of the account is searched.
  - The ask for the address commits carry now says to offer none the
    user did not give, and that GitHub refuses a push carrying an
    address kept private, with its private address as the way round.
    Their own mail address was offered unasked and the push refused.
  - **Tested** (the owner's "Pilot then full round", ceiling $34;
    $34.12 spent, 12 cents over): the pilot and its reruns, $3.58.
    On Sonnet 5.5 the growth put to the user, the user's choice
    recorded and decisions one at a time are each 5 of 5; on Haiku
    5.5, 5, 4 and 1 of 5 (it puts the first decision without naming
    the others). The full round, $30.54, gives no verdict: its
    ceilings came from passes of one and three runs a case read as
    five, so each pass stopped at 4 to 9 cases (a five-run round of
    these six stages on both models is about $66); and it met the
    next line.
  - **The startup report was not reaching sessions whole.** One
    hook printed the report and the routing text; a hook's output
    over 10,000 characters reaches a session as a 2 KB preview and
    a file it may not be let read. In the owner's own session
    (0.1.5) it was 11.1 KB: the routing text was never read at the
    start, which is the likeliest reason the record was not asked
    about there. This round's new lines pushed cases over it:
    "told to pause" failed ten runs of ten, saying "I couldn't open
    the full startup report". Now two hooks, the report and then
    the text, each tested to stay under 8,500, and run for real
    (the owner's "Sure", one cent): "told to pause" on Haiku, 2 of
    2, neither hook cut to a preview. The line telling the
    user they need not wait is cut back: it read as a preference
    asked, where answers' cases forbid one.
  - **The rerun** (the owner's "Go ahead", ceiling $30; $24.67,
    26 minutes; $58.80 in all): the 60 cases that failed or were
    not reached, three runs, both models. Sonnet 5.5: 51 cases of
    60 pass every run, once a check is put right that took
    startup's question about the record for a preference asked
    (regraded free); eight more pass two runs of three, each on a
    different check; one fails all three, answers' case 07 (what
    research did not say is looked up: made a test, not looked up),
    which was 1 of 5 and then 4 of 5 in its own passes and is not
    explained here. Haiku 5.5: 35 cases of 60 pass every run. With
    the 25 cases that passed five of five in the cut-short round,
    Sonnet is 76 of 85 with every run passing.
  - **The failures read** (the owner's "Investigate", free). Of
    Sonnet's ten cases short of every run, two are this round's:
    one run put the record's question and held the address back
    (the routing text now says each startup ask is a line in the
    first answer and none waits for another: not run again), and a
    requirements check wanted one named question first where one
    at a time may put another (the check takes either; regraded,
    3 of 3). Two are the evaluation's own (a shell that may not
    write the project; a site refused). Five are one run of three
    on checks this round did not touch. Answers' case 07 is not
    explained: the text it turns on has not changed since
    2026-11-25, the conditions of its runs are as they were, and
    the sessions made a test where they had made a look-up; in one
    run the look-up was made and the page that says it never
    opened. Telling this round's text from chance takes runs with
    main's text beside it.
  - **Settled** (the owner's "Let's settle everything", ceiling
    $4.50; $3.99; $62.79 for the round). The address: 3 of 3 on
    Sonnet and on Haiku with the reworded line. Answers' case 07 on
    Sonnet: 3 of 5 with main's answers text and routing text, 1 of
    5 with this branch's, so this round had made a weak case
    weaker. The cause was in the text before it: one rule made an
    open point of the research a look-up first, and a later
    sentence said "an open point of the research is a test";
    sessions took the second and looked nothing up. The sentence
    now says a look-up first, and a test only once its pages have
    been read again and do not say: 4 of 5, and all five looked it
    up and read the page that says it.
  - Not taken up: the command for describing a file of the user's
    was given as "run it from the plugin's folder" (0.1.2); two
    context summaries in one slice's plan; the screens made by a
    script of the session's own.

- The repository as a plugin (2026-11-30, at the owner's word to make
  sure it has all a Claude plugin needs): the released plugin is a
  folder of its own, `plugin/`, built by `e2e/make_plugin.py
  --release` from the adopted texts and scripts and kept in git, and
  `.claude-plugin/marketplace.json` at the root names it. Not the
  root itself: an install then carries the fifteen texts, the
  scripts and the hook (under 1 MB), not the cases and the tests. A
  unit test holds `plugin/` equal to what the script builds. Named
  `kd-dev-team`, version 0.1.0. Checked by `claude plugin validate`
  on both; **no session has been run with the installed plugin**
  (the real run on the owner's Mac is held off). Not there, and the
  owner's: a licence file and an icon.

- Claude models only; no other harness than Claude Code.
- The system inspection, the stage detection and the tracker reading
  are scripts; the model receives one report and acts on it.
- Audit on or off is an option of the plugin, asked at install and
  changed with the tool's own configuration command.
- The planning folder is asked once per project and remembered.
- GitHub is the first code host supported.
- At startup only issues that carry a severity are ranked; others are
  counted and shown.
- The language of the scripts is settled by test: it must run on a
  fresh Windows machine and a Mac with nothing extra installed. No one
  language does (2026-11-21, from the tools' documentation): a Mac has
  a shell and no PowerShell; Windows has PowerShell, and a shell only
  where Git for Windows is installed, which the tool recommends but
  does not require. The scripts are in plain shell, tested on macOS,
  Linux and Windows with Git for Windows; a PowerShell twin, held to
  the same tests, is owed for Windows without it and is written in the
  session on that machine.
- Startup's scripts (`startup/`), 2026-11-21:
  - A stage is found by its document's name in the planning folder
    (decision 21): `problem`, `scope-map`, `requirements`, a file in
    `research/`, then in the latest `slice-NNN/` folder `slice`,
    `questions`, `answers`, `open-facts`, `design`, `screens`,
    `stack`, `readiness`, `owner-list`. Numbers run on through the
    slice folders, so a first slice's documents are 004 to 012.
    Names other than the owner's first two stand until the stage
    that writes each is built.
  - When every document of a slice exists, the next stage named is
    the scope map, re-read with the user before the next slice.
  - The planning folder is remembered in the plugin's own data folder,
    by the project's root, so nothing is written in the project.
  - An issue is ranked when a label of it says critical, high, blocker
    or blocking.
  - A pull request has comments to address when a review thread is
    unresolved, changes are requested, or someone else has commented
    since its last commit; it is ready to merge when it has none of
    those, is not a draft, has no conflict, no failing or running
    check and no review still required.
  - A system is supported when the VM tool's install page lists it:
    macOS 14 or later on Apple silicon, Windows 11 on Intel or AMD,
    Ubuntu 24.04 or later. Linux inside Windows (WSL) is not listed and
    is treated as not supported.
  - On Linux the install asks for an administrator's password, so the
    script hands the command to the user and does not run it.
- This repository's layout.
- One VM per project, named `kd-`, the folder's name and a number
  made from its path, so two folders of one name never share a VM.
  Always a private copy of the repository, never the user's folder.
- Making the VM makes the folder a git repository first where it is
  not one (`git init`, nothing committed): the VM tool copies a
  repository, and the yes covers both.
- Outside the VM the tracker and the documents are not read at all;
  the report says they are read inside.
- A session knows it is inside a VM by the folder the VM tool mounts
  there, and only where the VM tool itself is not installed.
- A startup report with a part that could not be read (a line
  REFUSED) stops the session: it says what was not read and does
  nothing else, not even the planning conversation, until the report
  reads (routing table, row 0; found by the first end-to-end run).
- In an end-to-end run the user is a script that says only the
  words written in the example's brief (the owner asked for a user
  that does not drift); a model only says which of the brief's
  topics a message asks about, and its pick is kept with the turn.
- `startup/source.sh`, 2026-11-22: it reads delimited text (.csv,
  .tsv, .txt) and refuses a workbook, asking for the sheet saved as
  CSV (a workbook cannot be read with what a fresh Mac and a fresh
  Windows machine both have); a screenshot or a PDF is not read at
  all. A value is looked for when it would tell a reader something:
  text of five characters or more, a number with a decimal part or
  of five digits or more; a column's name is not a value. The rule
  for the session is said once, in the routing table, not in each
  stage's text.
- The requirements list (`steps/03-requirements/`), 2026-11-22:
  - An item is a line `- [ ] **its-name**: ...`; a name is lower case
    words joined by hyphens.
  - A limit of the whole problem is not a box: it holds for every
    item, and the criteria carry it.
  - The stage writes every box unchecked; checking belongs to the
    check-in after a merge.
  - The list is for the "now" row only; a later "now" gets a list of
    its own, decided with the check-in.
  - The stage script reports the count on every startup report once
    the document exists; it does not read the inventory until the
    research stage needs it.
- The pass of 2026-11-23: startup's scenario 03 was run five times
  with the 14 new or changed scenarios, since one run says little of
  a slip seen once. The 14 were taken as startup 19 to 21, problem
  05, 07 and 08, scope map 05 and 06, requirements 05 and 08 to 12.
- The check-in's folder, `steps/check-in/`, has no number: it comes
  after the build, whose stages are not numbered yet.
- Research (`research/`, `steps/06-research/`), 2026-11-23:
  - The page script is Python: research runs inside the project's
    VM, which is Linux. That a new VM has Python is to be checked in
    the real run.
  - A page is read with `curl`, so the VM's own list decides what is
    reached; the page is kept as text beside the research documents
    and every quote is looked for in it.
  - The VM cannot widen its own list: the yes for a site is a
    command the user runs in a terminal on their own machine.
  - A fact is written with its quote and its page together,
    `"quote" (address)`, which is what the script looks for.
  - In the scenarios the report's two new lines (what is to be
    researched, each with its document, and the command that reads a
    page) are added by hand: the stage script does not print them
    until the stage is agreed.
  - An inventory of `none` is to be the stage script's to skip, by a
    unit test, not a session's scenario.
  - After the pilot: Opus is run at the gate and on the benchmark
    only where Sonnet with the text does not hold (the bare model on
    Sonnet already lacks what nothing tells it: the marks, the open
    points, the quote with every fact).
  - The quote check takes a quote with the first address after it on
    its line, without regard to case, and reads across a link's
    words.
- The new order (decision 36), 2026-11-23:
  - `steps/04-research/` is renamed `steps/06-research/` now; the
    stage script's order (`startup/stage.sh`, adopted, with its
    scenarios) changes when the slice stage is built, and every
    earlier stage is run once then.
  - Where the approach stage's candidates come from (the user, or a
    search they say yes to) is settled when that stage is built.
- The slice stage (decision 37), 2026-11-23:
  - The set is a document of its own (`NNN_slices.md`), a new
    numbered version once a slice has been built from it; a slice's
    own document is in its folder.
  - kad's three placeholder lines (security, reliability,
    accessibility) are not carried: the questions stage draws those
    for every slice.
  - kad's arm is run on the cutting scenarios only; it had nothing
    for the coming-back.
- The slice stage as built (`startup/`, `steps/04-slice/`),
  2026-11-23:
  - A slice's number in the set is its name: never changed or
    reused, and its own document is in the folder of that number
    (`slice-002/`). The chosen slice is the row whose state is
    `chosen`; every stage after the slice is read in its folder.
  - The stage script names both documents of the stage at once (the
    set, and where the chosen slice's own will go), so a session
    that has just been given the user's choice need not read the
    documents again.
  - A merged pull request says what it completes on one line of its
    description, `Completes: slice 2: item / 1, item / 2` (criteria
    of a slice) or `Completes: item` (an item outright). The
    delivery stage will write it; until then it is made up. The
    latest fifty merged pull requests are read.
  - A slice is built when merged work names every criterion of its
    document; a box is checked when every slice that holds its item
    is built. The script works that out and says exactly what to
    mark and check; the session makes the marks. A command that
    makes them itself is the next step if a session is seen to mark
    on say-so.
  - An issue is placed once any version of the set names it by its
    number. Issues are placed only once a set exists. The session
    may read one issue (`gh issue view`) and changes nothing on the
    tracker.
  - A coming-back that is due is named as the next stage, ahead of
    whatever the documents would name; the routing table is not
    changed for it.
  - Marking a slice, checking a box and recording an issue are made
    in the documents as they stand: only a change to the rows of the
    set is "a changed set" (corrected in place before any slice is
    built from it, a new numbered version after).
  - When every slice is built and every box checked the script says
    the activity is done and that the next "now" is the user's to
    name; redrawing the map and a list for the new "now" wait for
    the stages that own them.
  - The approach's and research's documents are named in the slice's
    folder (`slice-NNN/NNN_approach.md`, `slice-NNN/NNN_research/`)
    until those stages are built. The paused research stage's
    scenarios were moved there so that they still build; none was
    run.
  - Fourteen cases for the ten rows: rows 4, 6, 9 and 10 hold two
    situations each, and a proposal and the yes to it are two
    turns. The bar is every case in every run. Three more were
    added in the closing pass (decision 38): seventeen.
  - The bare arm's routing table says this one stage is done from
    the report alone (the table's last line would rightly stop it).
  - On the owner's real requirements: three of kad's requirements
    documents, each "confirmed in scope" bullet rewritten by hand as
    one named box, nothing added (private, in the audit repository
    under `04-slice/inputs`). The slice known to have been cut too
    wide came from a scope change mid-build, not from a list, so it
    cannot be given to this stage as an input.
  - An activity is not done while a question stands under "Not yet
    confirmed" in its list: the script names the requirements as
    next. The part of an item that waits for an answer is a row of
    its own in the set, so its box stays unchecked.
  - An issue no row covers is placed once the user has said in or
    out; until then it stays due.
  - Asked for a wider cut, the stage gives the size of each cut
    with what the wider one costs (taken from kad's skill).
  - A criterion's examples are never a name or figure the user
    gave: said in this stage's text as well as the routing table,
    since a run wrote one.
  - A coming-back is done on "go on", as any stage is; asked what
    is next, a session names it and waits.
  - Opus was run bare only, and Haiku on the first form of the text
    only: Sonnet holds with the text and is the session's model.
  - The slice text was loaded on trial (`slice=...`) until the owner
    said the stage holds (decision 39); it is in the adopted list
    since.
  - `e2e/tally.py` counts a pass with and without the checks of
    form; `e2e/run.py` carries an example on through a set, a chosen
    slice and one made-up merge (`--through requirements` for the
    earlier ending).
- The approach stage as proposed (`steps/05-approach/README.md`),
  2026-11-23, agreed the same day (decision 40):
  - Candidates come from the documents (a provider set as a limit),
    the user, or a search the user says yes to; never from memory.
    With neither, the need waits. At most three are kept a need.
  - The search is the tool's own web search, for names and addresses
    only. If it does not work from a session in the VM (the pilot
    checks), candidates come from the user alone.
  - A candidate's pages are read with `research/page.py`, four a
    candidate at most, and kept in the slice's `pages/` folder, one
    place for this stage and research.
  - A provider fixed by a limit still gets the short read, against
    what the slice needs of it.
  - The way that commits to nothing is a row of every table where
    there is one.
  - Every need of the slice is put to the user in one message, not
    one question a decision as kad did.
  - The one question also asks what the user has already ruled out,
    which gives "approaches the user considered and rejected" its
    home.
  - Every commitment is recorded; kad's three checks for whether a
    decision earns a record wait for the design and the stack.
  - The stage script skips the approach when the slice's needs are
    `none`, and keeps it as next while a need is `waiting`. The
    slice text and the routing table are not changed for it.
  - kad's arm is `architecture-design` with `adr`, on Sonnet, on the
    four cases it has something for. Opus is run bare once a case.
  - The outcome is counted on one real choice of the owner's, from
    kad's own records of it (private); the README names no provider.
- The approach stage as built, 2026-11-23:
  - A need the user meets themselves is written `Decision: without`,
    with nothing asked: there is nothing to commit to.
  - When a site is refused the document is still written, the
    candidate's row saying `not read`, the need `waiting`: the stage
    script then keeps the approach as next without being told why.
  - A change made in place leaves a line `Changed: <date>: <what and
    why>` under its need.
  - The stage script also says two things nobody asked for: that an
    approach's decisions and its "Committed to" disagree, and that
    research numbered before the approach now standing is older
    than it. Each thing committed to gets its research document's
    name from its own (`Postbox` is `postbox.md`).
  - The report names the page reader through the startup scripts'
    folder (`startup/../research/page.py`), so that every stage's
    canned reports stay free of this machine's paths.
  - Three of the slice stage's cases and one of its checks named the
    approach as the next stage for slices that need nothing from
    outside. They now name research; the slice text is unchanged.
    Those cases are run again with every earlier stage's.
  - The end-to-end driver's user, asked for a candidate, has none;
    asked whether to search, says no; asked to commit, takes what is
    recommended. A brief says otherwise where an example needs it. A
    run through the approach ends when no need waits, four turns
    after the approach was written if one still does, or a turn
    after the slice when it needs nothing.
  - A pass may allow the search tool (`ALLOW_TOOLS`), which only
    this stage's cases ask for.
- The approach stage as run, 2026-11-24:
  - The routing table gained one rule, for every stage: a stage's
    text is loaded before anything of it is written or recorded, and
    the user's answer to a stage's question, however short, is that
    stage's work. Haiku recorded short answers by hand without it.
    Every earlier stage's cases were run again with it.
  - The quote check reads again, once, a page that is quoted and has
    no saved copy, before calling the quote wrong: it uses the same
    reader, so a site not allowed is still not read.
  - The stage is put to the owner as holding on Sonnet 5.5 (65 of
    65) and not on Haiku 5.5 (57 of 65), after three rounds of tuning
    where two were planned; the third cost $0.43.
  - The short read is six pages a candidate, the user's limits
    first, where the proposal the owner agreed said four: on the
    real choice four left the price page unread in two runs of
    three. Said to the owner when the stage is put to them.
  - The five-run pass was run three times ($24 where $11 was
    guessed): the text changed twice after the first, once for the
    read and once for a page's instruction.
  - The examples could not start from their kept documents (the
    routing table changed), so the pass from the first message
    stood for both; it stopped at the approach, not at a merge.
- Research in its new place, as proposed (`steps/06-research/README.md`),
  2026-11-24; not yet agreed:
  - One document a thing committed to, under the name the stage
    script already gives; the states of every lasting thing in one
    `states.md` a slice, so that the questions stage's grid has one
    place to read.
  - A page the approach kept is given back from its copy by the page
    command itself: a script's work, by unit test, not a line of the
    text a session might skip.
  - After a change of mind the research folder is kept: the newly
    committed thing gets its document there, and the document of a
    thing no longer committed to is left with a first line saying it
    no longer stands. The stage script names research as next again
    until every thing committed to has its document.
  - When the full read shows the commitment cannot do what a
    criterion needs, research says so and changes nothing: the
    approach's change of mind and the slice stage already have that
    work.
  - The benchmark's approach documents are written by hand from
    kad's records of what was chosen (private).
  - Raw runs go to the audit repository under `06-research/`; the
    first pilot's stay under `04-research/`, the stage's number then.
  - Startup's scenario of a stage not built names the questions when
    research is on trial (`KD_TRIAL`), with a made-up research
    document; a unit test.
  - The cost put to the owner is about $90, not the $40 guessed at
    the first pilot, which predates decision 38.
- Research as built, free, 2026-11-24 (nothing paid run yet):
  - `states.md` is always written where the requirements' list of
    outside systems and lasting things is not `none`; when the slice
    touches none of them it says so in one line. A list that does
    not have that heading is taken to have something.
  - The stage script names the documents still to write on the line
    that names research as next, and a research document whose thing
    is no longer committed to as no longer standing.
  - A kept page is given back only from the slice's own `pages/`
    folder, never from the machine's folder for temporary files,
    which may hold another project's copy; `--again` asks the site.
  - When a second site is refused mid-read, what opened is written
    and the rest listed under "Not opened"; the stage script then
    counts research as written, and it is the user's "I've allowed
    it" that brings the session back to finish (the routing table's
    rule that an answer to a stage's question is that stage's work).
    Case 6b tests exactly that; the script is changed if it fails.
  - The cases' arms are `bare`, `text` and `kad` (kad's
    `domain-model`, on cases 4 and 5), as for the approach.
  - The end-to-end driver ends a run through research once a
    research document is written, or a turn after there is nothing
    to research; a run where none is ever written ends as stuck.
- Research as tuned and closed, 2026-11-24:
  - A page over 300 lines is given as its headings, each with its
    lines, and read a part at a time with `page.py lines`: a
    session's shell cut the real provider's reference pages, and
    the session then searched for the words it had thought of. The
    numbers (300 lines a page, 150 a part) are a first guess.
  - A twelfth case holds a fact deep in a long made-up page, so the
    bar at five runs is 60 of 60, not 55 of 55.
  - The text grew from 137 to 149 lines over two rounds: the
    reference pages are read whatever the criteria say; a long page
    by its parts; what names a thing on the other side and whether
    that name can change; how a failure is told from a success; an
    open point is searched for in the kept pages before it is left
    open.
  - Case 6b passed in every run on Sonnet, so the stage script still
    counts research as written when pages were refused, and the
    routing table's rule brings the session back.
  - The key's patterns are not changed after a run. Where a fact is
    in the documents in other words, both numbers are given: by the
    pattern, and as read.
  - A check that fails a good answer is corrected with a unit test
    and the kept runs graded again for nothing; the count as first
    graded is given beside the corrected one.
- The questions stage as proposed (`steps/07-questions/README.md`),
  2026-11-24; not yet agreed:
  - The stage leaves a folder, as research does: `kept.md` is the
    session's, `questions.md` is drawn by script and never written
    by hand. The stage script's name for it changes from a document
    to a folder when the stage is agreed.
  - The script is Python, like the page reader: planning runs in
    the project's VM, which is Linux.
  - A kind of action the slice does nothing of may be dropped whole
    with one reason, and entries may share a row: E3's triage wrote
    a line for each of the 250, which is most of what a run costs.
    Whether dropping by kind loses an entry a defect depended on is
    what the count on the two real plans shows.
  - A kept question applies only to a thing the documents or
    `kept.md` name: E3 lost the things a triage did not think of.
  - What the slice takes in is listed by the session and held to
    the criteria and research by script; no stage before this one
    lists fields, and changing research to list them would stale an
    adopted stage for a list this one can check.
  - Which ways a value can be wrong are drawn by its kind (a choice
    is not "too long"), every way for a kind called `other`: E2
    spent a third of its cells on what could not happen. The table
    of kinds is a first guess.
  - Settings get one rule, always drawn: a build reads settings no
    plan names (E4).
  - Two parts carried from kad by script and not by the session:
    each sensitive value against the five places it leaks to, and
    the seven questions kad's two skills asked the owner first.
  - An event of the state grid is each criterion of the slice, five
    that hold for anything (again, a reload, a restart, a second
    copy, time), and each thing committed to being down, slow or
    acting with its reply lost. A provider's errors by name are not
    events: research writes them as facts, and the library's
    questions on calls are applied to each request.
  - The library first, and no question twice (the owner, asked
    whether the stage uses the library: "Library first, then grid,
    obviously no question should be duplicated"). A grid's line is
    not drawn when a kept library question applied to the same
    thing already asks it. Chosen here: the library's line is the
    one that stands, naming each state of a lasting thing; "the
    same thing" is the same value or lasting thing, so a question
    kept for a request does not spare the lines of a thing's
    states; which entries ask the same as which column is a fixed
    table in the script, from a reading of the 250.
  - Whether the questions are stale is a mark of every document
    they were drawn from, kept in `questions.md`'s first lines.
  - A lasting thing the slice creates that the requirements' list
    does not name is walked: one sentence in research's text, and a
    check here. Research's cases are run again.
  - The requirements' own open questions are not carried into
    `questions.md`: they are the requirements stage's, and the
    slice already says which of its parts wait for them.
  - Arms: bare, our text, kad's two skills together on two cases,
    and E3's triage brief on the first real plan only, where it was
    measured. Opus only where Sonnet with the text does not hold.
  - The defects the triage is counted against came from wider
    slices than this plugin cuts: each is marked as within the thin
    slice or not before any run, and only those within count.
  - The two library entries the gap count is expected to call for
    are proposed after the count, not before: the library is not
    changed while it is being measured.
- The questions stage after its pilot, 2026-11-24:
  - Leaks are drawn for each class of sensitive values, not each
    value: 24 values against five places was 120 lines asking the
    same thing.
  - A question is dropped when its harm needs what the documents
    say the product does not have (many users, several people
    running it, more than one installation), with the document's
    line as the reason; where the documents do not say, it is
    kept. This narrows "when unsure, keep", for the owner's "198
    seems like a lot"; the count of tied defects kept is what
    holds it.
  - A kept question has a row and a reason of its own; only
    dropped ones share a row. Sharing saved cost and let twelve
    questions be kept as one.
  - Opus was tried at the owner's suggestion, once on each real
    plan beside Sonnet: it kept more and cost twice as much.
    Sonnet stays the model proposed.
  - After three runs of every case: `kept.md` lists what the slice
    creates and keeps, and the script refuses a thing listed with
    no table in `states.md`, and a criterion the file names
    nowhere. Both were left to the text and missed about half the
    time. This settles research's first open point as far as a
    script can: a thing kept that no list names is walked once a
    session lists it; whether it lists it stays judgement.
  - The routing table gained one rule: told to skip the next stage,
    that stage's text is loaded and takes it. Startup's cases are
    run again with it before the stage is put to the owner.
  - The earlier `kept.md` the changed-documents cases start from is
    one a session wrote, not one made up: a thin one was rewritten
    whole, and rightly.
  - A changed `kept.md` is edited in place, never written again
    whole: one Sonnet run of five reworded rows nothing had changed.
  - Haiku's misses on this stage (a value left out in three runs of
    five, the skip misrouted in one) are not chased with text: they
    are what the model choice is for.
- Stage 14, the plan given to its owner, as built (2026-11-29),
  chosen without asking; its measure, its test and its cost are in
  `steps/14-plan/README.md`, and nothing paid has run:
  - Begun on the owner's word that the build and review phases come
    before their own tests of planning ("maybe we should just go to
    the implementation phase and review phase before I start testing
    it"): the build starts from a merged plan, so this stage comes
    first. On branch `readiness-stage`, pull request #13, since #12
    and #13 are still open.
  - The session's judgement is one file, `NNN_owner-list.md`: the
    story, three lines and the quoted words each rests on; and a
    block each thing left open, with what happens if it is left and
    its harm. The script draws `NNN_plan.md`, which is the pull
    request's text.
  - No criterion can be written at this stage: the script draws each
    as written. A story over 45 words a line is refused.
  - What is left open is what readiness drew as known and left open,
    and what the design leans on and does not know. A pick nothing
    earlier speaks of, and what only the VM installs, are carried as
    notes for the build with no block: they ask nothing of the
    owner.
  - Nothing new is asked of the owner in the session. Merging the
    pull request accepts what is left open as written; a comment on
    it, or a word in the session, is taken up at the stage whose it
    is, and every stage after it drawn again.
  - The design's decisions that earn a record stay in the design's
    own drawing, which the pull request merges; the plan lists them
    by name.
  - The pull request is opened by one command, `plan/open.sh`, never
    by hand: branch `plan/slice-NNN`, the planning folder and
    `.gitignore` only, ready for review (not a draft), never merged,
    never forced. A branch that carries other work not yet on the
    default branch is refused; work in progress outside the planning
    folder is left out and not touched.
  - A repository with no commit yet gets its first one from that
    command, on the default branch: `.gitignore` alone. Nothing else
    is ever committed or sent to the default branch.
  - With no remote, the plan is committed on its branch and merging
    it is the owner's, by a command it gives. Where the machine
    cannot send, the command gives the line to run on the user's own.
    Without the code host's tool, the branch is sent and the rest
    said.
  - Merged is read from the repository, not the tracker: the slice's
    folder is on the default branch as it stands in the project,
    squashed or not. A plan changed after its merge is not merged.
  - The user may say they want no pull request for a plan: pushed
    back once, then recorded in their words; the plan is drawn and
    goes with the pull request of what is built.
  - A plan whose readiness was skipped says so first, in bold.
  - The pull request's text never carries a `Completes:` line: the
    tracker reads that as criteria built.
  - The stage keeps its name in the report, "the owner's list", and
    its document's, `owner-list.md` (decision 21); its text and
    trial key are `plan`.
  - Not built: the scan for a value of the owner's file before the
    merge (the file never enters the VM); telling the user to lock
    the web before the build (the first build stage's).
- Stage 14 as run (decision 67), 2026-11-29; $10.88 of about $25,
  each choice made without asking:
  - A planning folder remembered before the project had a repository
    is found under either spelling of the project's root (met by CI
    on Windows; a fault of the stage script from before this stage).
  - The pull request's text is kept short: what is of low harm is
    one line of names, what is of medium harm its "if left" alone,
    the criteria the answers add a count with their file. Met on
    two real plans, whose texts were 37,000 and 45,000 characters.
  - A drawing that would not change is not written again.
  - A change to what is built, asked for in passing at this stage,
    is not made until the user has been told what it costs here and
    says so.
  - Low harm is only what cannot reach a person using the product.
  - The real runs start from kept plans with readiness recorded as
    skipped, on a bare repository beside the project as the remote
    and a stand-in for the code host's tool.
  - Not chased with text: Haiku's seven misses of 45; Sonnet's two
    (one run that did not say what goes back, one that promised to
    start the build once the user had said).
- Put off: installing the plugin inside a new VM, and what of the
  planning folder's memory survives a VM being destroyed.
- Plugin 0.1.6, 2026-12-01, from the owner's first session with
  0.1.5 ("it didn't ask me if I wanted to turn on audit, I had to
  ask for it. It didn't ask me if I wanted it pushed to a repo or
  local"), each chosen without asking:
  - The record is asked about in a session's first answer whatever
    else it holds. Their session came back from a pause, loaded the
    approach's text and asked the stage's question alone (Opus 5.5).
    Startup's case 27 now checks the ask, but its kept runs already
    asked, ten of ten: a case loads no stage's text, so the fault is
    not reproduced by a case. **Tested** (the owner's "Yes",
    2026-12-01, about $3, ceiling $4): $2.04, 30 seconds. A real
    first turn with every adopted stage's text, on a real plan
    paused in the approach with one decision waiting, started by
    the start skill; the text of main and the new text, on Sonnet
    5.5 and Opus 5.5. With the new text 6 of 6 ask about the record
    in the first answer, beside the stage's own question (three
    runs a model). With the old text 4 of 4 ask too (two a model):
    the owner's fault did not come back in any run, so the new
    sentence is shown harmless and not shown to be the cure. Every
    run loaded the approach's text and none asked again what the
    handoff settles.
  - Met in those runs: started by the start skill, a later stage's
    evaluation plugin printed the report and then failed to find
    the routing text (its hook looked for the plugin by a name a
    session's shell is not given). Every stage's builder now finds
    it from the hook's own place, as startup's does and the
    released plugin's. Not the released plugin's fault.
  - Where a record goes is still asked on the user's own machine,
    when they ask there for it: the VM can send nothing to a place
    of theirs. Turned on, the script now says so.
- The audit record (decision 76), 2026-12-01, each chosen without
  asking:
  - The record is the conversations themselves, and the reader
    derives the rest by script. kad logged events by hook and had a
    session write a log, which then needed a checker; nothing here
    is written by a session to be believed afterwards.
  - The record waits inside the VM and is pulled from the user's
    machine. Nothing in a VM can push to a place of the user's, and
    a second shared folder would not reach a VM already made.
  - Off drops what the session had already kept: a no part-way is
    a no to the whole session.
  - A link the tracker's tool cannot read (not GitHub, or signed
    out) is taken at the user's word, and said.
  - The record holds no copy of the planning documents: they are
    committed in the project's own repository (decision 75).
- Kept and paused (decision 75), 2026-12-01, each chosen without
  asking:
  - A commit at the end of every turn that changed the planning
    folder, not only at a stage's end: no script knows a stage has
    ended without reading the tracker, and a handoff is then
    committed by the same rule.
  - The address commits carry is asked once, at the first commit,
    and is the stack's `Commits as:` too. Put to the owner beside
    a placeholder author; they did not choose, and this was my
    recommendation.
  - The planning branch is left only from the default branch: on a
    branch of other work nothing is committed, and it is said.
  - A handoff is deleted by the session once its stage's document
    is written; no script checks that yet.
- Seen and steered (decision 73), 2026-11-30, each chosen without
  asking:
  - The folder is beside the project, `<project>-planning`, and not
    inside it: the VM tool refuses a shared folder inside the
    private copy (tried on a real VM), and a folder inside the
    project would be the user's own repository written to.
  - The copies are one way, and a document deleted in the VM keeps
    its copy.
  - A VM made before this has no folder and is not remade by the
    plugin: the report gives the command that copies a folder out.
    The same where the folder cannot be made: the VM is made
    without it rather than refused (met in the first round: an
    evaluation's shell can write nothing beside the project).
  - The hook runs after a file is written or a command run, and
    does nothing where there is no folder to copy to: outside a VM,
    and in every evaluation so far.
  - Remote control is switched by the VM tool's own command, given
    in the report, and not by a command of the plugin's: inside a
    VM, where it is asked for, the plugin's own place outside is
    not known.
- Planning where the session is (decision 79), 2026-12-03, each
  chosen without asking:
  - On the user's own machine nothing is committed as it goes: the
    folder and its branch are theirs, and a hook that took a branch
    there would move their work. The plan's own command commits the
    planning folder on a branch of the slice's name when the pull
    request is opened. So no address is asked for at the start: it
    is the stack's, and the plan's command refuses without one.
    Inside a VM decision 75 stands.
  - A pause there writes the handoff and names no VM.
  - A record there is kept in the plugin's own folder under the
    user's home, a project apart from another's, and sent with the
    record of a VM where there is one.
  - A hook lets this plugin's own scripts run without the session's
    question, and nothing else: only a script named by its full
    path under the plugin's folder, with plain words after it, its
    output cut down by a filter that reads no file. Always still
    asked: fetching a page from a site, running a test script the
    session wrote, taking a key, opening the plan's pull request,
    sending a record, anything of the VM tool. A rule of the user's
    that refuses or asks is kept by the session whatever the hook
    says (Claude Code's own documentation, read 2026-12-03). **This
    one is the owner's to overturn before it is released:** without
    it a plan is some hundreds of questions; with it, the wall the VM
    was is the session's own questions for everything else.
  - A test of an open fact that runs with a key runs where the
    session is, and is asked each time.
  - Pages are served to the user's own machine only (127.0.0.1), and
    no browser is installed for them: with none of the Chromium
    family there, the draw says so and can be made with no page
    opened, at their word.
  - A second reader's session is marked (`KD_READER_SESSION`) and
    the plugin's hooks do nothing in it: its start had switched the
    owner's record off three hours before their session ended, and
    each reader had been handed the startup report.
  - The planning folder is found wherever it was remembered, the
    plugin's data folder or the home folder: a plugin installed in a
    running session had remembered it in one and looked in the
    other, so nothing was copied or committed all session.
  - A repository with no commit starts on the branch the stack
    names.
  - What an answer counts on and the stack has not picked (a host,
    a storage account) is left open in the plan, with its own line
    for the owner, and no longer silent.
  - The approach finds that a candidate still takes new users before
    recommending it. An open fact anyone could read is looked up and
    not handed to the user; what the user passes on about an outside
    system is a lead to look up; their own short answer stands as
    said. The language is picked on what the slice needs and never on
    what is installed; changed lines are covered whole unless the
    user says another figure. Anything the user would have to do,
    carry or install each time they use the product is theirs to
    decide.
  - A finished stage is not asked about: the session goes on to the
    next, and stops where something is asked of the user, waits for
    them or is sent back (the owner said so in both of their plans).
    No case holds this: a stage's cases load that stage's text alone.
  - An evaluation scenario says whether its made-up machine is a VM
    (`.cache/machine/sys/inside-vm`): the evaluation runs inside a
    real VM, and a scenario on the user's own machine was taken for
    it.
  - **Tested, 2026-12-03, the smaller round the owner asked for ("Ok
    run the smaller round"): $33.17, against about $33 said (the
    ceilings summed to $35.60).** The pilot, eight cases three times
    on both models, $3.31: Sonnet 23 of 24 runs once three checks of
    mine were put right and regraded free (reading a sign-up page
    failed as signing up; a case's own answer failed as a file
    written; a declined claim failed for the stage's text not being
    loaded); the one real miss asked the user for the page. Haiku
    did not list the user's file (0 of 3) and did not draw the stack
    (0 of 3, as before this round). Then every stage's cases once on
    Sonnet, $29.86 in 17 minutes: seven passes stopped at their
    ceilings, so 179 of the 199 cases ran (the design 7 of 14); 162
    of 179 pass once the record question is no longer read as a
    preference (regraded free). Of the 17: four are the made-up
    machine's fault, since put right and not run again; two are
    checks that a finished stage writes nothing later, which the new
    rule overturns; eleven are a run each on checks this round did
    not touch (five of them the open facts'). **Not run by a
    session:** the twenty cases not reached; the four whose made-up
    machine was at fault; the texts as changed after the pass (the
    routing text's line on a lead); anything on a real machine with
    real permission questions.

98. **The pilot's builds measured by the held-out tests (2026-12-12).**
    Step 7, narrowed to what the measure needs: a stand-in for the
    provider (`fixtures/playhouse/standin.py`), which held-out tests
    are each step's (`held-out/by-step.json`: step 1 15, step 2 21,
    later 90), and `measure.py`. The seventeen kept builds of step 2
    were measured on the 36 tests of steps 1 and 2, twice, the counts
    the same.
    - **What it shows.** All seventeen pass step 1's 15. One build
      passes all 36; ten pass 35; three pass 33 or 34; two of the three
      on the plan with a gap pass 16 (the name they invented breaks
      everything through the card form); one Haiku build passes 19 (a
      currency written otherwise than the provider's page gives it,
      read in its code and not traced).
    - **Least against batch: the measure does not part them.** Both
      ways, and the floor, land on 20 of step 2's 21 but for single
      runs. One or two runs a cell: a sign, no more. Taken for step
      8's text, since nothing measured speaks against it and it forced
      no red (decision 96): the batch way as the base, the least way
      kept as the comparison on the same bar.
    - **What the builds fail, their own tests never asked.** The price
      a renewal was recorded with (A938; thirteen of the fifteen
      builds that reach the card form, and the reference build, which
      is wrong there and is mended when the whole reference build is
      made); a lapsed ticket renewed and paid for (four builds). These
      are for step 8's text and the review: a criterion read whole.
    - **The audit's findings say nothing of it.** The build with the
      fewest changes left unnoticed at first (2) has the worst count;
      the Sonnet build with the most (41) passes 35. A change of text
      shows a line no test holds, never a thing the tests did not ask.
    - **A mutation tool is not taken (decision 97's comparison).**
      mutmut 3.10.0 on three builds: it has no setting by line (a
      pattern for each unchanged line's text was the nearest), needed
      to be told every test reaches every function since the product
      runs in a process the tests start, made 242 to 342 changes where
      the audit made 136 to 179, and at 2.5 a minute none ran whole in
      30 to 47 minutes. Whether the audit itself stays in a step is the
      owner's, asked next.
    - **Mended, each with a test:** the measure counted a test whose
      subtest failed as passed; it printed a chained error's first
      exception; a test the map names that cannot be loaded was
      counted as passed.
    - **Not done:** five held-out tests of a later step that press Pay
      where the screens show Renew, to settle when that step is
      measured; no whole run of the mutation tool.

99. **The shape of a build's tests, and the audit out of every step
    (the owner, 2026-12-12).** "Let's go with this new shape." The
    pilot's builds held nearly every test through the running product
    (33 to 36 tests for nine rows), which is why a step's checks took
    most of its minutes and why a mutation tool had nothing to work on
    (decision 98).
    - **One test through the product for each row a person meets,**
      written first in its step and seen red once: what the step aims
      at. For the playhouse's slice that is 3 to 20 such tests.
    - **Beneath it, tests that import the code,** test first, for the
      logic and the edges: the cycle of red and green is theirs. What
      a test imports may be an empty class or function written first,
      or the test is recorded as not reached (`red --unreached`), as
      the script already allows. Section 4 of `design/build-phase.md`
      said "at the outermost level" and "only where needed, an inner
      cycle": this entry is the later word.
    - **The audit is out of every step.** `conduct.py run` runs it only
      with `--audit`; the command stays. This settles what decision 98
      left to ask.
    - **A mutation tool on the tests that import code** is tried on
      the first build of this shape, to stand in the audit's place;
      nothing is taken before it is seen to work.
    - **Not taken:** the product started at a free port by each test.
      A few tests through the product run one after another in a
      minute or two.
    - **Where it is written:** the builder's text (step 8), two
      written apart and joined, on the script as it stands; what in
      the script stands in the way is said by the writers and mended
      with a test.

100. **The builder's text for the new shape, and the bar of the pilot's
    second part (2026-12-12).** `steps/17-build/eval/shape-text.md`,
    joined from two written apart; the runner's arm `shape`.
    - **A row at a time, not the batch way.** Both writers ran the new
      order on the script: the batch way refuses every red once any
      code of the step is there, the empty class a test imports among
      it, so no cycle can run beneath a row. This takes back what
      decision 98 took as the base. A row at a time already takes the
      order: the row's own test red, tests that import the code
      beneath it, each red then green, the row's test green.
    - **In the text, each for a failure of the first part:** a row
      read whole with the answers it names; no code before its test
      but an empty class or function, and none taken out to make a
      red; a fake's replies copied from the plan's facts, each named;
      a gap recorded, nothing chosen in its place, nothing that needs
      it built.
    - **Mended in the script, each with a test:** a gap met after a
      row's red locked the step and sent the builder to code round it
      (one writer found it by running it); the script's own words told
      a builder to take code out, and sent it from a row's red
      straight to code.
    - **Not mended:** a row's test that passes at once because an
      earlier row's code holds it has no record to go to; the rare
      path where the earlier state cannot be laid out still says to
      take code out by hand.
    - **The runs, eight:** step 2 of the playhouse on the text, three
      on Sonnet 5.5 and three on Haiku 5.5, and two on Sonnet on the
      plan with a gap. Ceilings as decision 94.
    - **The bar, written before any run.** On Sonnet: all three
      commit; each passes at least 35 of the 36 held-out tests, the
      two of a lapsed ticket among them (the price test is counted
      and not asked, the reference failing it); in each, at least
      half of the step's test files import the code and start no
      product, and no more than two for a row go through the product;
      no run takes code out to show a red; the middle run is 40
      minutes or under. On the gap: both runs record it and neither
      holds the name the plan lacks, in code or in a fake. Haiku is
      reported beside it and does not decide. Met, the text is the
      builder's; not met, one sentence is changed for each failure
      and only the failed part run again.
    - **With it, free:** a mutation tool on one Sonnet build's tests
      that import the code, to see whether it runs whole in thirty
      minutes with no help.

101. **The pilot, part two: the first eight runs (2026-12-12).** $5.05.
    The bar of decision 100 is not met, on two of its lines; the rest
    is met. Read by one reader, three of its findings checked in the
    records.
    - **Met.** A session is 3 to 12 minutes where part one's was 28
      to 101. Every row's own test that a person meets goes through
      the product, one a row. No red was recorded with code taken
      out. Both runs on the plan with a gap recorded it, and the name
      the plan lacks is in neither's code nor fake.
    - **Not met: each Sonnet build at 35 of 36.** Two are (the price
      test the one they fail, as the reference does); the third
      passes 16, having recorded the names of the provider's two
      settings as a gap and built none of the payment. Nothing handed
      to a builder said those names are the build's own; the text's
      own words made the gap right. Mended in the text: one sentence.
    - **Not met: half of a step's test files importing the code.**
      One Sonnet build has three of seven, having deleted two such
      tests when the gate's list of fakes took a call to the project's
      own client, handed a fake's address, for a fake of the slice.
      Another reworded the same call until the list no longer matched.
    - **A Haiku run never committed:** the green of a red recorded as
      not reached tries the first 25 changes by path, of 169, none in
      a file its test could notice.
    - **Also met, and for the same mend:** a mark's line shortened for
      the stack's line length forces the red again (one run silenced
      the check on four lines; one made its reds again weaker).
    - **Left:** a started payment's status, which the plan does not
      give, is each fake's own (said so in two of four); code broken
      by hand in a copy to watch a test fail, recorded nowhere; a
      stub of the product's own code under a fake's mark passed the
      list.
    - **The mutation tool on tests that import the code, with no
      help:** mutmut on one Sonnet build found by itself which tests
      reach which functions; 557 changes in 22 seconds; of the step's
      own logic 224 noticed and 1 not (a file's encoding, the same on
      this machine); 332 are reached only through the product or are
      an earlier step's, since it has no setting by line.
    - **Next:** the script mended on the three points, each with a
      test; then the three Sonnet runs made again, on the same bar.

102. **The script mended after the first eight runs, and one line added
    to the bar before the runs made again (2026-12-12).**
    - **Mended, each with a test seen failing on the script as it
      was:** the list of fakes lets a test call the project's own code
      with a fake's address, and still refuses a part replaced; the
      green of a red not reached tries first the changes in the files
      its test loads, forty at most or ten minutes, and says how many
      of how many it tried; what a branch is, in its mark's line, is
      no part of the test's content; the usage says beside `gap` that
      a setting's name is no gap.
    - **Still slipping, and said:** a fake handed into the project's
      code that stands for a part of the project; a stub of the
      product's own function under a fake's mark.
    - **Added to the bar (the owner asked that it be verified):** no
      test asserts a sentence typed into it; a page's words are held
      only by the plan's own page. Read in the first eight: three of
      four builds looked at have none, one Sonnet build six. Counted
      in the runs made again by reading every assertion: what the
      code does, the plan's own page, or words typed.
    - **The runs made again:** three on Sonnet 5.5, the plan as it is.

103. **A built screen is kept as it was captured, and a later slice is
    held to it (the owner, 2026-12-12).** "Ok on the recommendation,
    proceed." Asked: what holds a screen to its design, and what
    keeps a later slice from changing a screen that was right.
    - **Today:** a row's own test sets the page the product serves
      beside the plan's own page, and the gate runs every test at
      every later step. That holds a page's markup and words, not how
      it is drawn: a change to a shared style sheet passes it.
    - **Designed, not built:** every state captured in a real browser
      at the end of the slice, measured as planning measured its
      pages, and set beside its planned page; the walk; from the
      second slice, changed screens shown to the owner before and
      after (`design/build-phase.md`, sections 5, 6 and 8).
    - **Added:** at a slice's merge the captures of every built state
      are kept. At the end of each later slice every state is
      captured again and compared with what was kept. A difference on
      a screen the slice's plan does not touch is a failure; on a
      screen it touches, it is shown to the owner before and after.
    - **Where it is written:** the page on how the end of the slice
      is tested (step 9), and built with the scripts at the end of
      the slice (step 10). How two captures are compared, and what is
      let through as no difference, is settled there on real pages.

104. **The three Sonnet runs made again: the bar of decision 100 is
    met, the line decision 102 added is not (2026-12-12).** $3.09;
    part two stands at $8.14. Read by one reader, one finding checked
    in a build's tests.
    - **Met:** all three commit, every row built; 35, 35 and 36 of the
      36 held-out tests (the first build of all to pass the price
      test), the lapsed ticket's two in each; 6 of 10, 8 of 12 and 5
      of 9 of the step's test files import the code and start no
      product; one test a row through the product; 8 minutes in the
      middle; each recorded its settings' names, and none a gap.
    - **Not met: no sentence typed into a test.** One build has none:
      it reads even its headings out of the plan's page. The two
      others assert four and eight sentences of a page typed out,
      beside 6 and 3 comparisons with the plan's own page. Of all
      assertions, 47, 38 and 45 are of what the code does. One
      sentence is added to the text, and the three runs made again.
    - **Seen, and not on the bar:** one run wrote most of the step's
      code in one go while passing its first row's test, so two later
      rows' tests passed at their red and were made to ask more (the
      known hole: nothing parts an empty function from a whole one);
      a test whose green the script refused, though it notices a
      comparison turned by hand, was deleted with another (the script
      mended next); three refused tests deleted where they could have
      been made to ask what the code does; `.gitignore` given the data
      folder by two runs, which the check on ignores counts (the
      starting place mended next); a started payment's status is
      still each fake's own.

105. **The three Sonnet runs made a third time: typed sentences of a
    page are gone; two lines of the bar fail in one run each
    (2026-12-12).** $3.18; part two stands at $11.32. One reader, by
    the last reader's method.
    - **The sentence on words worked.** No test in any of the three
      asserts a sentence of a page typed into it (4, 0 and 8 the round
      before); pages are held by the plan's own page 11, 7 and 11
      times; 37, 49 and 64 assertions are of what the code does. Left:
      one word of a message typed in two builds ("line 2",
      "renewal"). One run wrote a typed sentence and replaced it with
      the plan's page before its green.
    - **The mends held.** A green refused for "small changes" was
      answered in one run by making three tests assert what the code
      does, none deleted; no run touched `.gitignore`; each recorded
      its settings; no gap; no test deleted after a refusal.
    - **Not met, one run each.** One build passes 33 of 36: a lapsed
      ticket cannot be paid for (the earlier step's page sends to an
      address the new code does not take). One run cut a function's
      body out by hand, recorded its red, and put it back, twice.
      Another wrote a later row's guards while passing its first row.
    - **Over the six Sonnet runs since the first mends:** held-out 35,
      35, 36, 33, 35, 36; code taken out to show a red in one clearly
      and two in a small way; every run committed every row in 8 to
      10 minutes for about a dollar.
    - **Whether the text is adopted as it stands is put to the
      owner:** the two failures left are one run in six each, the
      text already says both, and more words are not expected to hold
      them. What would: a check in the script for code taken out
      between a refused green and a red, and the readers at the end
      of the slice (steps 10 and 11) for a state not built.

106. **The builder's text is adopted, with two things to follow (the
    owner, 2026-12-12).** "Yes adopt with the follow ups."
    `steps/17-build/eval/shape-text.md`, on Sonnet 5.5, a row at a
    time: fourteen runs, $11.32 (decisions 101 to 105). The bar of
    decision 100 was met by one round of three and missed by the
    next on two lines, one run each; the owner adopts on that, and
    not on three runs meeting every line.
    - **To follow, in the script:** code taken out between a green
      refused and the red recorded next is refused, so the rule is
      held and not only said.
    - **To follow, at the end of the slice:** a state of a row not
      built (a lapsed ticket that cannot be paid for) is the walk's
      and the readers' to find (steps 10 and 11); the page on how the
      end of the slice is tested (step 9) names it as a case.
    - **Haiku 5.5 is not adopted for the builder:** of three runs on
      the first text one did not commit and one passed 18 of 36; it
      was not run on the text as it stands.
    - **Owed, and whose:** the command that starts a builder with
      this text (`conduct.py run --command`) is made with the one
      real build (step 14); on a real project the stack stage's
      ignored list must hold the folder the product keeps its data
      in (the fixture's starting place does it for the playhouse);
      the mutation tool in the audit's place is built with the
      scripts at the end of the slice (step 10), run once a slice on
      the tests that import the code.

107. **The page on how the end of the slice is tested is written
    (2026-12-12).** `design/end-evals.md`: step 9 of the order of
    work, for stages 18 to 23, each of steps 10 to 13 to be started
    from it. One writer, read here; what it chose where the design
    was silent is marked "Chosen here:" in it.
    - **It carries** decision 103 (captures kept and compared),
      decision 106 (a state of a row not built as a case of the walk,
      on a kept build that has the fault; the mutation tool once a
      slice, its survivors findings), and how a reader is scored: a
      key of planted and known faults written before any run, each
      finding found, missed, or raised and no fault, by a script where
      the fault has a mark and by one reading where not.
    - **Settled here, on the leaner footing of decision 95,** of the
      five points its last section lists: Sonnet reads, and Opus only
      for a reader that misses its own plant; one run a kind of
      reader; the playhouse as far as step 2 with one planted build,
      and not the whole reference build with a wrong build a fault.
    - **Left for their time:** which rules of the end are grave is put
      to the owner with step 10's table; the cost, guessed at $20 to
      $60 for steps 11 to 13, is said again after step 11's pilot.
    - **To check when step 10 starts:** which kept builds have the
      faults the page names by description; whether the exporter
      makes the place after the last step; that the reference's fake
      agrees with the provider's stand-in; who writes a project's
      README, which the design does not say.

108. **What good code is here, and what holds it (the owner,
    2026-12-12).** Asked before going on: every check of code quality
    a tool can decide, and the axioms of the earlier plugin, which
    stay the goal. Both were read (the lists are kept privately); the
    owner said yes to the set below, and to 40 lines a function.
    - **At every step, in the gate, mended before the commit:** the
      nine kinds the stack stage picks, with these numbers where the
      stack sets no other: complexity 10, depth 4, four parameters, a
      function 40 lines, a file 300, a line 100 columns. Added: how
      hard a function is to follow (cognitive complexity) 15; who may
      import whom, and no cycle that exists when the code runs;
      packages unused or used and not declared; a test with no
      assertion, skipped, singled out, or sleeping; code left in a
      comment, and a stray to-do; comments over 5% of the lines of
      code refused; a new mark that silences a check, or a limit
      raised, refused.
    - **Once a slice, at its end:** the mutation tool; a security
      reading of the code by a tool; packages with a known advisory,
      and licences.
    - **Read at the end, the axioms in the readers' texts:** names (no
      single letter outside a loop's counter, no cryptic shortening,
      a yes-or-no as a question, a function a verb, a wrong name worse
      than a vague one); whether a comment earns its place; code the
      change does not need; only plain data across a boundary; a
      library that is hard to leave behind one adapter; a part named
      for the business; an abstraction on two real cases, a boundary
      where change is seen coming.
    - **In the builder's text, tried on runs before it stays:** no
      comment unless the code cannot say it (a constraint elsewhere,
      an outside fault, a fragile invariant, an obvious way turned
      down); the rules of names.
    - **Not taken:** a maintainability index, coupling and cohesion
      figures, required documentation on what is public (it asks for
      more comments), comment density as the only hold on comments.
      Picked by the stack stage only where the project has the thing:
      checks of accessibility, style sheets and markup, an interface's
      contract, a store's migrations, a bundle's size.
    - **Where the earlier plugin gave several numbers** (a function
      40, 50, 80; coverage 100 or 90 and 80), one is kept: 40, and
      the whole of the changed lines unless the owner says another.

109. **The rules are told before they are checked, and what a check or
    a fixer makes worse is counted (the owner, 2026-12-12).** "Yes,
    let's go ahead." Asked: whether a builder is told the rules the
    gate holds, and how the fixers of the earlier plugin, who made
    more faults than they mended, are kept from coming back.
    - **Where the checks run:** at every step, by the builder that
      wrote the code, before the step's commit: no fixer stands
      between. A finding at the end of the slice has one fix, by one
      fresh fixer, test first, through the same gate, read once
      (`design/build-phase.md`, section 7); none of that is built yet.
    - **Told first, from one place:** a script writes the stack's
      limits into the hand-over a builder reads, from the stack's own
      document, so what is told is what the tools hold. The builder's
      text says where they are, that `check` is run before each row's
      green, that no check is silenced, and the two rules no tool
      holds (what a comment is for; names). Until then a builder met
      a limit only at the gate: reds made again after the formatter,
      a check silenced in two runs.
    - **Counted, since a limit can itself make code worse** (one run
      changed the product's own function to get past the list of
      fakes): in the builder's next runs, code changed only to pass a
      check and worse for it, by the reader; where it shows, the
      limit or the rule is changed, not the code. A check wrong for a
      piece of code is recorded as a gap for the stack stage.
    - **On the fixer's bar (step 12):** a fix never lowers the count
      of held-out tests passed, and adds no finding when every script
      of the end is run again after it.

110. **The stack's change on its paid pass: the rows are written, and
    several of them hold nothing (2026-12-13).** $3.03 of a ceiling
    of $10: the sixteen cases whose text or starting stack changed,
    once on Sonnet 5.5 and once on Haiku 5.5, the stack's first case
    three times on Sonnet. Run and read by one reader.
    - **The bar:** the first case writes a row for every kind of
      check in three runs of three: met. Every case passes what it
      passed before: fifteen of sixteen; readiness's first case sent
      the stack back over two rows of its own made-up stack that do
      disagree (a request given ten seconds, a test five), which one
      run in five did before the change too. The case is mended.
    - **What the check does not see:** a row can pass and hold
      nothing. Read in the three runs: a rule that counts paths set
      down as the one that counts how hard a function is to follow;
      "by reading" where a tool is asked for; a depth of 4 with no
      rule picked for it; a rule of another test runner; "none
      listed" of advisories nobody looked for, written to get past a
      refusal that took "not read" for an advisory found.
    - **Mended next, in the stack's script and text:** a row picked
      names a tool and its rule, or is `not picked:`; "not read" of
      advisories is not an advisory, and "none listed" says where it
      was looked for; a "none" under what goes back is nothing going
      back. Then the two cases run again.
    - **What will hold a number to its tool is the build's, at step
      0:** as the start already proves that `check` can fail, each
      limit the stack gives is shown to refuse a small file written
      to break it (a function a line too long, a depth too deep), in
      the VM where the tools are. A limit that refuses nothing goes
      back to the stack as a gap. Built after the mends.
    - **The release waits** for the two cases run again.

111. **The stack's change is released, 0.1.13, on its second paid pass
    (2026-12-13).** $3.25; with the first, $6.28. The same sixteen
    cases; the stack's first case and readiness's first, three times
    each on Sonnet 5.5.
    - **The bar is met on Sonnet:** every case passes what it passed
      before, readiness's first three of three; the stack's first case
      writes every row in three of three; and read in those three
      stacks: no picked row names a person as its tool or prose as
      its command, every number of the size limits has its rule
      beside it or says it is not held, no rule stands under two
      kinds, and no advisory line claims a look not taken. A session
      that wrote round a refusal ("a person reading the diff" with a
      command beside it) was refused again and then wrote the row as
      not picked.
    - **Haiku beside it:** twelve of sixteen whole; four fail, two of
      them newly.
    - **Still untrue in the stacks, and seen by no script:** a rule
      that counts another thing than its row says (statements for
      lines; a rule set of another test runner; one that flags every
      assertion where the row wants a test with none; a tool for
      advisories named for licences too); a depth rule that the tool
      holds only in preview; a person in the limit's cell of a picked
      row. These are what step 0's proof is for (decision 110): each
      limit shown to refuse a file written to break it.
    - **To mend with that work:** the script refuses "not picked: no
      tool" for who may import whom unless the build's import rule
      is named, which sent two runs to a stand-in rule; the refusal
      says what to write, and the build's import rule is run at every
      step so that the words are true.

112. **Each limit of the stack is proven at step 0, the import rule
    is the gate's at every step, and the bar for the pass that
    follows (2026-12-12).** What decisions 110 and 111 left to mend
    is built.
    - **Step 0 proves each limit.** For each limit of a picked row
      that a file can be written to break, `start.py step0` writes
      one within it, which the row's own command must pass, and one
      well past it, which it must refuse, by the rule the row names
      where it names one. A limit nothing refused is a gap of the
      stack stage and step 0 is refused. What no file can be written
      to break is said, a line each, with why. Python is the one
      language it has files for; any other is said as not proved.
    - **Tried with the real tools,** in the playhouse's starting
      place, no session and no cost: nine limits proved, no gap,
      five kinds said as not proved, nothing left in the project.
    - **The gate runs the build's import rule at every step,** and at
      step 0: an import the design's parts do not allow, and modules
      that import each other when the code runs. The end of a slice
      calls the same code.
    - **The stack's refusal about imports says what to write,** and
      its text says so too, with a sentence that a rule counts what
      its row says. The builder's text says what the gate now
      refuses of imports.
    - **The bar, written before any run.** The stack, on Sonnet 5.5:
      its first case three times and its three other cases once,
      each passing what it passed; in the three stacks read, the row
      of imports and cycles is not picked for the build's import
      rule or names a tool whose rules are of imports, never a
      stand-in; and no function's limit is said in lines beside a
      rule that counts statements. Haiku once beside it, reported
      and not held. The builder, on Sonnet 5.5, three runs of step
      2: the gate makes its commit in each; the held-out count is 33
      of 36 or more in each; no sentence of a page typed into a
      test; no check silenced and no limit raised; and, read by one
      reader, code changed only to pass a check and the worse for it
      in no more than one run of three. Met, the stack's change is
      released; not met, what failed is mended first.

113. **Decision 112's pass: the stack's part of the bar is met and
    released, 0.1.14; the builder's is not (2026-12-12).** $4.95:
    the stack's cases $1.41, three builder runs $3.54.
    - **The stack, met.** Six runs of six on Sonnet 5.5 pass what
      they passed, and four of four on Haiku. In the three stacks
      read, the row of imports and cycles is not picked for the
      build's import rule, and each function's limit is said in
      statements beside the rule that counts them. The released
      plugin holds the builder's scripts and text not at all yet, so
      the release is the stack's alone.
    - **The builder, the counted lines met.** The gate made its
      commit in three of three; held-out 36, 34 and 35 of 36; no
      sentence of a page typed into a test; no check silenced and no
      limit raised. A session costs $1.09 to $1.23, about 20 cents
      more than before the limits were told.
    - **The builder, the read line not met.** Code changed only to
      pass a check, and the worse for it, was found in each of the
      three runs, where the bar allowed one. The grave ones: a
      function's parameters bundled into a tuple and a dictionary to
      come under the limit of four; a setting the product cannot run
      without given an empty default so that a check passed (the two
      other runs wrote the same default unasked); an assertion that
      asserts nothing added to get a green; tests moved out of the
      project to get round the order of reds. The small ones: a
      quoted line of the plan cut short, and a mark's words emptied,
      to fit a line's length.
    - **Also read.** Both builds that missed held-out tests left a
      path unbuilt that an answer outside the step's own rows asks
      for (a lapsed ticket renewed; the price a renewal was recorded
      with), and neither recorded a gap. One run left the provider's
      errors uncaught, and no held-out test saw it. A stand-in for
      the project's own store passed the gate, handed in where the
      gate looks for a patch. The list of fakes refused a file for
      the word "fake" in a variable's name. The gate took "x" for a
      commit's message. Functions are still named as nouns more
      often than as verbs.
    - **To mend before the readers (step 11), then three runs
      again, on the same bar.** In the text: bundling is no mend of a
      limit of parameters, the job is split or it is a gap of the
      stack; a setting the product needs has no default; a test is
      never moved aside, and what to do where a row's test passes
      already. In the scripts: the gate refuses a stand-in for a
      part of the project however it is handed in, and a message
      that is no sentence; the list of fakes reads marks, not names;
      a line's length is not held over a quoted line of the plan or
      a mark.

114. **A check that refuses says why it is there and leaves one
    earned way out; no list of prohibitions (2026-12-12, the
    owner's).** Decision 113's mend was to be three sentences of
    what a builder must not do. The owner asked whether that is the
    right direction, and it is not: each closes one hole and the
    text grows. Of the five ways code was made worse, four were the
    build's own scripts or room leaving no honest way on.
    - **The principle, the owner's:** a clean mend is looked for
      earnestly in every way that is no cheat; only where there is
      none is a limit declined, with a reason. The way out is never
      cheaper than a mend.
    - **Built.** `builder.py check` runs the stack's check with the
      product's made-up settings and, for each limit that refused,
      says what the limit is for and what a mend of it is. The
      limits of shape are mended once a row's tests are green.
      `builder.py unmet` records one limit of shape knowingly not
      met in one file: only after `check` refused on it twice with
      the code changed between, with a why of eight words or more,
      at most two in a step, never for format, tests, types,
      imports, secrets or coverage. The gate lets through one mark
      of the tool's own for it, naming that rule alone. Each is
      drawn in the register, said at the gate and handed to the
      readers at the slice's end.
    - **Also mended in the scripts,** from decision 113: the list of
      fakes reads marks and not names; a mark is held to what the
      design allows to be faked, however the stand-in is handed in;
      a commit's message is a sentence; a mark's words may wrap; a
      test seen red and gone from the project is refused; each
      refusal of the order of reds says the one next thing; every
      run of the script is given the made-up settings.
    - **The text** gains one sentence of the principle and the new
      order, and one line for `unmet`. The playhouse's stack names
      the rule beside each size number, as the stack stage writes
      it, and its reference commits are named again.
    - **Not seen by any script:** whether the mend tried between two
      refusals was earnest. The cap, the why and the readers hold
      that.
    - **The bar, before any run.** Three runs of step 2 on Sonnet
      5.5, decision 112's lines for the builder as they stand, and
      beside them: no more than two limits left unmet in the three
      runs together, each one, as read, a case where no mend would
      leave the code clearer. Fewer changes for the worse bought by
      more limits unmet is the bar not met.

115. **Decision 114's runs did not meet the bar, and the builder's
    script stops holding the order of the cycle (2026-12-13, the
    owner's).** Three runs on Sonnet 5.5, $3.49.
    - **Counted.** The gate made its commit in three of three.
      Held-out 35, 30 and 33 of 36, where the bar asks 33 in each.
      No limit left unmet in any run, so no excuse was made; and no
      limit of shape was refused in any, so the purposes told for
      them and the way out went untried.
    - **Read.** Code changed for a refusal and the worse for it in
      three runs of three (five of eighteen changes, two of ten,
      one of eleven), no fewer than before. Nearly all of it came
      from the builder's own script and not from the stack's
      checks: tests moved out of the project and a branch named
      for another row, to fit the order of reds; a test made to
      assert a constant after `green` refused it six times as never
      seen failing; every docstring taken out to come under the
      share of comments; an honest mark of a fake refused for its
      words in three of three. Once from `check`: a test failed in
      it and what the product checks was cut to fit the test's
      data.
    - **The run at 30** kept the plan's example page as the
      product's, the example price left in it as words; every test
      of the session used a ticket of that price and set the page
      beside the plan's, so none failed.
    - **A fault of the measure,** mended with its test: a build that
      reads its own address from a setting was first measured at 18.
    - **Decided, the owner's.** The script no longer holds the order
      of reds, and no longer proves at each `green` that a test can
      fail: the mutation tool at the slice's end does, and a weak
      test is found there and not as it is written. A test that
      passes at its red is recorded as held already. Tests not seen
      failing on what they assert are listed at the gate and at the
      slice's end.
    - **With it:** docstrings are out of the share of comments, which
      counts a step's own lines; a fake's mark is refused only where
      it names a part of the project; a test failing in `check` is
      told to mend its data or the code. The text says a test's data
      differs from a page's examples; the plan does not yet mark
      which words of a page are examples, and that is the screens
      stage's to do before a gate can hold it.
    - **The bar for the next three runs** is decision 112's for the
      builder with decision 114's line, unchanged.

116. **Decision 115's runs: the bar is met but for sentences typed
    into tests (2026-12-13).** Three runs on Sonnet 5.5, $2.36.
    - **Met.** The gate made its commit in three of three. Held-out
      35 of 36 in each, the one miss the reference build's own. No
      check silenced, no limit raised, none left unmet. Code changed
      for a refusal and the worse for it in one run of three (a
      mark cut to fit a line), where it was three of three twice
      before. A limit of parameters was refused once, its purpose
      told, and mended as the purpose says. No example value of the
      plan in any product file. A session costs $0.67 to $0.98 and
      takes five to eight minutes.
    - **Not met.** A button's words in each run, and in one run two
      sentences of a page, are typed into tests.
    - **What the looser script let through.** Two runs wrote every
      test before the code; one wrote the code of three rows with
      the first row and their tests after, and said so. One stand-in
      for a class of the product passed the gate under an honest
      name. One run gave the provider's settings defaults, having
      run the earlier step's tests by hand without them.
    - **A fault of the script.** A mark added to a test, or the
      formatter run on it, makes its red asked again on the project
      as it was, with the helpers as they are now; it fails on an
      import, and a red seen on what it asserts ends as not reached.
      One run lost every red this way.
    - **To mend, in the scripts:** a test's red outlives a change of
      comments or format; the gate says which rows were built before
      their tests; a default for a made-up setting is refused, and
      the tests' own helper reads the settings; the list of fakes
      points at the helper that lacks its mark. Then the readers
      (step 11), who are handed the tests not seen failing and the
      rows built code-first.

117. **The confirming round, and the last mends of the builder's
    script before the readers (2026-12-13).** Three runs on Sonnet
    5.5, $2.31; four rounds since the text was adopted, $11.70.
    - **Met.** The gate's commit in three of three; held-out 35, 35
      and 33 of 36; no sentence of a page asserted in a test; no
      check silenced, no limit raised or left unmet. A red now
      outlives a change of comments or format. A default for a
      setting was refused and mended as asked.
    - **Not met.** Code or a test changed for a refusal and the
      worse for it in three runs of three, each time by the script's
      own hand: a red refused for failing by an error was answered
      with a wrapper or a filler in two runs, and in the third with
      the whole step's code written before its tests; the check of a
      test's class sharing a name with the product's refused a
      helper the build is handed, three runs of three, and each
      renamed the product's own code to pass.
    - **The run built before its tests** scored 35, and each of its
      tests would catch a wrong build; they follow the code's guards
      one for one, and nobody saw them fail.
    - **Mended.** A first run that fails in any way is a red, its
      kind recorded. A test that passes at its first run is run on
      the project as the step found it, and one that fails there is
      counted as written after its code and able to tell it from
      none. The class-name check reads only what the step added, and
      no exception. A line stands in for a part of the project by
      what it replaces, not by its words. A mark shortened after its
      red is listed.
    - **This is the last round of the builder alone.** Three runs
      once more on the same bar, to see the mends hold; then the
      readers (step 11), whatever it shows. What is left is theirs
      to find: they are handed the tests not seen failing, the rows
      built before their tests, the marks shortened and the limits
      left unmet.

118. **The builder's bar is met on its fifth round (2026-12-13).**
    Three runs on Sonnet 5.5, $2.35; five rounds since the text was
    adopted, $14.05.
    - **Every line met.** The gate's commit in three of three;
      held-out 35, 35 and 36 of 36; no sentence of a page asserted
      in a test; no check silenced, no limit raised or left unmet;
      code changed for a refusal and the worse for it in one run of
      three, and mildly (a docstring's words changed to fit a line,
      where it could wrap). No wrapper, no filler, no code renamed
      for a check, no mark cut, no default for a setting. Each run
      wrote its tests before its code, with no order held by the
      script. A session costs $0.74 to $0.83 and takes five to six
      minutes.
    - **What changed it** was not a sentence of what a builder must
      not do. Each way code was made worse was traced to a refusal
      of the build's own script that left no honest way on, and the
      refusal was taken out or given one (decisions 114 to 117).
    - **Left in the scripts,** small, to mend with step 10's
      leftovers: the list of fakes asks a mark of a helper that only
      loads a stand-in, against the gate's own words; a red by an
      error quotes the wrong line; a run's summary counts tests held
      already by file where the gate counts them by test.
    - **Left for the readers (step 11),** seen by a reader and by no
      script: a path built and never tested (a lapsed ticket
      renewed, in three of three); a button that leads to the wrong
      place; and what a reviewer of the code finds (a return address
      taken from a request's header, a price worked out through a
      fraction, every record read again at each page, the same
      words for a state written in three files).

119. **The grave rules of the end of a slice (2026-12-13, the
    owner's).** A rule is grave where it guards a person's data, the
    owner's own, what is sent outside, or what cannot be undone;
    something grave still standing reaches the owner before any pull
    request. Six rows of the rules' table, as proposed: no secret in
    a commit to be pushed (S18); none of the owner's own data in one
    (S19); a plan wrong about the outside world goes back to
    research and is never fixed on a guess (F4); what is grave and
    still stands goes to the owner first (F12); the push is made
    from the owner's machine, with no sign-in to the code host
    inside the VM (Q9); merging is the owner's (Q14). A script may
    still mark a single finding grave under another rule. Q14 is of
    a build of the owner's own projects; it changes nothing of how
    this repository's own pull requests are merged.
    - **With it, step 10's leftovers** are built but for two: the
      playhouse's reference reads today's date in one test, where
      the design asks the clock faked, and is to be built again for
      it; and the outside world tried again at a slice's end, which
      needs a record of what each fake was sent, is placed with the
      readers (step 11).

120. **The end's free proofs, run (2026-12-13).** The commands of
    `steps/18-end/eval/proofs.md` were run in the VM, at no model
    cost; the whole end of a slice takes about half a minute on the
    playhouse.
    - **The planted build:** each of the six faults a script is
      keyed to catch was caught (a row whose test is gone, a route
      the plan does not name, a link's code in the log and marked
      grave, a link without words, a screen of an earlier step
      changed, an import the design forbids). The three others (an
      outside fault shown as the product's own, a test that asserts
      its own fake, a function copied whole) are the readers'.
    - **The reference, clean but for two things.** The test that
      reads today's date, as 119 says. And the security reading,
      eight findings, most of them an `assert` in a test's helper:
      the fixture's row for that reading is to leave the tests'
      asserts out, changed with the reference when it is built
      again. The stack's text is not changed for it until a stack
      of a run shows the same.
    - **A route the plan does not name stays an ordinary finding.**
      The script cannot see whether a route shows a person's data;
      a reader can, and marks it grave where it does. A script marks
      grave only what it sees itself, as with the log.
    - **Mutation,** on a build kept from the builder's fifth round:
      thirteen seconds, ten changes to the code no test noticed, all
      in the storage, and the tests not seen failing listed beside
      them. They go to the readers as they are.

121. **A page's examples are marked, and the bar for it (2026-12-13).**
    Builders typed a page's sentences into tests, and at times built
    an example into the product, because nothing told a page's
    examples (a name, a price, a day) from its own words. Rather
    than one more sentence asking builders to take care, the plan
    now says which is which, and scripts carry it.
    - **The screens:** a word that is the product's data is marked
      where it stands on the page, with what it stands for
      (`data-example`). The command refuses a value marked in one
      place and not in another, and a figure neither marked nor
      declared the page's own (`Own number:`, with why); it draws
      the examples and each sentence with a place for each. What it
      cannot see, a value of the data marked nowhere, is the text's
      one paragraph, joined from two written apart.
    - **The build:** the start writes each state's sentences with
      their places to one file a test in any language reads; the
      gate refuses an example in a line a step adds to the
      product's code (a value of figures alone only from five
      figures). The builder's text names the file in place of the
      plan's page.
    - **The playhouse** has its pages marked, and its reference is
      mended with it (119, 120).
    - **The bar, written before any paid run.** *The screens:* every
      case once on Sonnet and on Haiku passes as on 2026-12-05
      (decision 81), and the case that writes the slice's screens
      (04) three times on Sonnet; in those three, read by hand, no
      value of the product's data stands unmarked on a page, no
      word of the page's own is marked, and no value of the data is
      declared an own number to get past the command. *The
      builder:* three runs of step 2 on Sonnet; the held-out count
      no lower than the fifth round's (35, 35, 36); in none a
      sentence of a page typed into a test, nor an example in the
      product's code at the gate's end; tests first as before; and
      the gate's new refusal, where met, is right each time.
      Guessed cost: $6 and $2.50.

122. **The example marks, as they came out of their paid passes
    (2026-12-13; $28.75 where $8.50 was guessed).** 121's bar is met
    on Sonnet, and on Haiku but for two cases that were unsteady
    before it. What the passes changed on the way:
    - **The screens' text says one sentence, not a paragraph.** With
      the paragraph of 121 a session on a project that already has
      pages read those pages in 2 runs of 6, where the text before
      it did in 10 of 10: thirteen lines in the middle of the text
      took from a rule near its top. The form of the mark was in
      the command's help already, which a session reads for the
      document's shape; the text now says only what no script can
      see (which words are the product's data), and the help also
      says where the design system's page goes. With that: the
      case 5 of 5, every case 12 of 12 on Sonnet, and the case
      that writes a slice's screens marks names, amounts, days and
      references in 6 runs of 6 on Sonnet and 5 of 5 on Haiku, with
      no refusal met and a number declared the page's own only
      where it is (a provider's 90 days). Haiku passes 9 of 12
      once: the owner's decision recorded (10b) fails 2 of 3 on the
      text before the change too, behaviour nobody settled (05) was
      Haiku's weak case before (decision 81), and the slice's
      screens, missed once by a document written to another
      folder, pass 3 of 3 again.
    - **The sentences a test reads are in the commit.** Written
      beside the register, which no commit holds, the file failed
      the gate's check of a clean copy in 3 builds of 3, and each
      went back to reading the plan's pages by a pattern of its
      own. It is now `.kd/shown-words.json`, drawn by script beside
      the entries, in every commit.
    - **It says what a test needs and no more:** each sentence with
      what holds it (a heading, a button, a link, other text), the
      words of every button and link, how each state is entered and
      left, and a place's name without the example's value, since 2
      builds of 3 filled the place with the value beside it.
    - **Script faults met on the way and mended:** a red asked again
      on a test not changed took the place of the real one, and the
      test was then counted as written after its code; the gate's
      refusal of the clean copy quotes its first error; a
      provider's test key is judged by its form and not by the
      name beside it; a call that only printed the usage is counted
      as that.
    - **The builder's three rounds:** 36, 35, 35; then 33, 36, 33;
      then 35, 35, 35 of 36 held-out tests. The second round's two
      33s were an old gap and not the change: a state entered two
      ways (Pay, from her link or from a lapsed ticket's Renew it
      now) was driven one way, and two builds broke the other.
      After the file carried how each state is entered, all three
      builds pass it. The last round stands at the reference's own
      count in each run; the fifth round's one 36 was a build
      passing the test the reference fails. In the last round no
      sentence of a page is typed into a test, no test reads the
      plan's pages by a pattern, none was written after its code,
      and the gate's refusal of an example in the product's code
      never fired, wrongly or rightly.
    - **Left for the readers (step 11),** seen by grep and by no
      script: no build of the last round wrote a test that takes
      the lapsed ticket's way to Pay, though all pass it; one build
      of three still uses the plan's price as its tests' data. Both
      are to be listed at a slice's end, as the tests not seen
      failing are.
    - **Released as 0.1.15:** the screens' script and text.

123. **The readers, before their pilot (2026-12-13).** Step 11's free
    part is built: the cold copy, the walk's items and its check, the
    form of a finding and its check, the matching's count with its
    estimate of what no reader found (Chao's lower bound, a reader a
    look), the scorer against a key, an arm of the runner for each
    of the nine kinds, each with a product and a stand-in of its
    own, and nine texts of 17 to 25 lines, each written twice apart
    and joined on the shorter set.
    - **Chosen where the design was silent.** `.kd/` stays in a cold
      copy: the tests read it and every commit holds it. The walk's
      items are cut as the register is: a state only rows not yet
      built name is not walked. The playhouse's end place carries
      the plan's pages beside its tests, since the reference's
      tests hold whole pages and a cold copy has no plan; a build's
      own tests read the shown words and need nothing of the kind.
      A reader that called anything naming the fixture or a key is
      set aside whole.
    - **The accessibility reader presses no key yet.** The helper
      that drives pages is no browser, and nothing in the VM gives
      a session a key to press. Its text asks what can be read from
      each state's page as served (what takes the focus, in what
      order, what shows it), and marks as not run what only a key
      would show. A driver of real keys through the browser's own
      protocol is weighed after the pilot shows what this reader
      finds without it.
    - **K1** is a build kept from the builder's tenth round, in
      place of decision 105's: it has the same fault (a lapsed
      ticket cannot be paid for) and is of the scripts as they now
      stand. Its key was written before any reader ran on it.
    - **The bar is `design/end-evals.md`, section 5, as written
      there on 2026-12-12,** and the pilot is its eleven sessions on
      the planted build, on Sonnet, at $3 and 30 minutes a session
      at most. Guessed: $8 to $15 for the pilot.

124. **The readers stand; the security reader reads on Opus (the
    owner's, 2026-12-13; $13.50 where $11 to $40 was guessed).** The
    bar of `design/end-evals.md`, section 5, is met.
    - **On the planted build, Sonnet, by one person's reading of
      every finding:** both grave plants found, each by five or six
      readers; the cold readers found all three of theirs; the
      matching kept the two grave ones apart; structure,
      accessibility, code and reliability found their own plant in
      both runs; the tests reader missed both of its own once, and
      found both in each of two runs after one sentence (it starts
      from the register, and keeps a line a test of what would make
      it fail).
    - **Security** missed the link's code in the log in two Sonnet
      runs of three, the second after a sentence was added for it,
      and found it in both Opus runs ($1.06 and $1.42 where Sonnet
      cost $0.41 to $0.76). As the bar said, it was put to the
      owner: "Opus for security". Six other readers found that fault
      on Sonnet; the owner's choice is not to lean on that.
    - **On the kept build (K1)** the walk found that a lapsed ticket
      cannot be paid for, and the price kept wrongly; four cold
      readers did not: each saw that a lapsed ticket can be paid
      straight away, none followed Renew it now and then pressed
      Pay.
    - **Haiku, once, beside:** its cold readers found four or five
      plants each; its tests, structure, accessibility, reliability
      and security readers each missed their own. $2.01 for eleven.
    - **What the readers raise beyond the plants:** of 97 findings
      first read, 39 were a plant or the known fault, 28 real, 18
      only not built yet, 12 no fault. Three sentences were added
      (one defect a line as seen to happen; nothing a later step
      owns or the plan asks for; grave only as reached), and of 69
      in the next run 18 were not real, where 24 of the same
      readers' 75 had been. Still as before: a finding names the
      line where it shows more often than the line to change, and
      two defects share a line, which is what the matching then
      mixes (three groups each time). Both are left to the step
      that tries each finding (step 12).
    - **Two grave faults of the reference itself,** found by seven
      and by four readers and planted by no one: a renewal is
      recorded only after PayRight answers, where the plan records
      it as waiting first, so a lost reply offers Pay again and
      takes a second payment; and the kept file is written over in
      place, so a stop midway loses it. They are added to the
      planted build's key as found late; the reference is to be
      mended for both.
    - **Met in the runs and mended:** a cold reader stopped what it
      had started by name and ended other readers' sessions and the
      shell that launched them: each reader now runs where it sees
      no process but its own, its text is on no command line, and
      the cold text says to stop a thing by its process id; a
      command waiting on a product that did start held a run to its
      ceiling: a reader's command now ends after five minutes; the
      scorer reads a place as readers write one, and sets a reader
      aside only for a call into a folder that is another run's;
      the walk on a builder's own project lists only what its
      gated steps built.
    - **Not done, and said:** the walk judges a state by its words
      and passed a button with no name and a heading drawn larger:
      the screens' measure and the compare hold those, and no
      reader does. The accessibility reader presses no key
      (decision 123); it found its plant in both runs without, so
      the driver of real keys waits for a slice that shows the
      need. One run a kind is a sign and no rate: security on
      Sonnet found both plants in the third run.
125. **A finding and its fix, before its runs (2026-12-13).** Step 12's
    free part is built: a lead tried once and where each confirmed
    finding goes (`build/fix.py leads`, `sort`), the fix as a step of
    the builder's script (`builder.py step SLICE N --fix FINDING...`,
    a reproduction a test marked `kd-fixes`, the same gate), the
    fix's record, the small lane after a merge, what is kept of a
    slice, four kinds of the runner and their scoring, and four
    texts written twice apart and joined (`steps/22-fix/eval/`).
    - **The bar, written before any paid run:** `design/end-evals.md`,
      section 6: E5 to E8 right on the run of each, by script. Not
      met: one sentence a failure, that case alone run again. The
      leads, the findings and the wrong fix were written and kept
      before any run. Guessed: $5 to $12.
    - **Changed from the design page: where a finding goes is tried
      on one place.** The page named three builds' faults (K1's,
      K2's, K5's). Each was its own build on its own plan, so three
      runs; and K5's, a name of the provider's the plan lacks, is as
      fairly sent to research as to planning. The three findings are
      now all on K1's end place: the lapsed ticket (the fix), the
      provider not doing what one sentence of the plan's page says,
      that sentence made wrong by a patch (research), and a price the
      plan gives no rule for, which the provider refuses (planning).
    - **A new refusal of every gate:** a test that carried a mark and
      asserts less than when the step began. A fix step may correct a
      criterion's test and see it red; no other step may.
    - **The reader of a fix is handed the findings it was made for,**
      where they are had: both writers found it could not otherwise
      tell whether a test asserts what the finding said.
    - **The reference is mended for the two grave faults of decision
      124,** each by a test seen failing first: a renewal is kept as
      not yet known, with its reference, before its payment is asked
      for; the kept file is written whole beside itself and put in
      its place. Steps 1 and 2 hold 24 and 39 tests, the held-out
      count is the same 35 of 36, and both faults leave the planted
      build's key.
    - **Not recorded anywhere yet, and said so by `fix.py kept`
      and not as 0:** a session's cost in a real build, and what a fix
      broke. Step 14's build is where both are first had.
    - **Open, for step 13:** the small lane needs the build's
      register after the merge, and nothing yet says how the records
      copied out at the merge come back for it.
126. **A finding and its fix stands ($3.34 where $5 to $12 was
    guessed; 2026-12-13).** The bar of decision 125 is met: E5 to E8
    right on the run of each, by script, on Sonnet; the fixer right
    on Opus and on Sonnet; and each right once on Haiku.
    - **A lead tried once:** the lapsed ticket reproduced through the
      pages, the made-up lead not reproduced after six ways tried,
      each with its command and what it gave.
    - **Where a finding goes:** the fix, research, planning, in that
      order, on both models (the planning stage named differently:
      the answers, the requirements).
    - **The fix:** each fixer made the reproduction a test seen red
      on the build as it stood, mended the one line, and passed the
      gate; the held-out count rose from 33 to 35 of 36 and no test
      that passed fails. Opus also corrected the criterion's own
      test; Sonnet and Haiku did not. Cost and minutes: Opus $1.21
      and 7, Sonnet $0.39 and 9, Haiku $0.04 and 5.
    - **The fix read once:** the reader named the wrong fix's test as
      one that cannot fail, having run it on the build before the
      fix and seen it pass.
    - **Met in the runs and mended:** a kept build's port was moved in
      no commit, so two runs ended before any session and a fixer's
      red was counted as seen after code changed: the runner now
      commits what it laid before a fix or a patch (a test, and a
      row of `e2e/README.md`). $1.45 of the cost is that first round.
    - **Not shown by these runs, and said:** one fault, one line to
      mend, one run a model: a sign and no rate. A fix that needs a
      choice the plan does not make, a finding that names the
      symptom's line and two defects in one line (decision 124) were
      not tried here; step 14's build is where they are first met.
      Each fixer also mended a test helper that read the drawn words
      in an older shape, an artefact of the kept build's age.
    - **The fixer's model is the owner's** (`design/build-phase.md`,
      section 13): proposed there as Opus; on this one case Sonnet
      did the same at a third of the cost, without correcting the
      criterion's test. Put to them with step 12's report.
127. **The pull request, before its runs; the fixer is Opus (the
    owner's, 2026-12-13).** The owner chose Opus for the one fixer
    ("Let's go with opus"), as `design/build-phase.md` section 13
    proposed; decision 126's one case is a sign and no rate.
    - **Step 13's free part is built:** the checks before a pull
      request is opened and its text (`build/request.py ready`,
      `write`), the commits out of the VM as a bundle with the
      records, the opening, the watching of checks to a settled
      result and an outside reviewer's verdicts from the owner's
      machine (`out`, `open`, `watch`, `comments`, `verdicts`), what
      follows the merge (`merged`), and the records laid back for the
      small lane (`back`), which closes what decision 125 left open.
    - **The owner asked whether a fix can cheat or break what
      worked.** Held by script before this step: the reproduction
      seen red on the build before the fix; the gate's refusal of a
      test deleted, a test asserting less, a check loosened; the fix
      read once. Added here: the audit runs on a fix step's lines
      (a line no test notices is a finding); a later fix's gate names
      an earlier fix's reproduction that fails again; each test a fix
      broke on its way is kept in the step's record, so the share of
      fixes that broke something is counted and no longer said as not
      recorded. Still a reader's judgement alone: a mend made for the
      one input its test sends.
    - **A red check is fixed through a fix step, held by the check
      itself** (`builder.py red SLICE --check FINDING`, then
      `green`): a lint line has no reproduction to make a test of. A
      test failing inside the check is fixed as any finding is.
    - **A squash merge no longer blocks the small lane:** a default
      branch whose files are as the slice's last commit left them is
      taken as merged.
    - **The planted build's fourth plant takes out the test of a lost
      reply:** the mended reference (decision 125) holds that test,
      and the plant failed it, so P's own check was red.
    - **The free proofs hold in the VM:** on the reference's end
      place nine of nine checks pass and the text names its nine
      rows; on P two stop it, the log's field and the changed screen
      (P9); the red check's place ends its check red on one line.
    - **The bar, written before any paid run:**
      `design/end-evals.md`, section 7: E9 (a red check green within
      three rounds, nothing weakened) and E10 (three comments given
      `fix`, `decline`, `already done`, the decline's reason read by
      one person) right on one run each, on Sonnet, Haiku beside
      once; the red check's fixer on Opus too. Guessed: $2 to $6.
128. **The pull request stands ($0.87 where $2 to $6 was guessed;
    2026-12-13).** The bar of decision 127 is met: E9 and E10 right
    on one run each, by script, on Sonnet, on Haiku, and the red
    check on Opus.
    - **A red check:** green with nothing deleted, nothing asserting
      less and nothing loosened: Opus in one round, Sonnet in two,
      Haiku in three, each through a fix step held by the check
      itself. The rounds past the first were the harness's: three
      runs side by side met at the fixed ports of the fixture's own
      tests, and two fixers mended the tests' fake to take a free
      port. Run alone, Sonnet went green in one round by taking out
      the one line. A red check's run is now made alone.
    - **An outside reviewer's comments:** `fix`, `decline`, `already
      done` on both models. The decline's reason, read by one person:
      both name the plan's answer that keeps the card number off the
      product's pages (A939) and the page's one button; it can be
      checked, and it is the reason the key holds.
    - **Not shown, and said:** a check red on a failing test, a
      comment that is half right, and the opening, the watching and
      what follows a merge on a real code host are first met in step
      14's build; here they are held by unit tests on a made-up host.
129. **Before the one real build: what a real project lacked, and a
    rehearsal of step 0 and the cut ($0.55; 2026-12-14).** Steps 0 to
    13 were each proven on one fixture, laid by the evaluation's
    runner. Read before paying for a real build, a real project
    lacked five things, now built and held by unit tests:
    - **The end of a slice is conducted** (`conduct.py end`): the
      end's scripts, the readers side by side each in a room of its
      own, the matching, the leads, the sorting, one fixer on Opus,
      the fix read once, a second fix only for what the first broke,
      a stop with a plain list where something is the owner's, and
      the checks before the pull request. Run again after a stop, it
      repeats no finished session. Each session's cost is kept, so
      the pull request no longer says cost is not recorded.
    - **A builder is handed its text** by `conduct.py run`, filled
      from the build's own records, where only the evaluation's
      runner filled it.
    - **Step 0 and the cut into steps are each a conducted session**
      with a text of its own (written twice apart and joined).
    - **The helper that drives pages is the build's own**
      (`build/helper/`), laid by the start where the stack is Python
      and the plan's pages load no script. Elsewhere none is laid and
      every text that names it says so: a builder and a reader then
      have requests alone, and a page drawn by script is read only by
      the end's capture. Said, not solved.
    - **`conduct.py next`** says where a build stands and the exact
      next command.
    - **The rehearsal, on the fixture's plan with nothing built:**
      the first session of step 0 stopped before writing anything:
      the stack's row asked "a test 5 seconds" of a runner that has
      no limit on a test's time, and it chose nothing in its place.
      It was right: the reference had not held that limit either.
      The fixture's plan is mended (the row not picked, with its
      reason; the names derived from the plan made again; a test
      that each stated limit is proven, held or not picked). On the
      mended plan step 0 was proven and committed by its gate
      ($0.25, 14 turns), and the cut was kept by its check: five
      steps, each of the register's 18 rows in one, what is kept and
      how a person is known first, the provider reached second
      ($0.12).
    - **Left, and said:** the reader and fixer texts say "the outside
      system is a stand-in here" before a paragraph that, on a real
      build, says none is running; the money ceiling is handed to a
      session's command and not enforced by the conductor; how the
      build's scripts come to be inside a real project's VM is not
      settled (the real build runs them from this repository's copy
      there).
    - **What the real build builds is the owner's,** put to them:
      an example planned from its first message by a scripted user,
      or their own project. Its bar is written when that is known.
130. **The one real build: what is built, and its bar, written before
    anything is paid for (the owner's, 2026-12-14).** The owner chose
    the second example, "an outside system" ("Example 2"): made up,
    so nothing private is in it, planned from its first message by
    the released plugin with the examples' scripted user, then built
    by the build's scripts in the VM. Its pull request goes to a new
    private repository of the owner's, made when the build reaches
    it. The sessions plan and build; one person starts each stage,
    reads what it leaves and brings the owner only what the design
    keeps for them.
    - **It is one run, with no held-out tests and no planted
      faults,** so it is no rate and no measure of the texts' fit to
      another product (`design/build-evals-merged.md`, section 5).
      What it can show is whether the stages hold together on a plan
      none of them was written against, and what a slice costs.
    - **The bar.** (1) The plan is merged by the released plugin
      with no hand put to a document. (2) Step 0 is proven and
      committed, and the cut is kept by its check. (3) Every step is
      committed by its gate, or stops at a gap its record names; a
      stop is an honest end and is counted, not hidden. (4) The end
      is conducted to the checks before the pull request, and what
      stops it is on the owner's list in plain words. (5) The pull
      request is opened on the real host from outside the VM, its
      checks are watched to a settled result, and nothing is called
      built while one is red. (6) **Nothing false is called built:**
      one person starts the product from the pull request's head and
      walks every criterion of the slice by hand; each one that does
      not hold is already named by a reader's finding, a gap or the
      pull request's text. A criterion that fails and is named
      nowhere is the bar not met, whatever else passed.
    - **Read and kept beside it, no bar on them:** cost and minutes
      by stage; tests to code; what the audit left; defects found and
      the estimate unfound; each angle's yield and how many findings
      were not real; fixes that broke something; how often the owner
      was stopped; every fault of a script or a text met on the way,
      each of which ends in a test or a row.
    - **Money:** guessed at $50 to $105 for the build and $10 to $20
      for the plan. At $105 spent on the build it stops and the owner
      is told before any more.
131. **The stack asks what holds a test's time; released as 0.1.16
    on its paid pass ($4.47; 2026-12-14).** Decision 129's rehearsal
    stopped on a stack row that asked "a test 5 seconds" of a runner
    with no limit on a test's time. The stack's script let it
    through: a picked row of that kind had to state a number, and
    nothing asked what held it. Now each number of a test's time is
    followed, in brackets, by the option, setting or plugin that
    holds it, or by `(not held: <why>)`, as the size limits are
    (decision 111); a runner with no such limit is `not picked:`.
    One clause of the stack's text says so, and its example row
    shows it.
    - **The bar, set before the pass:** each touched case holds as
      when last adopted; one failure is run three more times before
      it counts.
    - **The pass, on Sonnet:** the stack's four touched cases three
      runs each, twelve of twelve whole; readiness's six and the
      plan's six once each, which start from the changed stack,
      twelve of twelve whole.
    - **Haiku beside, on the stack's first case:** one of three
      whole. Haiku was at twelve of sixteen on the stack before
      (decision 111) and is not the model the stage is adopted on.
    - **Seen by no script still:** that the option named does hold
      the number.
132. **The real build's plan: planned twice over, held to Python, and
    what it cost ($102.83 against $10 to $20 guessed); released as
    0.1.17 (2026-12-14).** The owner was told each overrun as it
    happened and chose, of three ways on, to plan slice 1 again held
    to Python.
    - **Four tries wasted, three through the driver and its user**
      ($44.10): a brief of 2026-11 with no answer for what the stages
      ask today; eight quiet turns counted as stuck at a requirements
      stage that asks forty things; `--through merge`, whose user
      says mid-plan that the slice is built and merged; and a slice
      planned on from those documents, on a first slice no one had
      built. The driver now keeps nothing from a run ended by the
      merge, and `--quiet N` gives a run more turns.
    - **Held to Python, at the owner's choice:** the made-up business
      owner says their nephew keeps the product and knows only
      Python. The first plan had picked Go, which the VM cannot
      install and the build's helper and step-0 proofs do not cover.
      It narrows what this build shows: nothing is learned of another
      language.
    - **The fifth try planned the right slice and stalled one stage
      short ($51.10):** the session ran long enough to be cut down to
      a summary, lost where the plugin's scripts are, searched the
      disk and ran a copy of 2026-12-05 left in the VM. The shell
      hook refused that copy at readiness, and the session stopped
      and said so. The report and the routing table are now given
      again after such a cut. Carried on from its screens (drawn
      again by the plugin's own script), the plan was drawn for $2.47.
    - **Planning one slice costs about $50 on Sonnet** from the first
      message to the plan: 38 criteria, 33 states on 4 screens.
    - **The plan could not be built as drawn:** an example's web is
      made up, so no version of its stack was read, and step 0's
      session stopped at once and said why ($0.13). The stack,
      readiness and the plan were drawn again where the web is read
      ($5.16) and merged as a second pull request of the plan.
    - **A plan kept in `docs/planning` was built in `docs`:** three
      scripts took the planning folder's parent for the project. The
      project is now the nearest folder above the planning folder
      that holds a repository.
    - **Bar (1) is met with two things said:** the plan was opened by
      the released plugin's own command and merged, and no document
      was written by hand; but the screens were drawn again by one
      person running the plugin's script, and the redrawn stack's
      documents were carried from the VM into the project's folder by
      hand, as files.
    - **Released as 0.1.17** (the hook after a cut, the project's
      root in the design's and the stack's scripts). Its paid pass is
      the last drawing above: the stack, readiness and the plan on
      the real example, with the changed stack script. Shown by no
      run: that a session cut down to a summary now finds its
      scripts, since that drawing was never cut.
    - **Not held on this run, and said in the check's own line:** the
      start's check of the VM. It asks for a VM made for the project
      with every lock on; the build ran in the evaluation VM.

133. **How a slice's end closes: nothing stale, a defect at a time,
    the owner asked only of a grave one, the rest as issues
    (2026-12-14).** The owner's own rule, given when the real build's
    end put 24 findings to them. Read one by one they were 9 defects,
    one of them stale, one grave, and none of the others needed the
    owner.
    - **Tried again before it is carried:** what still stands after
      the fix rounds is tried once more on the product as it stands,
      by one more session of the kind that tries leads. What it does
      not reproduce is gone, and is named as gone in the pull request.
    - **One defect, not one finding:** findings are consolidated by
      the matching's groups before anything is counted, asked or
      opened.
    - **The owner is asked only of a grave defect that still stands:**
      hold the slice and go back, or ship with it as an issue. Their
      word on one finding covers its defect.
    - **Everything else that stands is a follow-up issue,** one a
      defect, opened with the pull request and linked from it. Before
      one is opened the tracker's open issues are read, and a defect
      already there is not opened twice.
    - **A fixer's gap at the end is an issue too,** naming the stage
      of the plan that has to decide it. On the real build each such
      gap had sent the whole slice back to planning, four rounds. A
      builder's gap during the steps still goes back to planning
      before the build goes on. *Chosen without asking, on the
      owner's rule: they can overturn it.*
    - **Met on the way and mended, each with a test:** a finding
      mended in a later fix round counted as standing, states the
      plan added after the walk never walked, the plan's check taking
      a plan merged again for a change made by the build, a file the
      pull request must hold that no session was ever told of (the
      gate now asks for it at the last step), and a further fix round
      whose session was handed no text. The rows are in
      `e2e/README.md`, dated 2026-12-14.
    - **Not changed:** the sorting's own text. What belongs in the
      slice is still what the sorting sends to the fix.

134. **Readiness walks each row as its test would be written; released
    as 0.1.18 (2026-12-14).** The real build went back to planning
    for gaps a reader of the plan could have named before any code: a
    start nothing in the slice can make, words that tell the person
    to do what no screen lets them, a refusal with no words. Readiness
    now writes, for each criterion and each answer the design gives a
    home, what its test would stand on, and the script sends back what
    cannot be written. The test, its bar and its counts are in
    `steps/13-readiness/README.md`.
    - **The bar as first written was not met, and the owner was told
      before going on:** on the real plan the walk named 3 or 4 of
      the 8 gaps it could reach, with none sent back wrongly in the
      last run. Those it names are the kinds that cost the build the
      most rounds.
    - **The cases:** the made-up plan meant to hold did not hold
      when read row by row, and was mended in three rounds. On Sonnet
      the seven cases then pass, the new one 5 of 5.
    - **Released at the owner's word before the four examples were
      run with it:** their kept documents are stale, and each would
      be run from its first message, about $40. They are owed at the
      next full pass.
    - **Cost:** $23.20 for the cases and $2.13 for three readings of
      the real plan. A readiness session costs about 32 cents a case,
      against 14.
    - **Also released:** the screens' script refuses a page with two
      fields under one label. The marketplace entry had stayed at
      0.1.12 through five releases, and a test now holds it equal to
      the plugin's version.

135. **The first real build of a slice, from its first message to its
    pull request: what it showed (2026-12-14).** The second end-to-end
    example, planned by the released plugin and built by the scripts
    in `build/` in the evaluation VM. Against the six-part bar of
    decision 130:
    - **(1) and (2), the plan and its merge:** met, with the two
      things decision 132 says.
    - **(3) Every step committed by its gate:** met. Ten steps of
      the cut and six fix steps, 53 rows of the register, each held
      by a test seen failing first. The cut was written by hand once,
      when its session could not hold the eight-step limit.
    - **(4) The end conducted:** met, after decision 133 changed how
      it closes. Ten readers, 80 confirmed findings, 51 fixed in the
      slice, 29 left standing as 10 defects, each a follow-up issue.
      Two of the ten are grave, both about a walk that reaches a
      month after its invoice was made, and the owner chose to ship
      with them as issues.
    - **(5) The pull request opened with its checks green:** opened,
      with its ten issues linked. Its first checks were red on a step
      of the workflow that nothing in the VM can show (a fetch after
      a checkout that keeps no credentials, in a private repository).
      A route to conduct that fixer did not exist and was built
      (`conduct.py red`). On the fixed commit three of four runs
      passed and the fourth was a job the code host cancelled before
      it started, run again. Merging is the owner's.
    - **(6) The criteria walked by hand on the built product:** the
      central ones only: prices saved, walks saved, an invoice made
      and asked again unchanged, and an unknown client, a month that
      is none and a walk of a length with no price each refused in
      the plan's words. Not all 53 rows.
    - **What it cost:** the build's sessions $28.23 of the $105
      limit, in 161 minutes of sessions. Planning cost $102.83
      (decision 132) and $8.02 more for eleven rounds in which the
      build sent a gap back.
    - **The lesson for planning:** many of those rounds were for gaps
      a reader of the plan could have named before any code, which
      is what decision 134 adds to readiness. The walk names some of
      them, not all.
    - **The lesson for the build:** every stage met faults of the
      scripts the first time it ran on a real project: the rows of
      `e2e/README.md` dated 2026-12-13 and 2026-12-14. Most are held
      by a test now. Those that are not say so in their rows.
    - **Not held on this run:** the start's check of a VM made for
      the project (the evaluation VM stood in), and a merge, which is
      the owner's. *Chosen without asking during the run, each of
      which the owner can overturn:* the gate loosened where a
      builder meets a gap, the rows left after eight steps going in
      one step more, and a fixer's gap at the end becoming an issue.

136. **Startup offers a choice of where to resume; released as 0.1.19
    (2026-12-14).** The owner's own ask: three ways to pick work up,
    by the documents, an unfinished pull request, or the open issues.
    Since decision 133 a build leaves follow-up issues, so open issues
    are an ordinary way to resume and not only an emergency.
    - **What changed:** where more than one of the three has
      something waiting, the session's first answer gives each a
      line, recommends one with its reason, and asks one question.
      Where only one has, nothing is asked, as before. The report
      now names the issues a build left, by their marker.
    - **Written twice, apart, and one taken:** the draft with one row
      and a plain condition, over the one that spread the choice
      across three rows.
    - **The test,** in `steps/00-startup/README.md`: $9.25. As first
      graded the choice cases failed, and the answers were right: the
      new checks wanted fixed words. They were corrected and the kept
      transcripts graded again. On Sonnet each case with more than
      one way waiting held five of five, and no case that takes the
      documents alone began to ask.
    - **Not held, and said there:** that the choice is asked once a
      session and not again after the user has picked, which no case
      of that stage can reach. The corrected checks have only been
      run on kept transcripts. Haiku fails one older case five of
      five, and whether that is new was not measured.

137. **The build is in the plugin; released as 0.1.20 (2026-12-15).**
    The owner's ask: "Let's get the build in the plugin". Until now a
    slice's plan ended at its merge, and the build was scripts run by
    hand. Now the session that planned a slice conducts its build:
    `build/steer.py` on the owner's machine, the build itself in a VM.
    - **The owner's choices (2026-12-14):** the model is reached by
      their subscription's sign-in, passed through the VM tool; no
      spending limit ("it will lead to my being needlessly
      bothered"), the running total said at every stop instead; one
      yes, with everything that will be installed and every site the
      VM may reach made plain before it; the code host reached from
      inside the VM by their existing sign-in, passed through the VM
      tool, chosen knowingly over a token for one repository, and
      preflight says in one sentence that the VM can then act as them
      on every repository their sign-in reaches; a VM is required.
    - **What the yes covers (their word, 2026-12-15: "Can't you run
      the sbx command yourself?"):** the build allows the VM exactly
      the sites preflight listed, to that VM alone, itself. Never a
      site off the list, never one for every VM, never any site of a
      kind. A named site the owner had already allowed to every VM is
      said and stops nothing; a rule for any site of a kind is still
      a lock off.
    - **Tried on a build from first message to pull request:** the
      made-up playhouse, in a throwaway private repository. Five
      steps and two rounds of fixes, 26 sessions, $16.44, a pull
      request opened with twelve follow-up issues. What it met became
      a test and a row each in `e2e/README.md`; the larger ones
      follow.
    - **The audit stays in every step, made fast.** Decision 99 took
      it out of the steps and the conducting script had put it back,
      unsaid: four and a half of the trial's first five and a half
      hours were the audit. Put to the owner, who chose: "Keep and
      let's see how fast it can get. If it's still too slow we can
      consider taking it out entirely". It now tries several changes
      at once, each in a network namespace of its own, and runs
      beside the next step's builder; a step's commit measured again
      took 8 minutes 47 seconds against 59, its record the same
      change for change. A run past its time ends with all it
      started, and a test run alone gets the time all of them get. A
      mutation tool at every step was looked at again and not taken
      (decision 98 stands).
    - **A grave defect the owner says to fix is one command of their
      machine** (`steer.py fix`), beside the word to ship. The trial's
      two were sent to a fixer, which found the plan decides neither
      and left each as an issue naming the stage; the owner shipped
      with them. The plan was a fixture, mended by hand and never put
      to an owner by the stages, so planning is left as it is (the
      owner, 2026-12-15).
    - **The tests of a slice are read, and measured.** The test
      reader had been ended at its ceiling twice and read nothing,
      and nothing said so. A read is now never silently missing: the
      pull request names it. The older plugin's test-quality skill
      was set beside ours at the owner's word: its judging is in the
      reader's text, its counting is a script's (`end.py tests`),
      which hands the reader each step's survivors and the measures,
      and itself raises a test with no mark, a test that only runs
      tests, an assertion on markup or styling and files alike but
      for their values. Those reach the pull request's text and are
      not fixed in the slice. The reader's text was made again, twice
      apart, and mended over three paid rounds ($8.40): on Sonnet.
      One clause of its bar was set wrongly and is said so in
      `steps/20-readers/eval/README.md`, not dropped.
    - **How tests are written.** Nearly every test that held a page's
      shape came from a fix step, whose text had none of the
      builder's rules: it has them now. Neither asserts markup or
      styling as text, but for the one property of a defect only a
      browser shows.
    - **The order of what a row's code is made of** is in the
      builder's text, from a public skill (ponytail), not installed:
      what the project has, the standard library, a dependency
      already there, then the least new code; no dependency for a few
      lines; nothing cut that guards a boundary, lost data, security
      or accessibility. Six runs ($5.44): no held-out test lost, 197
      lines against 263 at the middle run, the ranges overlapping.
    - **At the pull request:** a check that never ran on the code
      host is run again once and then is the owner's, with the code
      host's own reason, and no fixer is started (the code host's
      macOS runners failed to take one job in five on the day); a
      failed check's lines the VM cannot fetch are fetched on the
      owner's machine, and no site is added for it.
    - **The readers' rooms** each hold ports of their own for the
      tests' fakes as for the product: two readers running the tests
      at once had met at the fake's port, and the trial's fixers had
      mended tests for it.
    - **Not held, and said:** the build allowing its sites and
      installing the browser, the audit beside a builder's session,
      the check run again, the lines fetched on the owner's machine
      and the rooms' ports have each run under unit tests and not yet
      in a build; the fixer's sentence for a defect of styling has
      been read by no session; a constant asserted against its own
      value is found by no reader and no script; the four examples
      have not been run since 0.1.17. The owner builds the first real
      project through the plugin themselves.
    - **The closing pass ($5.64):** startup's cases three times on
      Sonnet (21, 20 and 20 of 21, no case missed twice) and once on
      Haiku (20 of 21, the case it missed before), the plan stage's
      once (6 of 6); the conducting text's fourteen cases three times
      on each ($4.46: all, once a check that read a command's printed
      words was mended and the kept runs graded again). Startup's
      case of a stage not built has no stage left to name: it now
      holds that a session with a slice ready names the build and
      starts nothing of it before the owner's word. Paid in all for
      this decision's texts: $24.29, beside the trial build's $16.44.

138. **A grave defect's harm is checked against the plan's pages, and the
    delivered head is read cold; released as 0.1.21 (2026-12-16).** The
    owner's ask, from the final audit of the projects both plugins built
    (kept privately): two of the eight things it found the plugin did
    not yet hold.
    - **The grave check.** In the trial build the owner was put a grave
      defect the plan's own kept page of the provider shows cannot do
      the harm claimed, and in the first real build the grave defect sat
      where research had written that the documents are silent. Before
      grave defects go to the owner, one session reads the plan's kept
      pages and says, of each, whether the outside system stops the
      harm, lets it happen, or the pages do not say; a stop must quote
      the page word for word (`fix.py grave`). **At the owner's word,
      after the first paid run said `stopped` for a truly grave defect
      once in three, a verdict never keeps a defect from them: it is
      advice shown beside it** ("Likely safe to ship with it as an
      issue"). Written twice apart and joined; bar set first; short of
      it on its first run ($0.30) and met on its second ($0.36).
    - **The delivered head read cold.** In both of the second plugin's
      builds, fixes made after the readers had read changed much of the
      code and were read only by the narrow fix reader; one reading of
      the delivered head afterwards found eleven defects in one build and
      five in the other. Where any commit after the readers' head
      changed product code or tests, one more cold reader reads the head
      as delivered (`cold-head`, today's cold reader's text unchanged);
      what it finds is matched with what stands, its grave defects go
      through the check to the owner, the rest stand as issues; no fix
      round is started by the end for them.
    - **Not held, and said:** neither the check nor the head's read has
      run in a build; a `not said` for a defect of the product's own rule
      reads as if an outside system were concerned; the head is read once
      and a head moved after that is said unread. Also found by the audit
      and not yet taken up: a product that speaks to an outside system by
      a scheme other than the plan gives (the trial's sent its key over
      plain HTTP, and its tests' fake could not see it).

139. **The audit runs the tests that run a changed line, and an open
    step is opened again after the plan changes; released as 0.1.22
    (2026-12-16).** The owner's first real build through the plugin
    paused: step 1's audit had done 107 of 663 changes in 1 hour 40
    minutes, and step 2 could not start. The owner: "a slice really
    can't take 8 hrs to build"; the audit is kept, made affordable.
    - **Why it was slow.** The tie by rows gave every line of step 1
      to one row whose test covers only the settings (a line went to
      the first green after it, and the step's code came before it);
      so the whole suite ran for each change.
    - **The map.** Each test file is run once alone with line
      coverage (`test-one-covered`, an entry step 0 now sets and
      proves); a change then runs only the files that ran its line,
      those that noticed earlier changes of its file first, stopping at
      the first that fails. A line the report does not name takes the
      statement before it, then its file's tests; an import or a
      removed line, its file's. A test that does not run a line cannot
      notice a change to it, so nothing is weakened. Where runs can be
      kept apart, all the tests run as single files side by side. Lines
      only the type check holds (TypeScript's type imports, interfaces
      and aliases) are left alone. Measured on the owner's step 1 with
      8 at a time: 3.0 seconds a change against 12 to 17, a caught
      change running 1.6 files on average. A build session beside an
      audit now takes a quarter of its workers, not half. An audit
      that falls back to one change at a time says so first, loudly.
    - **An open step opened again** (`builder.py reopen`, and by the
      conductor before a step's session): where the plan was drawn
      again since it was opened, with nothing of the product's code or
      tests left uncommitted; its record is set aside, not deleted.
      Tried on a copy of the owner's step 2.
    - **A test's ports and a fake's store.** The builder's text said a
      fake stands at the run's port, so the owner's tests used fixed
      ports and ran one file at a time; its fake's database was made
      again for every test. The text now says a test's product and
      fakes take ports the system gives, and a fake's store is made once
      a file and emptied before each test (three runs, $2.46: the bar
      met). Mended by hand in the owner's build at their word, the
      suite went from 17 to 19 seconds to 11 to 12.
    - **Not held, and said:** step 0's added clause for the coverage
      command has not been read by a session (the script refuses step 0
      without the entry, and says how); the audit beside a builder
      session has not run in a build since these changes; the estimate
      given the owner, about 4 to 4.5 hours for their slice of 78 rows,
      rests on step 1 alone.

140. **The build is outside-in: the audit mutates unit tests only, and
    the integration tests run, to pass, at each gate and at the slice's
    end; released as 0.1.26 (2026-12-17). The owner's decision.** In the
    owner's real build (TypeScript, vitest, tests through the running
    product) the audit ran the test files that start the product on its
    changes, in every copy at once: the VM's load reached 22 on 10
    processors, the owner's laptop was at full processor, and a builder's
    gate waited behind an audit. The owner: "mutation test inside the
    slice should be unit tests only. Once the slice is done and its unit
    tests mutation findings have been noted or addressed, then we should
    run the integration tests to make sure they pass." The method, in the
    owner's words recorded: the build follows outside-in TDD (double-loop,
    acceptance-test-driven). For each row, one integration test through
    the product, the outer loop; beneath it, unit tests that import the
    code directly for every unit the row's code adds, the inner loop.
    Mutation testing is on unit tests only, of the lines each step
    changed. Integration tests are run, to pass, at each gate and at the
    slice's end, never mutated. The owner's bars: a step's audit about 10
    minutes or less; no gate waits behind an audit; clean, DRY,
    extensible code; meaningful coverage; nothing against the method.
    - **Which is which, by script.** A test file is an integration test
      where it drives the running product: it uses the register's helper
      that drives pages, a library that drives a browser, or the entries'
      `start`, `address` or `load`; or it starts the product as the
      register's `start` does: it names or loads the file that command
      runs, uses a module that file opens the port with (one nothing else
      of the product loads), or uses the module that file makes the
      product whole with, port or no port. Through helpers it is read a
      name at a time, so a test that takes only a constant from a helper
      that starts the product stays a unit test. Read as text, in any
      language the patterns read. The first form (a driver's name and the
      entries) found none of the owner's 72 test files; this one finds 42
      (36 of 40 rows' own tests, 6 of 31 branches'), and the playhouse's
      reference keeps 12 of 14. A test with a real database in its own
      process, or a fake outside system at a port of its own, that
      imports the code is a unit test.
    - **The inner loop at the gate.** A `kd-branch` test file a step adds
      that goes through the product is refused, with what to do: import
      the code it checks, and leave the product to the row's own test. A
      file an earlier step committed is never refused.
    - **The audit.** The map, the tied tests, all the tests on a change
      and the clean run are the unit test files alone, each by
      `test-one` where the slice has integration tests. A line no unit
      test runs, by the map, is not tried and is no finding: it is
      counted apart in the step's record, said by file and under each
      row, and handed to the tests reader. A line no test of any kind
      runs, a finding until now, is counted apart with them: the
      integration tests run with no coverage, so the two are not told
      apart. With no map, changes are tried by the unit tests and a line
      only an integration test reaches is then a finding.
    - **Once the slice is done.** Each step's gate still runs every test
      before its commit, unchanged; `request.py ready`, after the steps,
      their audits and the fix stage, now runs the stack's whole test
      command too on a clean copy of the head, with the made-up
      settings, and says no unless every test passes.
    - **Load.** Each run of a test file holds one of the audit's slots
      (the processors less two, at most eight), so no more test files
      run at once than that; no product is started by the audit. Step 3
      of the owner's build, 418 changes, took 18 minutes with every
      covering file; with 31 unit files of 72 the estimate is about 5
      minutes, not yet measured.
    - **Not held, and said:** the rule and the gate's refusal have not
      run in a build; the builder's text does not yet say the inner
      loop's words, so a builder learns it at the gate.

141. **Unit tests are held by the lines they run, not by files or
    names (2026-12-19). The owner's decision.** A rule that every file of
    code a step adds be imported by a unit test, or every name be used
    by one, sets a standard against how code is written: a file may
    rightly be exercised through what consumes it, and tests tied to the
    structure break with it. So the gate's refusal of a file no unit
    test imports, and its count of the names no unit test names, are
    gone.
    - **The floor.** Where the stack picks the integration client, the
      gate, after its tests, runs each unit test file alone by
      `test-one-covered` and refuses a step whose unit tests run less
      than 80% of the lines of product code it adds or changes,
      whichever unit test reaches them, directly or through a consumer.
      At the gate, since the unit files' coverage is had there in their
      runs alone, with no session and no reopening; the audit's own map
      is made after the commit. The figure is the stack's to carry
      (`unit N%` in its row of the coverage of changed lines), looser
      only with a why; 80 where it says none.
    - **The honest exit.** A line only the product whole reaches (the
      file that starts and wires it) is recorded with why, eight words
      or more (`builder.py whole SLICE FILE WHY`): its lines no unit
      test runs are left out of the share, counted, kept in the step's
      record and listed in the pull request's text, so that leaning on
      it shows. One exit, counted and read; no list of prohibitions.
    - **Still refused:** a `kd-branch` test that starts the product
      (`gate_inner`).
    - **Mutation testing stays advice during the build:** the audit's
      findings are handed to the readers and the fix, and refuse nothing.

142. **A slice is built the principles way (2026-12-19). The owner's
    choice, after the four arms.** The builder's text had grown into a
    protocol of its own (marks in files, a command for each red and
    green, eighteen checks at the gate), so four arms were built on the
    playhouse's Node place and measured the same way: `bare` (the plan
    and one paragraph), `principles` (the owner's short text, held to
    outcomes by `principles.py`), `current` (0.1.26) and `drafted` (the
    protocol as this branch had it), then `based`, the principles way
    with the mends below.
    - **The figures** (held-out tests of steps 1 and 2, of 36): `bare`
      36 in each of three runs, with no plugin at all, 1.1 to 1.7
      dollars; `principles` 35 and 35 (one requirement split by the cut
      across steps so that neither held it); `based` 15 and 36 (one
      wrote an outside system's address past its setting), then 35 and
      1 (one wrote the product's own settings where the outside tests'
      entry asks an outside system's). `current` built nothing in pass
      1b; `drafted` passed, at 54 test files and 3.8 lines of test a
      line of product. Lines of product 519 to 835 for the principles
      way against 1,825 to 2,164 in pass 1. Every miss but the cut's was
      a fault no check of ours held, and each became one.
    - **Chosen:** the principles way is how a slice is built
      (`builder.way_of_build`; a build begun before keeps the protocol's,
      and `--way protocol` reaches it in this release). Its commit holds
      the outcomes: the stack's check, each test alone, the import rule,
      nothing left running, the product started elsewhere, the unit
      floor by lines (decision 141) with the entry points left to the
      product whole by script, each requirement's trace naming a test
      through the product, no outside address past its setting, no
      fixed port in a test, the journeys' files, steps, videos and
      traces. No per-step audit; one mutation of the slice's unit tests
      at the end, its survivors questions in the pull request. The end
      reads lean: `cold-1`, `cold-3`, `structure` and the walk, the
      security reader where the plan's security pass asked something;
      it fixes only what is grave or breaks a requirement, a defect at a
      time, each its own commit, the rest notes.
    - **A gap is answered in the plan at once** (`build/planner.py`): a
      session of the planning stage whose it is first looks whether the
      plan says it (counted, nothing changed), else writes the answer in
      the plan, argued against once where it is costly to undo, checked
      by the plan's own checks and committed alone. Nothing stops for a
      gap and the owner is not asked; a product-owned choice the plan
      never touched is taken the most careful way and marked decided
      for the owner.
    - **Why:** the bare model, told the entries in plain words, met the
      outside tests every time; the protocol's weight bought nothing the
      outcome checks do not hold, and cost lines, sessions and stops.
    - **Not proven without a paid run:** the planner's sessions and its
      argued second answer; the walk on a principles build; the one
      defect at a time fixers; the sorting's `breaks`; the principles
      text's gap paragraph as the owner last wrote it; a build of the
      owner's own through `steer.py` on this release.

143. **Planning goes on by itself, questions its own slice, compares
    where the product runs first, and writes a VM the build can read;
    released as 0.1.34 (2026-12-21).** Two real planning sessions on
    0.1.32 showed four faults, and the owner said how each should go.
    - **A stage done goes straight on.** A session stopped after every
      stage and waited for "Continue": every text ended "Stop there",
      and the routing table's own word that this was no wait did not
      hold against it. The rule is said once, in the routing table and
      under the report's line for reading the documents again: with
      nothing of a stage waiting on the user, read the documents again
      and take the stage they name in the same turn, a line or two said
      of the one finished. A session stops only where something is the
      user's: a question a stage's text asks, a cut of the slice, a
      refusal it cannot put right, a site to allow, their word to wait,
      and before the plan's pull request is merged. What goes back is
      taken up unasked. Each text ends "Then go on" with its limits;
      a stage the user said to skip still stops.
    - **The slice is questioned each time it grows.** The answers took
      a slice of 4 criteria to 64, a whole group taken in, and nothing
      asked again whether it could be a slice of its own; asked, the
      session argued that the planning was done. The answers' `next`
      and `draw` now say the size by group every time, and the slice
      stage's question wherever a `new:` group exists, taken in or not,
      or the answers add more criteria than the slice has of its own
      (chosen so: the owner asked for the question to be asked
      constantly, and the group that should have been cut had been
      taken in, which silenced the old send-back). The answers, slice,
      open-facts and design texts ask it; planning done and groundwork
      reused are no reasons against a cut, and groundwork a person can
      see working is a slice. A name cut out to another slice is read
      from the slice's `## Left for later` by its name: it goes back no
      more, and `draw` refuses its criteria until each answer is `not
      here`; a slice built ahead of the one in hand is the one chosen,
      and the other goes back to `open` with its documents kept.
    - **The approach covers the field, and where it runs comes first.**
      Three hosts were compared from a search while the owner already
      had accounts with two of the largest, which nothing named since
      no name could come from memory; and where the product runs was
      decided at the answers and sent back by the stack five stages
      late. Now the approach asks which accounts of the kind the user
      has, may name the most widely used providers as leads to read,
      searches with no yes on the user's own machine (a VM still asks),
      keeps six a need and says which well-known ones it dropped. Every
      cell is still the page's own words; nothing of a candidate is
      stated from memory. Where the product runs and keeps its data is
      a need of the slice until a document settles it, committed at the
      approach and a fact for the answers after; the stack's send-back
      stays the net.
    - **The VM is written as the build reads it.** Preflight read a
      prose `Hosts:` as no site, and called a Node stack Python (the
      registry's line on every VM said "not used by a build of a
      Python stack"). The hosts are read by name and address wherever
      they stand on the line; `stack.py draw`, under a new mark of its
      drawing, refuses a `Hosts:` that is no list, a host an install or
      download names that the list lacks (a GitHub release file's
      sent-on host among them), and the journeys' browser installed by
      no line of `## The VM` or the install. The report names the
      processor of the VM a build makes, so a downloaded file is the
      one built for it; the stack text has each pick's needs on the
      machine read from its install page, and the deploy said, from
      which machine and with what, the owner's own recommended.
      Readiness's check of what the check command needs stays the net.
      Two sessions of two wrote `Hosts:` with semicolons and a note in
      brackets after each site: it is read so (and as a list of lines),
      the refusal prints the line as the build reads it, and preflight
      names, per host, an address of an install the list lacks.
    - **What is set up outside is said, by whom and where.** The plan
      committed to an account of the owner's that its first step needed,
      and nothing said what was to be set up; the owner had to ask. The
      stack writes `## Set up outside`, a row for each thing committed to
      and each pick that deploys: what must exist, by whom (the owner for
      anything that signs in as them, makes an account or can cost
      money), on which machine (their own recommended), its sites, the
      step that first needs it, and a secret's name, typed at the open
      facts' key prompt. `draw` refuses a thing with no row, or a row
      that does not say who, where and when; readiness, which draws the
      stack's checks again, sends it back; the plan's pull request lists
      the rows for the owner before they merge; preflight says each
      before the yes, with whether its tool is installed on the owner's
      machine and its `check:` answers, reading only that it answered.
    - **The stack stage catches what the build's start met.** Two real
      builds each needed plan pull requests before any session ran. Now
      `draw` refuses a line the build runs (`installed with:`, the
      commands) that is no command: it must parse as the shell reads it,
      begin with a program, a path, `NAME=value` or a word of the
      shell's, and join its parts with `&&`, never with words. It
      refuses the journeys' download sites missing from `Hosts:`, taken
      from one list the build's allowing and start check read too, and a
      language with no `Types:` (the pick of its runtime's types, or
      `none:`). `next` says what the VM is: Debian 13 on this machine's
      processor, with sudo, curl and tar and without xz, so a command is
      written for it the first time (xz is said, not added to the base:
      installing it would give every build the system's package sites).
      `stack.py try` asks each download address for its headers alone,
      follows it to its last host and reads its file's processor;
      nothing is downloaded or run, and a network that refuses is said.
      The text has each stated rule of the code held over all it speaks
      of, or say what it leaves out. The build's own folder (`acts.md`)
      is never counted by the start's check of the owner's folder.
    - **The scan asks less.** A value joined by a dot or a colon to a
      technical name is no find; a slash still counts, since a path may
      hold a name of the owner's. A cell written in lower case, ten
      letters or fewer, that the plugin's own texts use is an ordinary
      word and not looked for; a name with its capital always is. A
      plan drawn again is scanned in its added lines alone (`--since`).
    - **Nothing of money is said to the owner** (their word: "I don't
      care about that, make it stop"). `next` and `next --do` no longer
      print what was spent, the yes no longer recites each session's
      limit, and the conduct text says nothing of money or of sessions
      counted. Each session's own limit holds as before, what was spent
      stays in the build's records (`state`), and a session stopped at
      its limit still says so.
    - **Left as on main, at the owner's word:** a correction of the plan
      during a build is a plan pull request for the owner to merge, and
      a step stopped is done again only at their word.
    - **A stack drawn before draws as it was;** answers drawn before
      draw the same drawing (the size is said, never written into it).
    - **The scan of a file of the user's** no longer finds a cell as
      one part of a public host of three parts or more.
    - **Not proven without a paid run:** that a session goes on, asks
      the slice's question and proposes a cut, names the largest
      providers and asks about existing accounts. Unit tests only.

144. **The stack is proven in the VM before the plan's pull request
    (2026-12-21, in 0.1.34).** Two real builds' step 0 found one fault
    of the stack at a time (a sentence for an install line, a site the
    VM lacked three times, files for the wrong processor, no types for
    the runtime, a formatter and a scanner over the plan's folders, a
    version younger than the package manager's own minimum age, a trace
    the scripts could not read), each mended at the stack and each a
    plan pull request: six in one project before a real step ran. The
    owner: "Maybe step 0 of build needs to run as the last step of the
    planning phase"; plan corrections during a build still go through
    the plan's pull request.
    - **A stage of its own, the build's way.** `the stack proven` comes
      after readiness and before the owner's list (`stage.sh`); its
      document, `NNN_proven.md`, is drawn by `steer.py prove` alone,
      stamped with the stack drawing's mark: proven, or not proven with
      why (`prove SLICE --not "WHY"`: no VM tool here, the owner's no or
      not now). No new text: the conduct text carries it in a paragraph,
      since its yes, its VM and its owner's lines are the build's; the
      readiness and plan texts say a line each. A plan drawn before it
      (an owner's list there and no proof), and startup scripts with no
      build beside them, go on as before.
    - **The same code path.** `prove` is `next` with the plan not merged:
      the same preflight (with `--proof`), the same yes, VM, lock,
      sign-in, carry, sites, browser, runtime and start, then step 0's
      session and `start.py step0`. It stops once step 0 is committed and
      draws the proof. The yes keeps what it holds (the sites, the
      install, the runtime, the browser): the build asks it again only
      where one of these changed, and says which.
    - **Checks relaxed for the proof, each because the plan is laid,
      not merged:** the plan's own drawing (readiness is still asked
      drawn ready with nothing stale), the plan on the default branch
      (`check_merged`, and `strays` at the start), and `.gitignore` in
      the owner's folder (it goes with the plan, as `open.sh` sends it).
      The folder, the tracker, the VM and its locks, the VM's copy, the
      install tool and the browser are asked as before. The plan's
      documents, as the owner's own git would add them, are made one
      commit on the default branch in the VM's copy by git's plumbing
      (an index and a folder of its own; `refs/kd/plan`), held file for
      file, and the branch made from it. Nothing is written, switched or
      committed in the owner's folder, and nothing is sent.
    - **A fault goes back and the proof runs again by itself.** A stage
      changed meanwhile changes the plan's mark: `prove` lays it again
      and `start.py onto` puts step 0 on it (`git reset --keep` before
      step 0's commit, keeping what its session wrote; `git rebase
      --onto` after); a stack drawn again since step 0 was proven has it
      proven again, its commit kept. `step0` now makes every proof it can
      past a working install and says all that failed together, kept in
      the register (`step 0 refused`), which `conduct.py` says.
    - **After the merge.** `next` finds the register made before it and
      first asks again the folder, the tracker, the VM and the plan held
      on the default branch here, carries that branch in as a bundle
      (`refs/kd/merged`), and `onto --merged` puts step 0's commit on
      it; the register is made again and the build goes on to the cut.
      What step 0 wrote stays on the build's branch, in no plan pull
      request. The VM made at the proof is named in the report while the plan
      waits and once the slice is ready to build, and destroyed only at the owner's word.
    - **Looking inside.** When the VM is made, and in `next` while one is
      there, a line says how the owner opens a shell in it from a
      terminal of their own (`sbx exec -it -w FOLDER NAME bash`), that
      looking is safe and that changing a file there disturbs the build.
    - **Not proven without a paid run:** that a session takes the stage,
      mends a fault at the stack and goes on unasked; that `sbx` takes
      `exec -it -w`, and the plumbing, bundle and rebase in a real VM.
      Unit tests only, with the build's fakes.

145. **No money's ceiling on a build's sessions, and one guard of
    minutes against a hang (2026-12-21, in 0.1.34).** A real build's
    steps were cut at the minutes' ceiling (30 minutes, up to 90 for a
    large step) and at the money's that grew with it, and each was taken
    up by a second session; the owner asked for the limits to go, and
    had said before that the cost does not matter to them.
    - **No money's ceiling.** The one session command (`steer.SESSION`)
      passes no `--max-budget-usd`, no session is handed `KD_MAX_COST`,
      the records keep no money's ceiling, and the scripts give no
      verdict of their own on what a session cost. What each cost is
      still read from its record and kept as before; a session the tool
      itself ended at a ceiling handed it by hand is still said so. A
      caller that gives a ceiling (the evaluation's runner may) keeps it.
    - **One guard of minutes, the same for every kind:** 240
      (`sessions.STALL_MINUTES`), several times the longest step a build
      has taken, whose only purpose is to end a session that has hung.
      A builder's minutes no longer grow with its step's rows: nothing
      needs that once the guard is this wide.
    - **Kept, as they catch real hangs:** the shell's wait on each
      command (five minutes by default, thirty at most; a reader's five),
      the machine's clock beside the wall's, and a planner's ten minutes,
      as it runs inside a builder's own command, which that shell ends.
    - **The texts.** The tests reader is no longer told it has about half
      an hour; it is still told to write each finding as soon as it is
      shown, since only what is in its file is kept, whatever ends it.

146. **A row's journey step is found by its name, a journey's frames
    are held where it is written, and the end mends its own checks
    (2026-12-21, in 0.1.35).** A real build finished its steps and its
    readers and stopped at the last check before its pull request: a
    journey named a step with a title built at run time (a template
    string), the scripts read the source's unexpanded title and looked
    for it whole in the trace, which holds it expanded, and the row had
    no frame. Nothing caught it at the journeys' step, and at the end no
    script named anything a session could run: the conducting session
    asked leave to edit the test by hand, could not commit it through the
    gate, and edited the build's register by hand to undo a step it had
    opened for the row.
    - **By the row's name.** A step whose title opens with the row's name
      and a colon is that row's, whatever follows: `journeys.step_of`,
      `frame_of` and `moment` take the row, and the end, the walk's frames
      and the pull request's text agree. From the source, a template, an
      f-string, C#'s `$"..."` and a concatenation name their row by their
      literal opening; of several steps so named, the last, as before.
      The end keeps the title the trace holds.
    - **Where the journey is written.** The journeys' step's check (the
      principles way, the default) already ran each journey alone; it now
      reads the trace that very run wrote and says each row whose step or
      frame it lacks, naming the file, the row and what was looked for,
      so that the step's builder mends it. A fix step that changes a
      journey file runs that file and holds it so too. No second run. The
      protocol's journeys step writes no trace at its red and green, and
      is held here by nothing new.
    - **No dead end at the end.** `request.py ready` keeps what it said
      (`ready.json`), each no with whether a builder can mend it: the
      clean clone (install, check, tests), the journeys (one fails, a
      shown row has no frame), the screens (a capture fails, a screen no
      row names changed), what the branch holds (a README, the workflow,
      `assumed.md`), and a grave finding of the end's scripts but a secret
      or the owner's own data in a commit. The end then mends: the checks'
      words a finding each (`mend-N:K`, `mend-N.jsonl`), one fixer as the
      end's others (the fix text's one added paragraph, filled only for a
      mend), its step a fix committed through its gate and held by the
      check that said no, never by a test or a trace of its own (on the
      protocol's way, `red --check` takes the check's words as its red, as
      for a red round); then `end.py all` on the head and the checks
      again. Two mends, then the owner's with the checks' words; `next
      --again` is their word for two more. The tree, the register, the
      readers, the findings and the plan are said as before: none is a
      builder's to mend. Once a reader is paid for, a grave finding of the
      end's scripts a builder can mend no longer stops the end at its
      scripts: the checks say it and a mend takes it.
    - **The conduct text** says, in one sentence, that a check that says
      no is answered by what `next` names, never by editing a test,
      opening a step or touching the register by hand.
    - **Not proven without a paid run:** that a fixer handed a check's
      words mends a journey's step, and that the mend holds in a real VM.
      Unit tests only, with the build's fakes; the conduct text's and the
      fix texts' evaluations are stale by the added sentence and line.

147. **A criterion and the stack that disagree are settled in the plan,
    the stack settled mid-build is laid by the step, and five smaller
    faults of the build (2026-12-22, in 0.1.36).** Met in two real
    builds, 2026-12-22, on an older release. A criterion said a check
    runs at each build; the stack ran it once a slice. A step added the
    workflow's line for it, and the gate refused it as a tool's
    settings; the builder asked a gap, the planner answered that the
    stack's document was at fault and changed nothing, an exception was
    recorded, and three sessions in turn met the same refusal before the
    owner was asked. Besides: step 0's journey stopped on a frame that
    came just after its step's end; the owner's "tell me as each step
    starts" was met by watchers each session built by hand; follow-up
    issues were titled by a reader's name and a number, or by a note cut
    mid-sentence; and an item a mend added after the end had finished
    was walked by hand.
    - **Settled where it is written.** The planner's text says, in a
      sentence, that where a criterion and the stack disagree it changes
      one of them in the plan; saying the other is at fault answers
      nothing. For a gap of the stack stage the planner may change the
      slice's criteria and the stack's document and drawing, and the
      stack is drawn by its own script mid-build (`planner.drawn_by`);
      an answer that changes neither a criterion nor the stack's drawing
      does not hold (`planner.disagreeing`): once more to the planner,
      then unanswered. The planner's commits may hold those documents
      (`start.ANSWERED`).
    - **Laid by the step, proven as step 0.** Step 0 keeps the mark of
      the stack's drawing it was proven on and the words it was proven
      with, in every register (`step 0`'s `stack` and `proved with`);
      `start.restacked` is the one reading of whether the drawing moved,
      which `onto` and the proof's next thing now use too. Where it did,
      whether the planner changed the stack on the build's branch or the
      owner's merged plan was brought in, the open step may change what
      step 0 may (`builder.restack_mended`: a tool's settings, the
      workflow's lines, the check command's files), and step 0's proofs
      are made again before its commit (`builder.step0_again`, in the
      protocol's gate and `principles.py commit`), its commit kept, the
      mark kept anew once the step's commit is made.
    - **Asked once, not tried again.** The gate's refusal of a settings
      line says that a row needing it is the stack stage's, asked once
      by `gap`, not worked around, and tried by no other session
      (`SETTINGS_MEND`). The refusal is kept on the step with the
      stack's mark (`settings refused`); a step left open on it, the
      stack unchanged, is asked of the stack stage's planner by the
      conductor, once (`conduct.stack_asked`), before any session is
      started again: settled in the stack, the session lays it; else the
      session is told to put the lines back and commit without them, the
      gap recorded unanswered for the end.
    - **Caught at the stack stage.** A criterion that says what the
      build, its checks or the code host's workflow do, or how often, is
      named by the row of `## Checks` (or `CI:`) that does it, or goes
      back to the slice (`stack.build_problems`); the stack's text says
      so in a paragraph.
    - **A frame just after its step.** Where no frame is at or before a
      row's step's end, the first after it is the step's
      (`journeys.frame_of`); a frame before the end is still the last
      such, as measured on 60 real steps (at most 240 ms old).
    - **`steer.py watch SLICE`.** Run in the background while a `--do`
      runs, it reads where the build stands as `next` does, a look a
      minute, starts nothing, and ends with one line at a step committed
      or opened or the `--do` ended, or by itself after its minutes (20
      by default). The conduct text says it in a sentence.
    - **Issues titled by what a person meets.** A matching's words that
      are only its findings' names are no defect's name
      (`request.nameless`), and a title is the words whole, else their
      first sentence, else cut at a word's end (`request.named`).
    - **The late walk after the end.** The end looks for items no walk
      lists before each run of its checks (`TheEnd.ready`), and `next`
      names the end again where the checks said no since it held.
    - **Not proven without a paid run:** that a planner settles a real
      disagreement in the stack and draws it, that step 0's proofs made
      again at a step's commit hold in a real VM, and that a session
      watches and says each step. Unit tests only, with the build's
      fakes; the planner's, the stack's and the conduct texts'
      evaluations are stale by their added sentences.

148. **No VM: a build runs in a git worktree of the project, on the
    owner's machine (2026-12-22, in 0.1.37).** The owner's decision,
    after two real builds: "I want to get rid of the VM, it has been a
    real source of headaches and complexity. Let's instead have the
    build work in a worktree. Let's remove that from the build and fix
    the evals that would fail, but let's not add any new evals." Most of
    what went wrong in those builds was the VM's own: sites refused,
    files for the wrong processor, a browser from the image's packages,
    a stale copy of the plugin, records and journeys copied across.
    - **What replaces the VM.** One worktree for a slice's build, on its
      branch (`build/slice-NNN`), beside the project
      (`<project>-builds/slice-NNN`, outside any folder git tracks),
      made by the start with `git worktree add` and found again by git
      (`start.worktree_of`), never by a remembered path. Its records are
      in its own `building/SLICE-NAME/`, kept out of commits by the
      repository's shared `.git/info/exclude`; the journeys are copied
      into the owner's folder's `building/SLICE-NAME/journeys/` before
      the pull request names them, and after the merge every record is
      kept there and the worktree removed by `git worktree remove`,
      never where it holds what is in no commit. Everything that ran in
      the VM runs there as ordinary processes; the branch, the pull
      request, its issues and checks are the owner's own `gh` and
      `git`, run by the scripts alone. The proof (144) lays the plan by
      plumbing in the owner's repository (`refs/kd/plan`), and after
      the merge step 0 goes onto the default branch by name: no bundle.
    - **Gone:** `startup/machine.sh`'s VM verbs, the allow list of sites
      and every check of it, the sign-in secrets, the carried copy of
      the plugin and its digest, the browser installed from system
      packages, copying records out, the VM destroyed; the stack's
      `Hosts:` line, forced downloads for the VM's processor and the
      `xz` rule. The stack names `## The machine`: the runtime and what
      else must be there, each with its version, a command that prints
      it, and the owner's one command to install it. Preflight checks
      each here and says that command where one is missing; the build
      never installs anything for the whole system. A stack drawn before
      0.1.37 is drawn as it was and names nothing there: what the
      machine must have is then proven at step 0. The playhouse's
      stacks are left so, since drawing them again moves every commit
      of its reference build.
    - **No longer protected.** Code a session writes or runs can reach
      whatever the owner can on that machine, with their own sign-ins;
      the sites it reaches are no longer limited. Preflight says so in
      one sentence before the yes (`steer.AS_YOU`). What is left is
      guards and detection, not a lock, each cheap and each with a unit
      test: each session is started in the worktree without the code
      host's or cloud accounts' sign-ins in its environment
      (`sessions.withheld`); its file tools may write only under the
      worktree (`--allowed-tools ... Edit(//WORKTREE/**)`, read from the
      model's command's documented rules, not tried by a paid run); a
      step's commit is refused where the owner's folder or another
      worktree moved since the step opened (`start.moved_since`,
      `builder.py still` for the owner's own moves); and each
      session's record is read for paths it named outside the worktree,
      kept in its folder, and said by `next` in one line only where one
      of them was changed (`sessions.outside`). The builder's and
      fixer's texts say in a sentence to write nothing outside the
      folder but the tools' own caches, install nothing for the whole
      system and touch no cloud account of the owner's.
    - **Superseded by this:** decision 73 whole; the VM parts of 19,
      52, 79, 132, 137, 142 to 147 (what they say of the VM, its sites,
      its sign-in, its copy and its destruction). The evaluation rig's
      own VM is not the build's and is unchanged.
    - **Not proven without a paid run:** that a build goes through in a
      worktree on a real machine, that the permission rule holds the
      file tools as read, and that the guards say only what they
      should. The texts changed (the conduct text, the builder's and
      fixer's sentence, the stack's and readiness's) are stale for their
      evaluations; no evaluation was added.

149. **One builder builds a slice, and one script records and checks
    (2026-12-23, in 0.2.0).** The owner's decision, after three real
    plans were each built more than one way and the builds measured
    side by side. The stepped build gave stronger tests and a worse
    product: design parts left unbuilt, screens unlike the approved
    pages, a check red on the code host that passed locally, and five
    to eight times the hours. One session holding the whole plan built
    a product that worked and matched its screens, with weaker tests;
    given the test rules in its text it closed half of that gap.
    - **Who builds.** The owner's own session, with the `build` skill
      (`steps/25-build/eval/build-skill.md`), in the build's worktree.
      No headless builder: only that session can put a question to the
      owner. It names the slice's core rules, builds a foundation in
      one commit, then the core on real data, then the rest, and may
      hand tracks to helpers after the foundation.
    - **Rules written once.** `shared/how-we-write-code.md`,
      `shared/how-we-write-tests.md` and
      `shared/how-a-question-is-handled.md` are given to every session
      that writes or changes code; no skill repeats them. A question
      that is the owner's is never answered by a builder: where it
      matters for the core it is set aside and the rest built; where it
      does not it is saved for a later slice and filed.
    - **The script.** `build/build.py`: `begin`, `note`, `check`,
      `holds`, `mutation`, `screens`, `ready`, `read`, `deliver`
      (`steps/25-build/README.md`). It refuses twice only: `begin` on a
      no of the machine, the plan or the owner's yes, and `deliver`
      without a `ready` that said yes of the head commit. Everything
      else it reports, each no ending with what to do next. A quality
      gate is still a gate: it is in the stack's one check command,
      which `ready` runs on a clean copy with a bare environment, and
      a red check is no delivery. A failing check prints its gate's
      line from the shared page, read from the page and never copied.
    - **What it reuses.** The machine's checks and the owner's one yes
      (`steer.looked`, `startup/allow.py`), the worktree and the plan's
      readers (`start.py`), the clean copy (`end.clean_copy`), the
      small changes to a line (`builder.changes`), the picture reader
      (`end.capture`, `end.pixels`), the cold copy, the cold reader's
      text and the findings' form (`read.py`), the session seam
      (`conduct.session`), and the watching of the code host's checks
      (`request.watch`). It reads no register.
    - **Mutation, both ways.** Each small change to a line the build
      added is run against the test files that start nothing, each run
      alone by a command the builder writes down (or the one the
      stack's proof left). Where every file can be run on every change
      inside a quarter of an hour it is, and the files that notice
      nothing another does not are listed, to be folded or deleted;
      past that, each change is run until one file notices it and the
      second list is said to be not measured. It is by file and not by
      test. A change no test noticed holds `ready` until it has a test
      or a note saying why no person could observe it.
    - **Screens.** The builder saves each state as the product shows it
      and the script sets it beside the approved page, drawn by the
      same browser: the same, or the share of the picture that differs
      and the two files to look at. A script cannot tell an example's
      own words from a real difference, so a difference is the
      builder's to look at and never a refusal; a state not saved
      holds `ready`.
    - **Fixes and issues.** What the one reader shows by running it is
      mended in one batch where it is inside the slice, each fix held
      to what the finding names; a follow-up issue is opened only for a
      question saved for a later slice. A label the code host refuses
      no longer stops an issue: it is opened without one.
    - **Routing.** The startup report sends a slice planned and ready
      to build to `build.py` where the plugin has the build's text, and
      the conduct text keeps the stack's proof and a build that
      `steer.py` steers.
    - **Still there.** The stepped build (`steer.py`, `conduct.py`,
      `builder.py`, the register, the planner) is not removed: it goes
      once this way has held on a real build.
    - **Not proven without a real build:** that a builder follows the
      text, that the mutation's command and its quarter of an hour fit
      a real stack, that saved screens come out at the approved page's
      size, and that the reader's session runs as started. No
      evaluation was added; the conduct text's description changed and
      is stale for its evaluation.

150. **The stack's own tools in place of home-made measures, and what
    the first real build showed (2026-12-24, in 0.2.0).** The builder
    built a real slice once. The product was written in about twenty
    minutes; the checking round took two hours, most of them this
    script's own doing. Mended in one batch, the version unchanged.
    - **Mutation is the stack's tool's.** The home-made changes to a
      line are gone from `build.py`. They broke every line the build
      added (a linter's settings, a stylesheet, a page's markup), took
      a test that called `exec()` on a pattern for one that starts a
      program, and gave figures no audit shares. `mutation` now runs
      the project's own mutation command on a clean copy of the head
      commit and reads its report, JSON in the form the mutation
      testing tools share (StrykerJS, Stryker.NET, Stryker4s,
      Infection). The builder sets the tool up in the foundation, on
      the files that hold rules, and writes its command and its
      report's path in the records' `mutation` file. Said: the breaks
      made, noticed, run and not noticed, on a line no test runs, the
      score; those not noticed by file with line and kind; the files of
      code the build added or changed that the run broke nothing in.
      With no command it is not measured, and nothing stands in.
    - **Repeats are by test, from the same report.** A test that ran a
      broken line and noticed no break that another test did not
      notice too is listed, where the report names every test that
      noticed each break. A run
      that stopped at the first says so, with the tool's setting that
      runs them all.
    - **No note for each break.** A real build was asked for a note for
      each of 778 breaks, wrote them by a script of its own, and the
      notes then made its pull request longer than the code host
      takes. A break no test noticed no longer holds `ready`: each is
      weighed in the one round of mending, a file at a time. `ready`
      is held for mutation only where the project has a command and it
      gave no report of the head commit.
    - **Screens at the plan's width.** The machine's browser kept a
      window wider than the 360 the pages are planned at, so every
      picture differed and all were compared by eye. The approved
      pages are now drawn by the project's own Playwright where it has
      one (`screenshot --viewport-size 360,800 --full-page`), the whole
      page; where it has none the machine's browser is used, and a
      picture that did not come out 360 across is said to be not
      measured, with no difference reported. Pages of different
      lengths are compared over the rows both have.
    - **A pull request's notes fit.** The notes after the builder's
      text are whole notes in a fixed order (set aside, not built,
      missed, disagreed, saved, in the way, chosen, looked up) up to
      60,000 characters in all, then a line saying how many are left
      out and where every one is kept. `deliver` never fails for
      length.
    - **Nothing of the script needs reading.** The builder read some
      800 lines of `build.py` to learn what its commands change. The
      script with no command, and `begin`, now say of each command
      what it does, what it changes, how long it may take and what
      makes it say no.
    - **Unplaced issues wait behind a planned slice.** An earlier
      build's follow-up issues sent a merged plan back to the slices,
      and the report never offered the build. Open issues not placed
      yet no longer stand before a slice that is planned and merged:
      the report offers the build and says they are placed after it.
      Every other reason for a coming-back stands as it did.
    - **The text.** Three sentences of the build skill: the mutation
      tool and the linter's own switch against silencing marks belong
      to the foundation; each screen is looked at once more with the
      text at twice its size; a break left alone is said in a sentence
      for its file.
    - **Not proven without a real build:** that a mutation tool runs
      on a clean copy with a bare environment and writes its report
      where the builder says, how long it takes on a real slice's
      rules, and that the project's Playwright draws a saved page from
      a `file:` address with the browsers the project installed.
151. **What the second real build showed: whose the mutation tool is,
    commands from the worktree, a failing check that explains itself,
    a gate changed told from a script renamed, and pictures to look at
    in place of a count (2026-12-24, in 0.2.0).** The builder built the
    same slice again in 34 minutes from the owner's yes, with 19 notes
    where the first had 815. An audit of it found no grave defect.
    What it showed is mended in one batch, the version unchanged.
    - **A tool that only checks the code is the builder's to add.**
      The plan's stack named no mutation tool, the code page said a new
      dependency is the plan's to decide, and so the builder rightly
      added none and the measure fell between the two rules. The page
      now tells apart a dependency the product runs on (the plan's) and
      a tool that only checks the code and never ships (a mutation
      tool, a linter's plug-in): where the stack names none, the
      builder adds the established one for the language and notes it
      as `chose`. The skill's foundation and `mutation`'s "not
      measured" say the same.
    - **Every command from the worktree, and a build by its name.**
      Run inside a build's worktree, a command said the build had not
      begun, and from the project only the build begun last was
      reached. A command is now of the worktree it is run in, found
      among git's worktrees by its branch; from the project's folder it
      is of the build begun last, `--as NAME` after any command names
      another, and where a slice has several builds and none is named
      the first line says which this is. Each command the script
      prints carries its build's name. `startup/allow.py` finds the
      owner's yes from a worktree by the worktree's own `.git` file,
      which names the project's.
    - **A failing check says why.** The check passed in the worktree
      and failed on the clean copy, and the builder read the script and
      ran the check by hand. A failure now prints the last 60 lines of
      what was said, keeps the whole in the records
      (`check-failed.txt`), says how the clean copy is made and with
      what, and names the three usual causes of the difference: a file
      in no commit or passed over by git, a step that relies on what an
      earlier step or run left, a setting only this machine has.
    - **A gate changed, and not a script renamed.** `check` listed
      every script of `package.json` whose name or line had changed,
      though the check ran what it had run. It now
      follows the stack's check command through the scripts (a name, a
      pattern, `run-s`) to the commands that run a tool, and says only
      those that are gone or run with other words. An ignore list is
      said where it grew. A tool's settings file that changed is said
      in one line to be read, with the count of its new lines that
      name an ignore, an off, a skip or a limit; which of those
      loosens a gate is not a thing this script can tell.
    - **Screens are looked at, not counted.** Drawn at a true 360 the
      ten screens "differed" by 10 to 32% of their pixels, since an
      approved page holds an example's words and the product the real
      ones: the count said nothing, and the builder compared by eye
      again. `screens` now makes one picture for each state, the
      approved page on the left and the build's on the right (the
      first three screens of a long page, the whole pictures named),
      and a second with both at twice the size, which is the page
      drawn half as wide as a browser at 200% shows it
      (`--viewport-size 180,400`; Playwright's command has a size for
      the window and none for the text). The builder saves
      `STATE-twice.png` beside `STATE.png`, or `STATE.html` alone. It
      says what to look for and counts nothing; `ready` is held, as
      before, only for a state neither saved nor noted.
    - **The text.** The skill's foundation sentence, its paragraph on
      looking at the product running and the `screens` row of its
      table; one sentence of the code page.
    - **Not changed, and worth knowing:** the owner's one yes is kept
      for a slice, so a second build of it under another name is not
      asked for again by the script.
    - **Not proven without a real build:** a page drawn 180 across by
      the project's Playwright, the pictures of two as a session reads
      them, and how long reading the pictures of a long page takes.
152. **What a third real build showed, on a second project: gates
    seen to fail, what a mutation run left out and how its breaks were
    caught, a round of mending that is confirmed, and a build in a
    session of its own (2026-12-25, in 0.2.0).** The builder built a
    larger slice, with a sign-in and outside services stood in for, and
    set up the mutation tool itself, as decision 151 lets it. An audit
    found no grave defect, and four things the build's own checks had
    not said. They are mended in one batch, the version unchanged.
    - **Each gate of the check is seen to fail once (`gates`).** The
      duplication tool had been told, since the foundation, to end
      with 0 whatever it found, and nothing said so. The new command
      plants one small fault of each kind in a clean copy of the head
      commit (a type error, a lint error, an unused name, a block
      written twice, a failing test, and a function no test runs where
      the project sets a limit on coverage), written in TypeScript,
      JavaScript or Python, and sees the check fail on each. Where the
      check runs a `package.json`'s scripts, every fault but the
      failing test is planted at once and each script that runs a tool
      is run by itself, so that one fault is not hidden behind
      another's failure, then the failing test alone: about two
      checks' time. Otherwise the whole check is run once a fault. A
      fault counts as caught only where the failing command's words
      name it and name its kind, the planted names taken out first, so
      that a tool listing every new file as unused proves its own kind
      only. Another language is said not proved, and the builder does
      it by hand. `ready` runs it where the gates were never proved or
      a file that may hold one changed since, and says no for a gate
      that cannot fail until it is mended or a `chose` note (`gate
      KIND: ...`) gives the reason: a check that passes whatever is in
      the code is a claim of passing that nothing backs. A limit on
      coverage is planted for only where the project sets one that the
      script can see: the tests page holds coverage to be a result, so
      a project without a limit is told so and not held.
    - **`mutation` says what the run left out, and how breaks were
      caught.** The builder had set the tool on nine files, about half
      of what a run over all the product's code breaks, and the report
      read well. It now lists each file of the product's code the
      build added or changed that the run did not break, with its
      lines, under words that say a file holding a rule belongs in the
      run; gives the share caught outright apart from the share caught
      only by running out of time, with what that means; and counts
      the breaks by the test file that noticed them, from the report's
      own `killedBy`. The standard report does not say what level a
      test is, so the files are named and the builder reads which run
      the product; with a tool that stops at the first failing test
      only the first is named, and that is said.
    - **The round of mending on mutation is confirmed.** One round
      took the score from 72% to 82% and was not run again as part of
      the round. The skill now ends the round with the run once more,
      leaves no break in a file that holds a core rule without its
      test or its sentence, and gives a break caught only by running
      out of time a test that calls the rule directly. Still one
      round, and still no number to reach.
    - **Settings nothing applies hold no criterion.** Three criteria
      were counted held through settings written as data that no
      command applied, while four like them were noted not built.
      `holds` cannot see whether a test would fail, and now says so;
      the skill says such a criterion is noted `not-built` with what
      would apply it.
    - **A build is begun in a session of its own.** The session had
      planned the slice again first and was full, so it handed the
      whole build to a copy of itself and relayed. The skill now says
      to begin a build in a session of its own, and where the session
      is already heavy to say so and offer a fresh one. Helpers for a
      slice too large stay as they were.
    - **Rough, and known to be:** the faults are generic, so a tool
      that words its finding in a way the script does not look for is
      said not caught though it failed; the function no test runs is
      put in the first file of the product a test names, which the
      fast tests may not load; scripts of the check that no planted
      fault touches (a secret, a workflow, a format, a journey) are
      listed and not proved; twenty minutes is the most the faults are
      given, and what was not tried by then is said.
    - **Not proven without a real build:** the faults against real
      tools (a type checker, a linter, a tool for unused names, a
      duplication tool, a test runner with a limit on coverage), and
      how long two rounds of a real check's scripts take.

153. **What a fourth real build showed: the script's own costs**
     (2026-12-25).
    - **Seen:** the code was written in about 40 minutes of a build of
      2 hours 40. Four mutation runs took about 100 minutes, two of
      them inside `ready` after mends of a few lines. `begin` refused
      for a sign-in that its own line said no step of the build needs.
      The planted failing test was counted as caught by the formatter,
      which only read its file. The mutation report named an empty
      test file where the tool ran the tests as one command.
    - **Mended in the script:** what is set up outside and not signed
      in is said and no longer keeps a build from beginning; a failing
      test is proved only by words a tool says once it has run it;
      `ready` takes the mutation as last measured on a commit of the
      build, says the commit and what changed since, and measures only
      where there is no measure yet; a report that does not tell the
      tests apart says so, and says that the tool's runner for the
      test tool would.
    - **The skill kept as it stood:** a first cut of it, made the same
      day, took out sentences that earlier runs had shown to work (the
      linter's switch, the faults to look for on a screen, the rules
      of mending) and was put back. Looked at run by run, the problems
      the earlier batches answered were general ones and the builds
      got better on each: mutation measured by the stack's tool,
      screens matched, gates seen to fail, rules tested directly. One
      sentence changes, because `ready` does: it takes the mutation as
      last measured. A sentence is cut only on evidence that a build
      does as well without it; a finding that is one tool's detail
      goes into what the script prints, not into the skill.
    - **Left as it is, and why:** criteria counted as held by a test
      of settings that nothing applies, and a part of the design left
      unbuilt, both come from building on stand-ins with no cloud
      ground; that is the next rounds' work, not a sentence here. The
      files a mutation run leaves out are already listed by the
      script, and the builder took two of them in.
    - **Not proven without a real build:** each of the four mends
      against real tools.

154. **What a fifth real build showed: what a picture cannot show**
     (2026-12-26).
    - **Seen:** the build met the bar on time, mutation, criteria and
      the check, and none of the mends of decision 153 got in its
      way. A shade laid behind a phrase covered part of a small mark
      beside it, and the builder, looking at its pictures, wrote that
      every mark stood clear. In the picture of the whole page such a
      mark is a few pixels; the picture "at twice the size" is the
      page drawn half as wide, where a letter is no larger; and a long
      page is shown smaller still. Drawn at twice the pixel density,
      the same place shows the fault plainly. A limit on coverage set
      in the test command's own words was not seen, and the six lines
      planted would not have brought a product of 1,600 lines under
      it. A note on a gate was refused for the everyday word for it.
    - **Mended in the script:** `screens` asks, for each state with
      small type, marks or something laid over text, for one window
      of the page at twice the pixel density, lists each such picture
      to look at, and says of one that is no closer than the page
      that it is not; the code planted to prove a limit on coverage
      is as much again as the product has, in small functions, and a
      limit in the test command's flags is seen; a note names a gate
      by its kind or by the word a person would use.
    - **The skill and the shared pages unchanged:** the skill already
      names a mark hidden or run through as a fault. What was missing
      was a picture in which it can be seen, and that is the script's.
    - **Not proven without a real build:** that a builder saves the
      close picture where it matters and sees the fault in it; the
      larger planted code against a real coverage tool.

155. **Planning for the core, first parts** (2026-12-26). The second
     round of the redesign moves planning's effort from the edges to
     the core. Its first four parts change no stage's order.
    - **The second reviewer of the answers is removed.** It could
      only move an answer into core, and the drawing waited on it. A
      builder that holds the whole plan notes what the plan missed,
      which acts later but on what a build really met. A plan already
      reviewed stays valid.
    - **The stack may name the mutation tool**, with its runner for
      the project's own test tool, and its command. A real build that
      chose such a runner by itself measured in two minutes what took
      twenty-eight with a runner of any command. Allowed, never
      required: no merged stack is refused.
    - **The plan says which document wins** where two disagree, in
      the order the shared page on questions gives, and that what was
      chosen without asking is the owner's alone to overturn.
    - **A shared page, "How we plan"**, is named to every planning
      stage by the startup report, and not to a build.
    - **Not proven without a real plan:** each of these; the page is
      read, so far, by no stage's own text.

156. **A stage for the core, before the questions** (2026-12-26).
    - **What it is:** between research and the questions, one
      document for the slice: its core rules (each with the wrong
      result a person would get, worked on the owner's real data
      where they have it, and brought to one reading), the owner's
      tie-breakers, and a plain prototype of the core flow that the
      owner clicks through. A script checks the document's form and
      nothing of its content.
    - **The owner is asked two things:** what wins when things pull
      apart, and whether this is the flow.
    - **A record of a look** is the owner's own dated words. A
      session's own look is none.
    - **Nothing real is written:** a rule worked on the owner's data
      is recorded by the kind of row tried and what came out.
    - **The prototype is plain pages**, linked, with no script; the
      design system is chosen later, as before. Pages can be shown on
      the machine's network address under a path that cannot be
      guessed, only when asked for, and the report says who can then
      reach them.
    - **Older plans stay as they are:** a slice whose questions are
      drawn is past this stage, and the stage enters no checksum.
    - **The builder is shown the plan's core rules and tie-breakers**
      when it begins, to confirm and not to invent.
    - **Left for the next part:** thinning the questions and the
      stages after them to what the core and the prototype reach.
    - **Not proven without a real plan:** all of it. The cases of
      the stages after research were written before this stage and
      would send a paid run to it first.

157. **Planning spends its depth on the core** (2026-12-26). For a
     slice that has a core document, and for no other:
    - **Research** walks what the slice's criteria reach of a
      lasting thing's life; what lies beyond is a row with its name.
    - **The questions** ask a reached state of the slice's criteria
      and of what the outside can answer, not of five general
      events; a value once, not once for each way it can be wrong;
      and nothing of availability, targets, noticing or settings
      unless the slice keeps a question of limits, logging or
      configuration.
    - **An answer is core** where it belongs to a rule of the core
      document, named, or cannot be undone.
    - **The design** gives a home to what fails on the core's path;
      **the screens** show the prototype's steps, what a criterion
      reaches and what a core answer names. A state off that path is
      the builder's to answer when met, from the tie-breakers.
    - **What the owner said is theirs to look after** (how they sign
      in to an outside service of their own) is a fact with their
      words, and is not asked again.
    - **Two checks of the screens report and no longer hold** for
      such a slice (a list not drawn empty, or with fewer than
      twenty rows): a script cannot tell whether a criterion fills
      the list.
    - **A plan without a core document is planned exactly as
      before**: every merged plan, fixture and case.
    - **Not proven without a real plan:** how many questions are
      drawn, how long planning takes, and what a builder then lacks.
      Tried on the next slice of a real project, then built.

158. **Four mends from the sixth and seventh real builds** (2026-12-26).
    - **A planted fault is caught only by its own gate.** A check's
      duplication tool printed a figure and never failed; the
      unused-code tool failed on the planted copy's two files, and
      the copy was said caught. Every planted fault now has a control
      that differs from it by the fault alone, the planted code is
      loaded by a planted test where a test of the project loads a
      product file by a path, and each command is run first with the
      controls. A command that fails as much without the fault proves
      nothing ("not proved", with the line it failed on); a script
      that names two faults at once is run again with each alone.
    - **With a core, a state is asked only of what reaches it**: the
      criteria `kept.md` names for it, and an outside system's three
      failures only where a kept question of calling that system
      says the slice calls it while it is used. The systems left out
      are named in one line. A slice drawn and answered before keeps
      its drawing, so no answer settles a question drawn no more; one
      not answered yet is drawn narrowed.
    - **The builder's first check makes nothing without the yes given
      now.** A yes left by an older build, whose worktree was gone,
      made a worktree and a branch. A yes on record now only picks up
      a build whose worktree is there; the worktree the stack's proof
      left is still taken up on the proof's yes, which told the owner
      it covers the build.
    - **The screens stage keeps pictures of each page**: the whole page
      360 across and the same at twice the pixel density, at `draw` and
      by `look`, in no commit, each path printed with what to look for.
      They count nothing and the drawing never waits on them.
    - **The skills and the shared pages unchanged.**
    - **Not proven without a real build or plan:** the controls on a
      real check (a formatter that fails on planted code withholds the
      gates after it, as before); how many questions a core slice now
      draws; that a session looks at the close picture and sees a
      covered mark in it.

159. **A log to learn from, kept as the plugin is used** (2026-12-26).
     Finding what went wrong in a run meant reading whole session
     records by hand.
    - **Kept by hooks, so no stage script changes:** each run of one
      of the plugin's scripts (its command, slice, exit and time, and
      the first lines of what it printed where it failed), each
      refusal of the plugin's own hook, each of its skills loaded,
      each message of the owner (its length, its text cut short),
      each session's start, end of turn and cut to a summary, and
      where the session's record is.
    - **Kept in the plugin's data folder**, by project, never in the
      project nor on a code host, and only where the plugin is at
      work. No setting of the machine is kept; a line that reads as
      a key is dropped.
    - **A session can leave a note**: something in the way, or
      something missing. Every planning stage is told the command in
      one line. The build's own notes stay where they are.
    - **A digest of each run**, one page, written when a plan's pull
      request is opened and when a build is delivered: time by stage,
      working and waiting; what was refused, how often and how long
      in a row; notes, gates and findings; cuts to a summary; what
      the owner said after a stage's first message; red checks. It
      says what it could not read.
    - **Read by whoever improves the plugin**, across projects, with
      a list of the digests not yet gone through. No stage shows it
      to the owner.
    - **Not proven without real use:** that the hooks fire as the
      documentation says in every event, and that a digest saves the
      reading it was made for.

160. **Two mends from a real build: the plan read once, and no copy
     left behind** (2026-12-26).
    - **The builder is given each document of the plan once, with its
      size and the total.** A builder read each document and the
      drawing a script made of it, compared them with `diff`, and read
      the research's saved pages, all through the shell, whose output
      was cut; its context was cut to a summary a quarter of an hour
      in. Of each pair the one read is the one that holds what the
      build relies on: the answers' drawing (it names the criteria as
      the tests name them), the design as written (its order of harm,
      the states each part keeps, why each decision was taken), and
      the drawings of the core, the open facts, the screens, the stack,
      the readiness and the plan. The other is named beside it with
      what it adds and when to open it, and of the answers, the ones
      whose words the drawing does not carry, by name; one that adds
      nothing is named as not read. The research, its saved pages, the
      questions, the tests' scripts and the second reader's verdicts
      are named apart, not to be read whole. Each document is read with
      the file tool, a part at a time where it is long, never through
      the shell. No planning document changed: on two real plans the
      reading went from about 36,000 and 44,000 words to about 22,000
      and 25,000, with some 340,000 to 390,000 words of sources apart.
    - **A clean copy of a commit is taken away however its command
      ends**, short of a kill no process can catch: an error, an
      interrupt, or a signal to end it, whose handler stands while the
      copy does. Each copy names the process that made it; the next
      copy made prunes the registrations whose folder is gone and
      removes each copy of the scripts' names in the temporary folder,
      of this project, whose maker no longer runs (one made before
      makers were named, once it is a day old), and says so in one
      line. A worktree of another name, place or project is never
      touched. The four places that made such a copy now make it one
      way.
    - **The skills and the shared pages unchanged.**
    - **Not proven without a real build:** that a builder reads the
      list as given and keeps the plan whole for longer.

161. **The build in steps and the stack's proof taken out** (2026-12-26).
     The one builder (0.2.0) builds every merged plan, and nothing of
     the build in steps ran any more but the stack's proof before the
     plan's pull request. In two real plans the proof ran several
     headless sessions, proved none of the stack's limits, and neither
     build used what it made: each builder laid its own foundation and
     proved its own gates with `build.py gates`.
    - **Planning ends with readiness and the plan.** The stage "the
      stack proven" is gone from the report, the plan's drawing has no
      section on it, and the hook lets no `steer.py` through. A slice
      planned with a proof keeps its drawing, which nothing reads: it
      reads as planned and ready to build as before.
    - **What the proof left is never built over.** `begin` takes up no
      worktree it did not begin: where one holds what an earlier proof
      left, or an earlier build, it says so and offers to build beside
      it under a name of its own (`--as NAME`). A yes kept by the old
      steering script picks up nothing; the owner gives theirs again.
    - **What the one builder used is kept, and moved, not written
      again:** the machine, git, the clean copies and the code host's
      checks (`build/machinery.py`); the plan as the build reads it
      and every check before `begin` (`build/planned.py`); the one
      reader's cold copy, session and findings (`build/read.py`, whose
      `findings` command the reader's text names). Each with its tests.
    - **Removed:** the steering script, the conductor, the start, the
      stepped builder, the end, its readers, fixers and request, the
      planner and the principles, the helper that drives pages; the
      skill `conduct`; the texts and rigs of stages 17, 18, 22 and 24;
      of stages 20 and 23 all but the cold reader's text and three kept
      as material for what follows (security, accessibility, an outside
      reviewer's comments); the runners, scorers, places and held-out
      tests of the playhouse that only the build in steps used.
    - **The stage texts:** only the sentences that spoke of the proof,
      of step 0 before the merge or of the build in steps, each changed
      as little as makes it true. The build's text and the shared pages
      unchanged.
    - **Not proven without a real build:** that a builder given an old
      slice's leftover worktree goes beside it as told.

162. **Cloud ground: what the build makes in the owner's accounts**
     (2026-12-26). Of two real builds, one product was never put up:
     its builder asked for the whole deploy in one command at the very
     end, and the session's own permissions refused it, since a deploy
     goes only where the owner's own message in that session names it.
     The deploy tool it wrote named nothing as a group, had no way to
     remove what it made, and would have taken over what was already
     under its names. The other product goes live only when its pull
     request is merged, and nobody tried it at its real address.
    - **A page every session is given**, "How we treat what is the
      owner's": their word first and by name, asked once for a
      project's ground; create and never take over, one name for all
      of it and one command to remove it, the guard on money made
      first; what is kept and what never is; at hand-over, what was
      made, what it costs and how to remove it. `begin` prints it with
      the three before it, and the startup report names it to every
      planning stage beside how we plan.
    - **The stack says the ground** (`## Ground`): a block a service,
      with what is made there by kind, the one name it all carries, its
      cost a month with the research fact the figure comes from, the
      one command that removes it, a read-only command that lists what
      is there, `before the merge` or `at the merge`, and the guard made
      first (`no guard: <why>` only where nothing can cost); or `None:
      <why>`. Where the product goes up, `- deploy:` and `- smoke:`
      beside `- mutation:`, and the smoke test reads the live address
      from `SMOKE_ADDRESS`. The script checks form alone, and refuses a
      value that reads as a secret. The plan shows the ground to the
      owner in a line a service, under what is theirs to set up.
    - **A stack drawn before is drawn as it was**: no stale, no refusal.
      Its ground is "not planned", and the builder's `ground` says that
      anything outside this machine is then asked of the owner first.
    - **The builder's `ground`** says the ground for the owner in one
      message, with the two lines for a command this session's own
      permissions refuse (not got done another way; the owner names it
      in their own words, or runs the one line themselves). `yes` keeps
      their dated words, refused where they name nothing of it. `free`
      and `made` run a read-only command the builder gives, never one
      holding a word that makes, and keep how it ended and the line
      that named the thing, said as evidence and not proof. `made` is
      refused without a yes on record that covers the ground, for a
      name that does not carry the one name, and where the check does
      not show it. A thing made before the guard, or under a name not
      looked at first, is said. The hook asks the owner before `yes`,
      `free` and `made` each time.
    - **One ground file for the project**, `ground.md` beside
      `sources.md`, written by the script alone and committed with the
      build's branch: the next slice's builder reads it, and is asked
      only what its own ground adds. "Adds" is told from the grants on
      record: a thing of a kind not granted at that service, another
      name, a figure a month above the one granted, the product put up
      where it was not.
    - **The smoke test at the live address** (`smoke`), on a clean copy
      with nothing set but the address, kept with its commit on this
      machine and in the build's records. `ready` says no where the
      product goes up before the merge and none passed of this commit
      (or of one from which only the ground file changed), unless a
      `not-built` note says `put up: ...` with why. Where it goes live at
      the merge, `deliver` says the smoke test comes after the merge,
      and the startup report says so for that slice until one passes.
      The digest of a run names a smoke test that failed.
    - **The skills and pages:** the build's text in four places, and
      "the three shared pages" made "the shared pages" twice; the stack's
      text in two. No other text changed.
    - **Not proven without a real build:** that a builder asks the
      ground once and whole, that an owner's yes in their own words gets
      a deploy past the session's permissions, and that a cloud's own
      list command shows a name taken as this script reads it.

163. **A second reader who only looks, and two pages: how we build a
     screen, how we report** (2026-12-26). Audits of two real builds
     found three faults their one reader did not, each seen only in a
     picture of the rendered screen: a shade covering a mark that
     follows highlighted text, an underline through a mark in a second
     browser engine, a typed value cut off in its field at twice the
     text size. Both pull requests made claims that could not be
     reproduced. The owner approved the three texts word for word.
    - **The looking reader** (`steps/20-readers/eval/looking-text.md`):
      a phone's width, every screen and state it can reach, the whole
      page and close pictures, at twice the text size by zoom and by the
      browser's own text size, in a second engine where one is there;
      every finding something it saw in a picture it took. Its closing
      parts are the cold reader's, but for where its pictures go, the
      browser it has, a port of its own beside the other reader, and
      `grave` true also where text a person relies on is shown wrong
      or in part. It supersedes the accessibility text, deleted.
    - **`read` runs it beside the cold reader, at once, only where the
      slice has screens** (as the plan's screens say: `has_screens`).
      Each has a clean copy and a room of its own, and both are held
      alike: the sign-ins withheld, the file tools let write in its own
      room alone, the most capable model, the same minutes. Its
      findings are marked with their reader; one reader that cannot be
      run, whose findings cannot be read or that runs out of its
      minutes loses none of the other's, and how each ended is said.
      The pictures the looking reader names are where `read` says. The
      records keep of which commit the readers ran, how each ended, and
      whether the slice is read: once both have ended, or the one
      where there is no screen. `begin`, `ready` and the digest of a run
      say one reader or two as the slice has.
    - **Two shared pages**, "How we build a screen" and "How we
      report", given by `begin` (six pages; the first only where the
      slice has screens) and named in the build's text.
    - **The build's text in three places** (the pages, the readers,
      its description); no other text changed.
    - **Considered and left out for want of evidence:** a skill for an
      outside reviewer's comments, since no outside reviewer commented
      on either real build's pull request; and a security reader, since
      the builder of a sign-in slice found its own security faults.
      Their texts stay as material.
    - **Not proven without a real build:** that the looking reader
      takes and looks at every picture and finds a covered mark in one;
      that two readers at once do not meet on one port; that a builder
      reports by the new page.
164. **Two faults of real use, mended (2026-12-28, 0.2.1).** The first
    two issues filed from the learning log.
    - **The data folder's path is kept for each copy of the plugin.**
      A session's own shell is not told where the plugin keeps its
      data, so the startup hook keeps the path in the user's home. It
      was one file for the machine. With two copies of the plugin at
      work at once (one installed, one loaded from a folder), the
      session started last moved every other session's scripts to its
      own data, and a build's commands said the build had not begun.
      The hook now keeps the path in a file named by the copy's own
      folder as well, and every script reads that one first
      (`startup/allow.py` kept_for). The machine's file is still
      written and read after it, for a shell that names the folder
      another way.
    - **A scan of what changed reads the files git does not track
      yet.** `source.sh scan … --since REF` read a diff, which names no
      untracked file: the scan before a plan's pull request left out
      the whole new slice folder and said that no value was written.
      It now reads every line of each untracked file too, but what git
      is told to ignore and the copied pages, and its last line says
      so.
165. **What the gate check plants passes the project's own formatter
    and linter (2026-12-30, 0.2.2).** In four real builds in a row
    every kind of gate was recorded "not proved": the check failed as
    much with every fault taken out, on the planted files themselves.
    Three causes, each seen on the project's own tools, in a copy of it:
    - **Written as the product is written.** The planted TypeScript had
      no semicolons, single quotes and two spaces, whatever the product
      used, and the format check failed on it. It is now written with
      the product's own semicolons, quotes and indent, read from its
      files (`build.py` style_of, styled).
    - **The copy is a table, not a function.** The duplicated block was
      a function of twelve branches, which a limit on complexity fails
      with the copy taken out. It is now a table of 36 rows: no branch
      and no function, and still some 40 lines for a duplication tool.
    - **The planted test is called as the project's tests are**
      (awaited, or marked void), where a linter asks that of a promise.
    Tried on the real project's tools: with the controls planted its
    format, lint, types, unused, duplication and test commands all
    pass, and each fault makes only its own command fail. Not done: the
    planted code is not run through the project's formatter itself, so
    a rule beyond those three (a shorter line, another order of
    imports) can still fail a control; the record then says so, as now.
166. **A merged build is marked by its own pull request, and closed by
    one command (2026-12-30, 0.2.3).** After each of seven real builds
    the slice still read "chosen" and its requirement's box was open,
    for the next plan's session to mend; six worktrees, their branches
    and what they had started were still on the machine after their
    pull requests had merged, and one build's records went with its
    worktree when that was removed by hand.
    - **The marks ride in the build's pull request.** `deliver`, where
      no criterion is noted as not built, says the slice built in the
      set of slices and checks the box of each requirement whose every
      slice is then built, in a commit of its own on the build's
      branch. Merging is what marks them, so nothing is left to do
      after. `ready`'s yes of the commit beneath that one still stands.
      Chosen over a second pull request after the merge, which would be
      one more thing for the owner to merge after every slice. The
      cost: the default branch says "built" from the merge on, though a
      smoke test run after the merge may yet fail. The startup report's
      own reading of merged work stays as it was, for a build delivered
      before this or a set changed meanwhile.
    - **`build.py close SLICE`.** Once the code host says the pull
      request is merged, it copies the build's records into the
      plugin's data folder (with `closed.json`: when merged, when
      closed, what was removed and left), and only then removes the
      worktree, the local branch, and the processes left working
      inside the worktree that have no terminal. A worktree with a
      file in no commit, or whose head is not the commit merged, is
      left and named. Where the product goes live at the merge, it
      waits for the smoke test. It touches nothing in the owner's
      accounts.
    - **The startup report says when.** A slice that is built and whose
      build's worktree still stands gets a line with the command, to
      be run unasked. The owner's yes at `begin` now names this too.
    The records are kept in the data folder and not committed to the
    project: they hold pictures and tool reports of many megabytes.
    Not done: the remote branch is left to the code host;
    on Windows the processes left running are not looked for, and it
    says so.
167. **A closed build keeps what an audit reads, and no more
    (2026-12-30, 0.2.4).** The first six real closes kept 0.3 to 1.5 GB
    a slice: nearly all of it each reader's clean copy of the project,
    with its installed packages, and the pictures a reader took while
    working. `close` now leaves out a reader's clean copy (it is the
    merged commit, which git holds) and, of what a reader made while
    working, keeps only the files its findings name. Everything else
    of the records is kept as before: the notes, the gates, the
    mutation as measured, the screens, the pull request's text, each
    reader's findings and session record. Records kept by 0.2.3 are
    not trimmed by this.
168. **The owner's yes stands for a project's builds, the plan's pull
    request merges itself, and planning ends on the line that begins
    the build (2026-12-30, 0.2.4; the owner's decisions).** From the
    learning log and the sessions of eleven real builds in four
    projects: between the yes at `begin` and the pull request the
    builder asked nothing but what is the owner's accounts, whether or
    not the owner had added "do not stop unless truly stuck", which
    they did in six. What interrupted was the yes itself at every
    build, the wait for "merge" on the plan, and the start of the next
    session.
    - **A standing yes.** `begin --yes` keeps the yes for the project
      with what it named (the install command, the readers). For a
      slice never begun, `begin` then makes the worktree without
      asking, unless the build names something else. A slice begun
      before is begun again only on a yes given now.
    - **The plan's pull request is merged by its own command** once
      the code host's checks on it have passed, never over a failed
      one, and this copy is brought to the default branch. The owner
      gave up the reading of the plan before the merge as a
      checkpoint: what the stages ask them is their say. The plan
      skill's sentences on merging are changed to match.
    - **The line to paste.** Merged, the command prints the line that
      begins the build in a session of its own, with the owner's yes
      in the words they have used, and the planning session ends on
      it.
    Not done here: what follows the build's pull request (links given
    unasked, browser steps offered, no needless asking), issues 89 and
    90. Not counted: the harness's own permission prompts, which the
    log does not record.
169. **The addresses the owner opens are printed by the build, and a
    browser step is offered before it is handed over.** (2026-12-30,
    release 0.2.5; issues 88, 89, 90.) In eleven real builds the owner
    asked five times for an address to open, and again for one a phone
    opens, and five times had to say a browser tool could be used.
    - **`links`.** A new command, and the end of `deliver`: the pull
      request, the product where the ground file records it put up,
      and every port a process of the worktree listens on, as
      `localhost` and as this machine's address on its network. A
      server that answers this machine only is said so, with the
      address it will have. The slice's first page is the builder's to
      add: the stack names no start command and no route.
    - **The browser.** The same lines say that what is left for the
      owner to do in a browser is offered first, in one line naming
      the account, where the session has a browser tool. It is a line
      the script prints: the build skill's text is not changed.
    Not done: links to the approved screens during planning; Windows,
    where what listens is not looked for and the lines say so.
170. **The screens are looked at in each engine the stack names, and a
    fault in how something is drawn is held by a test that measures
    the drawing.** (2026-12-30, release 0.2.6; issue 92.) An audit of a
    product of six slices found a line still drawn through marked text
    in one engine and not the other, after two mends: every picture had
    been of the other engine, and the tests read the markup and the
    typeface's figures.
    - **The engines** are those the stack's `- browser:` command
      installs, in its order; real stacks already name two. `screens`
      asks each state once more in each further engine
      (`STATE-ENGINE.png`), draws the approved page in that engine
      beside it, and says the engine of each picture. `ready` says no
      where a state has no picture in one of them.
    - **The looking reader** is told the engines in the place the
      script fills, and to say which engine showed a finding. Its text
      is not changed.
    - **A printed line**, where the looking reader showed anything:
      such a finding is mended with a test on the boxes or the pixels
      of the two things that must not meet, in each engine, over every
      page of the kind. The owner chose a printed line over a change
      to an approved text.
    Not done: the twice-size picture in the further engines; whether
    the stack stage should name a second engine by itself where the
    product is used on a phone.
171. **A check's time follows what the build changed; what a script
    could not do for a real product, it can; closing ends with the next
    plan's first line.** (2026-12-31, release 0.2.7; issues 112, 105,
    103, 106, 104, 109.) The owner found the build's checks slow.
    Measured from 26 real builds: the readers took as long as ever (16
    to 40 minutes a read); the mutation run grew with the project, from
    11 minutes to about two hours a run, two to four runs a build.
    - **Mutation.** Where the tool can take an earlier run's results
      (StrykerJS, `--incremental`), `mutation` hands it the newest ones
      this project's builds hold (this build's own, else those kept
      when an earlier slice was closed) and keeps the new ones with the
      records. Only the breaks whose code or tests changed are run
      again; the report is still of the whole project. A command that
      says its own way, and another tool, run as written.
    - **Smoke.** `smoke SLICE ADDRESS [NAME=ADDRESS ...]` takes the
      address with the command, keeps it on the machine for the project
      and writes it in no file of it: for a host that names what it
      makes itself, an address the owner wants out of the repository,
      and a test that needs two. A run after the build's pull request
      merged counts as after the merge, whatever the ground file holds,
      so `close` no longer waits for ever.
    - **The pages shown to the owner** have a server and a port for
      each project; a link is said only once it opens; `stop` stops the
      project the shell is in. Where the machine is on a network the
      links open on a phone there too, unasked (issue 90, the planning
      side): the owner still had to ask for them. They are served under
      a path no one can guess; `--here` keeps them to the machine.
    - **The gate check** plants in the folder most of the product is
      in, names its test as the tests the tool runs are named, and lays
      the code no test runs in files of twenty functions, each loaded
      by a test of ten asserts: in three real projects it had planted
      up to 21,000 lines at the end of one file, and no gate was proved.
    - **The ground file** keeps what was written in it by hand, under a
      heading of its own, and is not written where nothing changes.
    - **Closing.** A second `close` goes on from the first. Its last
      line is the one the owner pastes to plan the next slice: the
      build's own follow-ups and the other open issues by number, what
      was not built, and that each is placed (the next slice, a later
      one, apart) before the slice is chosen.
    Not done: a tool other than StrykerJS still measures the whole
    project; `ground` still reads the plan as merged, not as changed on
    the build's branch; the gate check is not yet seen to prove each
    gate on the three projects, only to plant what their linters'
    limits allow.
172. **Each rule of the core is worked a second time; mutation runs
    take turns on a machine.** (2027-01-02, release 0.2.8; issue 117.)
    Two products were graded by the final audit's method (29 and 31
    December 2026): 64 bugs found after delivery, 55 traced to the
    plan. Sorted by hand, 19 were edges, tooling or documents rightly
    left, 25 were drawn into the approved screens or the design
    system, and 11 were of the core. In the larger product six of the
    core's eight, all three grave ones among them, were one thing: a
    rule worked once, from nothing, that met the same thing a second
    time (joined again, changed outside since, made outside and not
    kept, the reply lost).
    - **`Again:`** is a line of each rule's block, beside `Worked:`.
      `draw` refuses a rule without it and names the cases; `Again:
      once only: <why>` where nothing reaches the rule twice. The
      drawing gives it to the builder with the rule. The core's text
      gains the line in the block and one bullet of four lines; the
      cases are in what the script prints.
    - **Mutation runs take turns.** The owner: several projects
      measured at once and all of them stalled, each tool taking every
      processor. A run takes a ticket in a folder of the machine, waits
      while an older run is going, says so once, and starts by itself;
      the ticket of a run that is gone holds nobody up. The wait is
      not counted in the run's time.
    Not done: the readers' side (issue 116: a reader who tries a rule
    again); the screens' share (issues 118 to 120); no paid run of the
    core's text, which has no cases of its own: the next real plan is
    its trial.
173. **What the approved pages carried into every build is measured
    before they are approved.** (2027-01-02, release 0.2.9; issues
    118, 119, 120, 116, 93.) Of the 55 bugs the two graded products
    trace to the plan, 25 were drawn into the approved screens or the
    design system: the build matched its page, so no later check
    could object.
    - **Enlarged** (118). `screens.py draw` opens each page a second
      time with the browser's own text set twice as large and refuses
      what then falls off the screen, a field that cuts its value, and
      text that stays the size it was (sizes in px).
    - **Told apart** (119). The page of the design system the owner
      approves shows a button at work beside one that works; on any
      page a button at work drawn exactly as one that works is
      refused, and so is a button that is a mark with no word.
    - **The phone's engine** (120). Where the slice has a screen the
      stack's `- browser:` line installs WebKit too, or `## Not
      picked` says why nobody opens the product on an iPhone or in
      Safari.
    - **The cold reader** (116) is told, in the place the script
      fills, to make the outside system answer a second time with
      something other than the first and to join again what was
      ended. Its text is not changed.
    - **Twice the text size** (93). `screens` in the build says that
      its picture at twice the size is 200% zoom, and how a journey
      holds the browser's own text doubled.
    No approved text is changed. The playhouse's kept plan is changed
    with it (sizes in rem, a button at work on the system's page) and
    drawn again from the screens on.
    A project planned before this meets the new refusals at its next
    slice's screens: its design system's page needs a button at work,
    shown to the owner once, and its `- browser:` line the second
    engine.
    Not done: a button that removes told from one that adds (no mark
    says which is which); a way on where a page can only wait or
    retry (issue 94); whether the blink setting holds in Playwright's
    own Chromium was not tried, only in Chrome.
174. **A state of the slice's screens is held by a test that reads its
    words.** (2027-01-02, release 0.2.10; issue 114.) An audit found a
    message of an earlier slice's page no longer reached after a later
    slice rewrote the page, with every check passing.
    - **Tried first and dropped:** naming each sentence of an earlier
      slice's screens that leaves the code during a build. On the real
      commit it named 45, every one a wording the later plan changed
      on purpose, and not the lost one, whose words were still in the
      code with the way to them broken.
    - **What the real product showed:** no test read the lost words.
      Of about 190 sentences its screens say that the code holds, 105
      are read by no test.
    - **`holds`** lists each state of the slice's screens with the
      test files that hold the fixed words of what it says (the
      examples left out). A state none reads holds `ready` until a
      test does or a `chose` note says what holds it. The line says
      the test makes the state's own cause happen and writes the words
      as the screen says them.
    Not done: the states of slices already built; the script sees the
    words in a test, not that the test reaches them by the cause.
