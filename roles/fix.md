# Fix: zoom in, zoom out

For whoever is fixing something. In company mode, stay in your own part: the executive finds the branch, the manager finds the leaf, a worker fixes it. Only the executive changes a contract, and only the node's manager edits its card.

## Zoom in: something broke

1. **Name the symptom** in one line, and say where it showed up.
2. **Find the starting node**: the coordinate in the log line, or the surface that showed the problem. Mark the node [broken]. The coordinate says where it failed, not always where the cause is, so still do step 3.
3. **Check its contract with real data.** Capture the input the node actually got, and save it to the node's `fixtures/`.
   - **Bad input**: the bug is upstream. Move to the node that produced that input and repeat. On a long flow, check the middle step first, so each check halves the search.
   - **Good input, bad output**: the bug is inside this node. If the node has children, repeat one level down. If it has none, the bug is in one of its leaves.
   - **Input and output both match the contract, but the result is still wrong**: the contract itself is wrong. That's a map problem, so zoom out to the parent.
4. **Pin it** with a test at that node that fails on the saved input.
5. **Fix only that node.** Siblings, parents and contracts stay as they are. If the fix needs a contract change, stop:
   - update the contract in the map at the parent level
   - list every node that uses it
   - change each of those nodes as a separate step
6. **Verify** with the node's tests, the tree guard, and one full run whose log shows no ERROR lines.
7. **Record it**: add a History line, `date: symptom → cause → fix`, with the evidence from step 6. Then set the status back to [done].
8. **Report** the node, what changed, why, and any possible flaws or limitations.
9. **Check the method**: should the method have caught this sooner? If so, log a Miss in the map's Method log, or put it in your report.

## Zoom out: lost in details

1. Give the breadcrumb, e.g. `ROOT › B2 Price › B2.1 Shop prices › parse.py`.
2. Read the Job line of each node on the breadcrumb, from the bottom up. If the current detail doesn't serve them, park it.
3. Show the zoomed-out view with current statuses, update the `Now:` line and name the next step.
