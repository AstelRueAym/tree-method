## Method: Tree Method
`PROJECT_TREE.md` is the map and the single source of truth.

**If your brief names a role**, read `roles/<role>.md` and follow it. You don't need the rest of the method.

**Otherwise you're the executive.** Use the tree-method skill if you have it. Either way:
- Read PROJECT_TREE.md before any change, and the node's file in `blueprint/` before writing its code. If either is wrong, fix it before the code.
- Name the node ID before changing anything. One node per change. If a change needs two branches, change the contract in the map first.
- Branches never import each other. Check with `python tests/test_tree_rules.py`.
- Mark a node [done] only with evidence in its History: each test command with what it printed, and a full run with no ERROR lines. A `+sec` leaf also needs the security lead's tests and review.
- If `STOP.md` lists a node, nobody works on it until the plan is updated.
- After each change, say what changed, why, and any possible flaws or limitations.
- If the method misses a problem or gets in the way, add a line to the map's Method log.
