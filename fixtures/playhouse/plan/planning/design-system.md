# Design system
Platform: a browser, on a desk in the office and on a subscriber's phone
Direction: a box office ledger: quiet, exact, nothing decorative; the state of the money is the loudest thing on a page
Not: playful or theatrical; nothing moves that does not have to
Approved: the ledger direction (the user, 2026-03-02: "the plain one, like a ledger")

## Tokens
| Token | Value | For |
|---|---|---|
| colour-ink | #1a1a1a | text |
| colour-paper | #ffffff | the page |
| colour-rule | #595959 | lines, and text that matters less |
| colour-danger | #b00020 | a failure, a refusal |
| colour-ok | #1b5e20 | something done |
| type-body | 16px/1.5 system-ui | text |
| type-head | 24px/1.25 system-ui, 600 | the first heading |
| space-1 | 8px | between related things |
| space-2 | 16px | between groups |
| radius-1 | 4px | buttons and fields |

## Pairs
| Text | On | Use |
|---|---|---|
| colour-ink | colour-paper | body |
| colour-rule | colour-paper | body |
| colour-danger | colour-paper | body |
| colour-ok | colour-paper | body |
| colour-paper | colour-ink | body |

## Patterns
- button: paper on ink, radius-1, space-1 inside, 44px high or more; focus: a 2px ink outline set off by 2px; unavailable: aria-disabled, with the reason in words beside it
- field: its label above it in words; an error below it in danger, said aloud
- message: a region that is announced, directly above what it speaks of; danger for a failure, ok for something done
- table: a rule under each row; too wide, it scrolls inside its own box and no amount is cut

## None, deliberately
- shadow: nothing floats above the page
- motion: nothing moves

## Considered
- a warmer, theatrical direction in the playhouse's red: it made a declined card look like decoration.
