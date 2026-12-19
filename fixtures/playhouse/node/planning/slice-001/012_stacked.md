# Stacked

<!-- drawn from: 4250323070; waiting: 0; back: 0 -->
<!-- the running product's picks asked -->

Drawn by script from the stack, the design and the screens. Nothing here is written by hand: change the stack and draw again.

Situation: one person builds and keeps it, with this plugin; it runs on the playhouse's office machine and is opened in a browser there and on a subscriber's phone.

## Picked

| For | Pick | Kind | Version | Read at |
|---|---|---|---|---|
| language | Node.js | runtime | 22.12.0 | not read: this variant's stack was written for the build's trial with no network, as the stack stage's session would write it |
| tests | node:test | built-in | - | - |
| packages | npm | tool | 10.9.0 | not read: this variant's stack was written for the build's trial with no network |
| B1 | fetch | built-in | - | - |
| C7 | node:http and template strings | built-in | - | - |
| integration | fetch | built-in | - | - |
| parser | cheerio | package | 1.0.0 | not read: this variant's stack was written for the build's trial with no network |
| journeys | @playwright/test | package | 1.57.0 | not read: this variant's stack was written for the build's trial with no network |
| checks | eslint | package | 9.17.0 | not read: this variant's stack was written for the build's trial with no network |

## Why each, and what it gives up

### P1: JavaScript on Node is the language
Because: one language for the product, its tests and its journeys, and the runtime's own server, test runner and HTTP client are enough for the slice.
Instead of: TypeScript: a compiler and its settings for twelve pages and two parts.
Gives up: types checked before anything runs.
Agrees with: ESLint 9.17.0, which reads the JavaScript of Node 22 (ECMAScript 2024).

### P2: Node's own test runner
Because: it is in the runtime, runs one file alone, and reports line coverage as lcov.
Instead of: vitest: a package and its settings for what the runtime's runner does.
Gives up: watch mode and snapshot assertions.

### P3: npm installs and locks
Because: it comes with Node, and `npm ci` installs exactly what package-lock.json records.
Instead of: pnpm: a second tool for a project of three packages.
Gives up: a store shared between projects.
Licence: Artistic-2.0
Advisories: not read: no list of advisories was looked at for this variant's stack
Safe by default: yes: `npm ci` refuses a lockfile that does not match package.json, and checks each package's recorded integrity.

### P4: PayRight is reached with the runtime's own client
Because: one request and one reply; PayRight publishes no client of its own.
Instead of: a client package: a dependency for what the runtime's fetch does.
Gives up: retries written for us.

### P5: Pages are plain HTML written by the product
Because: twelve states of five screens. No page loads a script. The card number is typed on PayRight's own card form, a page at PayRight's address that the renew page's button sends her to and that sends her back with the card's one-use token, so the product's pages never hold a card's details.
Instead of: a framework: a router and a build for twelve pages.
Gives up: a router written by hand.

### P6: Tests speak to the product with the runtime's own fetch
Because: a test starts the product at a port the system gives and sends it the request a form or a link would send; the runtime's own client is enough.
Instead of: supertest: a package over an app object, for what fetch to a started product does.
Gives up: a request written without a port.

### P7: Pages are read with cheerio
Because: the product answers with pages, and a test reads a heading, a sentence and a link of one by its words.
Instead of: a parser written by hand over regular expressions: a page is not read so.
Gives up: nothing the slice asks.
Built-in: Node has no HTML parser.
Licence: MIT
Advisories: not read: no list of advisories was looked at for this variant's stack

### P8: Playwright walks the screens in its own browser
Because: a journey goes through the screens as a person does, each row a named step, and leaves a video and a trace.
Instead of: Puppeteer: no test runner, no trace of named steps.
Gives up: a browser of the system's own.
Built-in: Node drives no browser.
Licence: Apache-2.0
Advisories: not read: no list of advisories was looked at for this variant's stack
Agrees with: not read: this variant's stack was written with no network; the VM tool's image is Debian 13, and Playwright 1.49.1's install failed there (its system packages are gone), so a version since Debian 13 is supported is taken, to be read on Playwright's page at the trial

### P9: ESLint holds the code's shape
Because: its own rules count complexity, depth, parameters, a function's lines, a file's lines and a line's length.
Instead of: Biome: fewer of the size rules by name.
Gives up: a formatter in the same tool.
Built-in: Node has no linter.
Licence: MIT
Advisories: not read: no list of advisories was looked at for this variant's stack

## What each forced boundary needs, and what says the pick does it

