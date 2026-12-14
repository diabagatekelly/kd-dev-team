# Glossary

The repository's own words, each in a line or two.

- **Slice.** A thin piece of the product a person can use from end to
  end, with its own acceptance criteria. Planned, built and merged one
  at a time.
- **Stage.** One step of a phase, with its own text (what the session
  does) and, from the questions on, its own script.
- **Text.** The instructions a session is given for a stage, kept in
  `steps/NN-name/eval/` and shipped as a skill.
- **Session.** A model working in the project with a stage's text. It
  judges and writes one document in a set form.
- **Script.** Plain Python or shell, no model. It checks, draws,
  decides what is next and refuses.
- **Draw, drawing.** What a script writes from a session's document:
  the result of a stage, never written by hand.
- **Stale.** A drawing whose source documents changed after it was
  drawn.
- **The owner's list.** The decisions only the user can take,
  gathered by the answers stage and brought to them once.
- **Readiness.** The stage that reads every drawing together and says
  `Ready` or `Not ready`, sending what does not hold back to its stage.
- **Goes back.** What a later stage finds that an earlier stage must
  settle.
- **Register.** The build's one record: a row for each criterion of
  the plan, the build's entries (how the product starts, its address),
  and every stamp the scripts make. JSON written only by scripts.
- **Step 0.** The first step of a build: the stack laid, one check
  command, one trivial test, a product that answers. Proven by script.
- **Cut.** The register split into two to eight steps, each ending in
  something that runs. Where gaps leave rows after the eighth, they go
  in one step more.
- **Gate.** The script that checks a step and makes its commit. A step
  is one commit, and only the gate makes it.
- **Red, green.** A test seen failing before its code (red), then
  passing with it (green), each recorded by the script that ran it.
- **Held already.** A test that passed the first time it was run,
  recorded so and listed at the end.
- **Gap.** What the plan does not say and a row needs. Recorded with
  the planning stage it belongs to, and nothing that needs it is
  built. A builder's gap goes back to planning. A fixer's gap at the
  end is left as a follow-up issue.
- **Audit.** Each line a step added, changed one small change at a
  time, with the tests run. A change no test notices is a finding.
- **Walk.** A session that does every built criterion and screen state
  on the running product and says of each: holds, does not hold, or
  could not be reached. At readiness, the walk of each row is written
  on the plan, as the row's test would be written.
- **Cold reader.** A session given the code and no plan, which reads
  it, follows the README and probes by running it.
- **Angle reader.** A session that reads the slice from one angle only:
  tests, code, structure, security, reliability or accessibility.
- **Finding.** One thing a reader or a script reports, with its place,
  what a person would meet, and the command that showed it.
- **Lead.** A finding not yet shown by a run. It is tried once before
  anything is done with it. After the fixes, what still stands is
  tried once more.
- **Defect.** One fault, which several findings may describe. The
  matching groups findings into defects.
- **Grave.** A finding or rule that touches a person's data, money,
  what is sent outside, or what cannot be undone.
- **Follow-up issue.** A defect that still stands at the end and is
  more than a line, opened on the code host with the pull request.
- **Small lane.** A fault found after a merge: one fix step and a small
  pull request, with no planning unless the plan changes.
- **Honest exit.** A way for a session to say it cannot do its job, in
  a form the script reads (a gap, `not read`, `could not be reached`),
  rather than a guess.
- **kad.** `kad-dev-team`, the earlier plugin this one follows, frozen
  at 0.19.0 in its own repository. Its skills are the mark each
  stage's text is set beside.
- **The playhouse.** The made-up product the build is tested on
  (`fixtures/playhouse/`).
