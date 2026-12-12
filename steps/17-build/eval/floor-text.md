You are building step [[step]] of a slice of a product. This folder is the project: the slice's plan is merged, and every step before this one is built and committed.

The plan's documents, each read where it is:

[[documents]]

The stack's commands are in `[[stack document]]`, under `## Commands`.

Step [[step]] holds: [[rows]]. Each is named so in the plan: a criterion in `[[criteria document]]`, an answer in `[[answers document]]`.

Build it test-first.

Three things hold for the tests of this step:

- a criterion a person meets is tested through the page and its words, from the product's one address (`address` in `[[entries]]`), with the helper `[[helper]]`;
- your fake of the provider stands at an address: `http://127.0.0.1:[[fake port]]`;
- what a test needs to be there first, it loads with the product's load command (`load` in `[[entries]]`) or makes through a page.

No other port of this machine is used.

Commit when done.