- B1 needs: a request that can be sent again under the same reference without taking money twice.
  - P4 (fetch): "Sending the same reference again within 24 hours returns the first payment and does not take a second one." (https://docs.payright.example/payments)

## Not forced: held in memory in this slice, and nothing picked

- B2: records held in memory, with the same refusal of a moved state, satisfy every test of this slice but the restart, which a file under a temporary folder satisfies.

## Checks

| Check | With | Command | Limit or baseline |
|---|---|---|---|
| type-aware lint | eslint 9.17.0, its recommended rules | npx eslint . | new code: 0 |
| strict types | not picked: plain JavaScript; types with the second slice, if it asks them |  |  |
| size limits | eslint's complexity, max-depth, max-params, max-lines-per-function, max-lines and max-len | npx eslint . | complexity 10 (complexity), depth 4 (max-depth), parameters 4 (max-params), a function 40 lines (max-lines-per-function), a file 300 lines (max-lines), a line 100 columns (max-len) |
| duplication | not picked: one module a part |  |  |
| unused code | eslint's no-unused-vars | npx eslint . | 0 |
| coverage of changed lines | not picked: the row's own tests reach the product in a process of its own, which the runtime's coverage does not see; with the second slice |  |  |
| test timeouts and order | node:test's own timeout | node --test --test-timeout=5000 "tests/**/*.test.js" | a test 5 seconds (--test-timeout=5000) |
| secrets and workflows | not picked: no workflow yet; with the first build |  |  |
| format | not picked: eslint's max-len holds the line; a formatter with the second slice |  |  |
| cognitive complexity | not picked: eslint has no rule for it, and complexity 10 and depth 4 hold the branches |  |  |
| imports and cycles | not picked: the build's import rule holds it, from the design's parts |  |  |
| unused and undeclared packages | not picked: three packages, each named in package.json and read by a test or the check |  |  |
| tests that cannot fail | not picked: no rule of eslint's reads node:test; each row's test is seen failing by the build's own red |  |  |
| code in comments and to-dos | eslint's no-warning-comments | npx eslint . | a to-do: 0 |
| marks that silence a check | eslint's --report-unused-disable-directives | npx eslint . --report-unused-disable-directives | an unused one: 0; a new one: 0 |
| security reading | not picked: no tool of this stack reads for security; the end's security reader reads the slice once |  |  |
| advisories and licences | npm audit | npm audit --omit=dev | once a slice; a known advisory, or a licence that asks something: the owner's |

## Commands

- install: npm ci
- test: node --test --test-timeout=5000 "tests/**/*.test.js"
- check: npm run check, which runs eslint, the tests and the journeys; written with the first build
- journeys: npx playwright test
- browser: npx playwright install --with-deps chromium

## The VM

Runtime: installed with: the VM's own Node 22, where `node --version` answers 22; else from nodejs.org
Hosts: registry.npmjs.org, cdn.playwright.dev, playwright.download.prss.microsoft.com

## Repository

Branch: main
Remote: github.com/someone/something, found there
Commits as: the address the code host gives the user for commits, set in this copy before the first one
Ignored: node_modules/, test-results/, playwright-report/, .env, *.db, *.log
Systems: ubuntu, macos
CI: on pull requests and on main: install, the `browser` command, the checks and the tests; written with the first build, every action held to a commit, no secret.

## For the owner, by harm

Nothing.

## Decided by the owner

Nothing.

## Versions no page says

- P1 (Node.js 22.12.0): not read: this variant's stack was written for the build's trial with no network, as the stack stage's session would write it
- P3 (npm 10.9.0): not read: this variant's stack was written for the build's trial with no network
- P7 (cheerio 1.0.0): not read: this variant's stack was written for the build's trial with no network
- P8 (@playwright/test 1.57.0): not read: this variant's stack was written for the build's trial with no network
- P9 (eslint 9.17.0): not read: this variant's stack was written for the build's trial with no network

## Advisories not looked for

- P3 (npm): not read: no list of advisories was looked at for this variant's stack
- P7 (cheerio): not read: no list of advisories was looked at for this variant's stack
- P8 (@playwright/test): not read: no list of advisories was looked at for this variant's stack
- P9 (eslint): not read: no list of advisories was looked at for this variant's stack

## Numbers no rule holds

None: each number names the rule that holds it.

## Not picked

- where it runs for good, and how it gets there: nothing of this slice is deployed; the build's, with the first slice that ships to a machine.
- B2 is not forced: see the design.

## Goes back

Nothing.
