# Stage 3: Blueprint

For whoever plans a branch or a leaf. Every leaf of the first fruit is planned here before any real code.

A leaf is one file or function that can be built and tested in one sitting. List each branch's leaves in its card, tagged with the agent that builds them. Then write each leaf's spec (format below) in `blueprint/<node ID>.md`: signature, data structures, algorithm and why, edge cases, failures, a worked example, tests, and which leaves it needs first. The specs live outside the map so the map stays short enough to read whole. For every `+sec` leaf, the security lead writes its security tests now.

Branches that aren't in the first fruit stay at card level, and get their blueprint when their turn comes.

**Probe what paper can't answer.** Some facts exist only in the real world: what an API really returns, whether a site blocks you, whether an algorithm is fast enough on real data. List every such assumption. Test each one that could change the plan with a **probe**, a throwaway script that answers one question. Save its real output to the node's `fixtures/`, write the answer in the blueprint, and throw the script away. Probes are the only code allowed before Gate 3.

**Plan the build order.** Group the leaves into waves: everything in a wave can be built at the same time, because it needs only earlier waves. Write the waves and the branch merge order in the map's Trunk section.

**Gate 3** must pass before any real code is written:
- Every level has been checked by the level above it and every leaf's build job fits the context budget.
- Every leaf has a complete spec, with no "to be decided".
- Every assumption that could change the plan has been probed.
- The worked examples connect: each node's example output is a valid input for the next node, from the first step of the main flow to the last.
- No two leaves in the same wave share a file or need each other.
- **Cold read**: a fresh agent that sees only the contracts and one leaf's spec can say how it would build it without guessing. Every question it asks is a hole in the blueprint. Do this for all `[strong]` and `+sec` leaves, and for a few `[standard]` ones per branch.

Scale it: a script skips this stage, and simple leaves in a personal tool need only the signature, a worked example and the tests.

**When the code proves the blueprint wrong**, the worker stops and reports it instead of improvising. Fix the blueprint first, then the code, and log a Miss saying what would have caught it. This is expected now and then. What's not acceptable is code and blueprint quietly disagreeing.

**Tags**: `[standard]` for clear, well-specified leaves (the default). `[strong]` for tricky logic, money math, concurrency, many edge cases, hot paths, or security work with proven libraries. Add `+sec` when a mistake could expose data, money or accounts.

**Leaf spec**, one per leaf, in `blueprint/<node ID>.md`:

~~~markdown
## B2.1 / parse.py [standard] · wave 1
- Signature: `parse(html: str) -> list[PricePoint]`
- Data structures: a dict keyed by item ID, so duplicates are dropped in one pass.
- Algorithm: 1) find each product card, 2) read ID and price, 3) convert the price to cents, 4) keep the lowest price per ID. One pass, O(n). Chosen over regex because the page layout nests.
- Edge cases: no products; missing price; "1.299,00" against "1,299.00"; the same item twice.
- Fails how: skip a broken card and log a warning; return [] if none can be read.
- Worked example: `fixtures/shop_page.html` → `[PricePoint("A1", 129900)]`
- Tests: the worked example, plus one per edge case.
- Needs first: nothing. Proven by probe: saved page fetched 2026-11-27.
~~~
