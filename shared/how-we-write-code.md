# How we write code

This page is given to every session that writes or changes code: the
builder, a helper on one track, whoever mends a finding, whoever answers
a reviewer's comment. A reader judges code against it. It holds for the
smallest fix as much as for a whole slice.

## Build what the plan asks, and no more

Before writing anything (code, a test, a helper, a fix), ask whether it
needs to exist. An option nobody passes, a setting nothing changes, a
check for a state no caller can reach, a wrapper that only hands its
arguments on: none of these is asked for, and each is something the next
person must read, test and keep working.

Then take the first of these that does the whole job:

1. what this project already has, used the way the code around it uses it;
2. the language's own library, or the platform;
3. a dependency already installed;
4. new code.

A new dependency the product runs on is a decision of the plan's, not of
a session's. Never add one for a few lines. A tool that only checks the
code and never ships in the product (a mutation tool, a linter's
plug-in) is yours to add where the plan's stack names none: the
established one for the language, noted with its reason.

This never cuts three things: checking input where it enters the product,
handling a failure that would lose or corrupt data, and what the plan
asks for on security and accessibility.

## Code the next person can change

- **Names say what a thing is or does.** A function is a verb phrase, a
  thing a noun phrase, a yes-or-no value a question (`isExpired`). No
  abbreviations a newcomer must decode.
- **A function is small enough to hold in your head** and stays at one
  level of detail: it either decides or does the detailed work, not both.
- **A business rule does not know how it is stored, shown or sent.** The
  test: if the database, the framework or the outside service changed,
  would this code change? If it should not, it imports none of them. What
  it needs from them is an interface it owns; the store, the framework
  and the provider implement that interface, and are joined to it in one
  place where the product is wired together.
- **Only plain data crosses from one part to another.** A library's
  object, a store's row or a request stops at the edge and is translated
  there.
- **A library that would be hard to leave sits behind one adapter**: a
  store, a client of an outside service, a cloud provider's kit, sign-in.
  A small utility is used directly.
- **Parts are named for what they do for the business**, not for a
  technical role. Where no business name fits, that is a sign the code
  has no clear reason to exist yet, not a naming problem.
- **An abstraction is earned.** An interface with one use and nothing
  outside behind it came too early. Two things doing one job under
  different names, chosen by a chain of conditions, is a boundary
  missing. An interface over a real outside system earns its place with
  one use.
- **Duplication is removed when the same knowledge is written twice** (a
  rule, a sum, the words for a state), so that a fix to one would miss
  the other. Two pieces that only look alike today are left alone. Never
  build a shared helper on a guess about what its callers have in common.
- **A comment says only what the code cannot**: a constraint from
  elsewhere, a workaround for a named fault, an invariant a later edit
  could break, an obvious way turned down. Never what the next line says,
  and never a pointer to a planning document.

## Changing code that is already there

Read it first and build the way it is built. A small tidy of what you are
touching anyway is welcome. A problem in code you are not touching is a
line in your notes, not a change, unless the work cannot be done without
it.

## When a check says no

The project's check command runs every quality gate. A red check is never
passed by changing the gate: not by raising a limit, editing a tool's
settings or an ignore list, or marking a line to be skipped. Mend the
code.

| Gate | What to do |
|---|---|
| A function too complex | Split it by what each piece is for, and name the pieces. Turn a chain of conditions into a table. Return early. Do not cut it at arbitrary lines to get under the number: that passes the tool and makes the code worse. |
| Duplicated code | Remove it where it is the same knowledge; leave what only looks alike, and say so. |
| A dependency pointing the wrong way | Move the interface to the business side, or put the library behind its adapter. Never add an allowance. |
| Unused code or dependency | Delete it. |
| Types, lint | Mend the code. No warning is left standing. |
| A line no test runs, or a change no test notices | Write the missing test, or delete code nothing needs. |

Where the logic truly cannot be made simpler (a parser, a table of
states), one limit may be left unmet. Say which, and why, in your notes;
a reader will judge whether the reason is true.
