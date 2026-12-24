# Adopt and improve

For the executive.

## Adopt: an existing project

1. Map what *is* before planning what *should be*: run the Map phase of the untangle-codebase skill.
2. Draw the current tree in PROJECT_TREE.md. Write the roots and trunk from what the code does today, make each existing subsystem a branch, and mark the tangled ones [broken].
3. Move the code into the tree layout one node at a time, using untangle-codebase's small steps that don't change behavior. Treat the tree guard's output as a to-do list. It becomes a hard rule once it passes.

## Method log: improving the method itself

The method is meant to improve through use, so watch the method as well as the work. When one of these happens, add a line to the Method log in PROJECT_TREE.md and tell the user in one line:
- **Miss**: the method let through a problem it should have caught.
- **Friction**: a rule cost more than it saved.
- **Gap**: something came up that the method doesn't cover.
- **Skip**: a rule was knowingly skipped. Say why.

Write each entry as `<date> v<version> <type> <rule>: what happened → what would have helped`. Record what actually happened, not guesses. When the user asks to improve the method, collect the Method logs from the project maps, group the entries by rule, and propose changes where the evidence is strongest. Check the Waiting list below first, since a parked idea may already fit. Record every change in the Changelog below.

**When a rule changes**, change it everywhere it's stated. `book/` holds the full rule, and `roles/worker.md`, `roles/manager.md` and `templates/project-rules.md` hold short extracts of it. If they disagree, `book/` wins. Keep SKILL.md and `roles/worker.md` under 500 words.

## Changelog

- v1.0 (2026-11-27): first version.
- v1.1 (2026-11-27): operating rules moved above the Reference section, so they survive when a long session is compacted.
- v1.2 (2026-12-01): a node is [done] only with recorded evidence; Method log added for improving the method.
- v1.3 (2026-12-17): Agents section. The main session (Opus 5.5, high) orchestrates; each leaf is tagged with its builder (Sonnet by default, Opus when complex or efficiency-critical); a separate security lead (Opus, or Fable for paid or very sensitive projects) plans security, writes security tests for `+sec` leaves and reviews them; escalation rules; agents scale with project type.
- v1.4 (2026-12-17): the agent rules work with any LLM family: tiers (standard, strong, top) replace model names, and the map's header names the model for each tier.
- v1.5 (2026-12-22): company mode. An executive, one manager per branch and one worker per leaf work in parallel, across one or two model families; git worktrees, a frozen trunk, one writer per part of the map, short reports upward, and merges one at a time. Not yet tested on a real project, so log every Miss and Friction.
- v1.6 (2026-12-22): stage 3 is now a full blueprint. Every first-fruit leaf gets a spec (data structures, algorithm, edge cases, worked example) before any real code; probes test what paper can't answer; leaves are grouped into waves with a planned merge order; Gate 3 adds a cold read by a fresh agent. Replaces the v1.0 rule of mapping leaves just before each branch. Not yet tested on a real project.
- v1.7 (2026-12-22): planning in layers. The executive plans the whole tree, a fresh agent plans each branch, and another plans each complex leaf, each with a short brief; every level is checked by the one above. Added a context budget with estimates, early handoffs and handoff notes. The half-window and 60% figures are starting guesses, so adjust them from the Method log.
- v1.8 (2026-12-22): seeing down, reporting up. Each level reads summaries of the level below and may re-plan from them; lower levels can't change the plan but must send facts and alerts up. Managers keep a short status file.
- v1.9 (2026-12-22): STOP, an urgent message anyone can raise when the plan itself breaks, which halts everything that depends on it until the executive updates the plan. Coordinates (`B2.1/parse.py:to_cents`) used everywhere, and added to error logs automatically by `trunk/log.py`. The logging code was tested on a small sample project; STOP hasn't been used yet.
- v1.10 (2026-12-22): speed and dependencies. The trunk plan now has a speed target and a time budget that separates waiting from computing; Rust is the default for bigger projects, with Python where speed isn't a priority. A dependency table says what needs what and what stops when a node breaks. The Rust import rule and macro were tested on a small workspace.
- v2.0 (2026-12-22): split into parts. SKILL.md is a short doorway; workers, managers and the security lead each read only their own file in `roles/`, which is copied into the project so any tool can read it; the full rules for the executive are in `book/`. No rule was removed. Not yet tested on a real project.
- v2.1 (2026-12-24): the tree page. It shows the map in colours and the agents at work, by the task each one has. It comes from a real project, where the user wanted to follow several agents without reading their windows. The general version was tested with the real Claude Code and Codex programs against a pretend model server, on Linux only.

**Waiting list.** Proposed improvements, adopted only when Method log entries show they're needed:
- Split the project type into two settings: size (how many parts can fail independently) sets the tree depth, and audience sets the Bark checklists.
- Contract changes in three steps (add the new shape, move every node over, remove the old shape), allowed to touch several nodes as one planned change.
- One contract test per node: saved input in, output checked against its trunk contract.
- Guard extras: check the map's own hierarchy, flag dynamic imports, and keep changing state out of the trunk.
