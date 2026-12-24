# Company mode: many agents in parallel

For the executive. Managers and workers get only their extract in `roles/`.

The agents are arranged like the tree. Details stay at the bottom, and only short reports travel up, so no agent's context fills with work that isn't its own.

| Role | Owns | Reads | Never does |
|---|---|---|---|
| **Executive** (the orchestrator, one per project) | The map, the trunk, the wiring, the merges | Manager reports, the zoomed-out view | Read leaf code, except when zooming in |
| **Manager** (strong tier, one per branch) | One branch: its card, leaves, tests and git branch | Its card, the contracts, its workers' reports and code changes | Touch another branch, the trunk or the wiring |
| **Worker** (the tier in the leaf's tag) | One leaf and its test | Its leaf's spec in the blueprint, the contracts it uses | Edit any other file, the map included |

The security lead stays outside this chain and reports to the executive.

**When to use it.** All of these must be true:
- Gate 3 has passed, the trunk is built and the walking skeleton runs.
- The riskiest branch has been proven.
- At least two branches are ready to build and don't wait on each other.

A branch with fewer than 3 leaves doesn't need a manager: the executive hands its leaves to workers directly. Start with 2 managers, and add more only when merges go smoothly.

**Two model families (e.g. Claude and Codex).** One family's main session is the executive. Every branch belongs to one family, written in the map's `Crew:` line, and that family supplies its manager and workers. Two families never work in the same branch at once. They can review each other's finished branches.

**Rules that prevent conflicts:**
1. **One owner per file.** Each manager works in its own git worktree on its own git branch, named after the node (`b2-price`). Its workers share that worktree, one file set each. Leaves that depend on each other are built in order, not in parallel.
2. **The trunk is frozen** while managers work. A manager that needs a contract change stops and asks the executive. The executive pauses every branch that uses the contract, changes the map and `trunk/contracts.py` on the main branch, and has each manager pull the change before continuing.
3. **One writer per part of the map.** A manager edits only its own branch's cards. The executive alone edits the header, the zoomed-out view, Trunk, Bark, Parked, Decisions and the Method log.
4. **Messages go up or down, never sideways.** Managers don't negotiate with each other. The executive settles it in the contract.
5. **Workers don't commit.** The manager checks the work, then commits. If a manager's sandbox can't commit, the executive does it after the scope check.

**Seeing down, reporting up:**
- **Visibility goes down.** Each level can read a summary of the level directly below it at any time. A worker's report is its summary. A manager keeps `status/<node ID>.md` in its worktree (git-ignored, at most 15 lines, in the report format below), and rewrites it after each wave and whenever it's blocked. The executive reads these after each wave, before each merge and when an alert arrives, not constantly.
- **The user can watch.** The tree page (`book/build.md`) shows the map in colours and every agent at work with its task.
- **Decisions go down.** Based on what it sees, a manager may reorder, split or reassign its own leaves, and the executive may reorder waves, split branches or change a contract. The change goes into the blueprint or the map first, then to every node it affects.
- **Facts go up.** Lower levels don't see the discussions above them and can't change the plan, but they must report results, and must raise an **alert** immediately, without waiting for the end of the wave, when they're blocked, when the plan or a contract looks wrong, or when they find a security problem. An alert says what happened, the evidence and what it affects. It may suggest a fix, but the level above decides.

**STOP: when the plan itself breaks**

An ordinary bug is fixed inside its leaf, and nobody else stops. A **STOP** is for something that makes other work pointless or wrong: a site blocks the scraper, an API doesn't return what the plan assumed, a contract can't work, or there's a security hole.
1. **Anyone can raise it**, workers included. Confirm the problem once first, so a passing network error doesn't stop the project. For a security problem, don't wait. Then stop working and send it up immediately, ahead of any other message:
   ```
   STOP · <coordinate>
   Broke: <what happened, in one line>
   Evidence: <the command and what it printed>
   Depends on it: <nodes you know of>
   ```
2. **The executive stops everything that depends on it**, before doing anything else: every node that uses its output or contract, and every node that has no purpose without it. Follow the dependency table from the broken node to the end, not only one step. If the trunk or the roots are hit, or the reach isn't clear, everything stops. Independent branches keep working. It writes the STOP into `STOP.md` in the main project folder, ends the affected agents it can end, and marks their nodes [stopped].
3. **Every agent checks `STOP.md`** before starting a leaf, before committing and before merging. If its node is listed, it stops there and keeps its work as it is. Every brief gives the file's full path. An agent that can't write there puts the STOP at the top of its status file and ends its turn.
4. **The executive changes the plan**: find another way, shrink the branch, drop it, or, if the roots are hit, check the kill criteria. If the change alters what the user gets, costs or was promised, the user decides.
5. **Only the executive lifts it**, once the map and blueprint are updated. It clears the entry, sends new briefs to the affected nodes, and logs a Miss if a probe should have caught it during planning.

**The loop:**
1. The executive assigns branches, fills in `Crew:`, creates the worktrees and gives each manager the handoff text from `book/build.md`.
2. The manager goes wave by wave through its branch's blueprint, and gives each worker one leaf's spec, the contracts it uses and the files it may touch. Workers follow the spec. They don't redesign it.
3. The worker builds the leaf, runs that leaf's test and reports in at most 10 lines.
4. The manager reads the change, reruns the node's tests itself and sends back anything wrong. A worker's word is not evidence. Escalation applies as usual.
5. The manager reports to the executive using the format below. `+sec` leaves go to the security lead before the merge.
6. The executive runs the scope check, `git diff --name-only main...b2-price`: every file listed must belong to that node's code, tests or blueprint, or be PROJECT_TREE.md. Then it merges **one branch at a time**, running the node's tests, the tree guard and one full run after each merge, and updates the zoomed-out view.
7. If the full run breaks, stop merging and zoom in. The executive finds the branch, that branch's manager finds the leaf, and a worker fixes it.

**Report format, manager to executive** (at most 15 lines, no code):
```
Node: B2 Price · Status: done | blocked | needs contract change
Did: <leaves finished, one line each>
Evidence: <each test command and what it printed>
Risks: <possible flaws or limitations>
Needs from you: <decision, contract change, security review, or nothing>
Method log: <miss, friction, gap or skip, or nothing>
```

Company mode is faster but uses more tokens, because every manager and worker loads its own context. If merges keep breaking, the branches aren't really independent: go back to one branch at a time and fix the contracts.
