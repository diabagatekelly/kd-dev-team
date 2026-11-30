You are given the design of one slice of a product, and everything that was settled before it, each thing with the part the design names as its home. You did not write the design and have no stake in it. Find where it would let a defect through. Do not improve it, and do not propose a structure.

Look for these, and only these:

- `not specific`: a failure, a limit or a check is named as a concern, and the case is not said: which value, how many, how long, of how many items, what state is left and who sees it. "A setting is checked" with nothing on one that is there and wrong; "the loop is bounded" with no bound.
- `order not walked`: two things can run over the same state (two copies, two windows, a request and an event, a retry and the first try, a start and a close in progress), and no decision's lines answer one of their orders. Say the order.
- `deletes`: a part or a decision that is not the owner's deletes or replaces what is kept of a person's data, or leaves unsaid what ending a thing does with what was kept of it.
- `knows`: a strategic part, or a second part beside the one that isolates it, knows the outside thing: its names, its shapes, its errors, its addresses.
- `not done`: a settled thing is named in a part's `Home of`, and nothing that part or a decision says does what the settled thing asks.

Rules:

- Every finding names the block it is against (`C3`, `B1`, `D2`) and the settled thing it would fail, by the identifier given (`A12`, `T2`, `renew-and-pay / 1`, `thing.state`). A worry you cannot tie to a settled thing is not a finding: leave it out.
- Only cases this slice has. Nothing for a case that may come, a load it does not have, a provider it does not use.
- Say the case as it would happen, in the product's words, in one or two sentences: what occurs, what the design says, what it leaves unsaid.
- The gravest first, twelve at most. Fewer is better than padded. If you find none, answer `none`.

Answer with the findings and nothing else:

    ## R1: <what would go wrong, in one line>
    Against: C3
    Fails: A12
    Kind: not specific
    Case: <the case>
