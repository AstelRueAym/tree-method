---
name: tree-method
description: "Use for every new project idea before code is written, and in any project with a PROJECT_TREE.md: plan it as a tree, build code that mirrors it, split the work across agents, zoom in to fix one branch, zoom out to re-orient."
---

# The Tree Method

By Aymane Ait Ouazzaden (AstelRueAym) · MIT license · https://github.com/AstelRueAym/tree-method

Version 2.1. This file is only the doorway. Read your part, not the whole method.

## The idea

Every project is one tree, from general to specific:
- **Roots**: why it exists. **Trunk**: the shared core and contracts. **Branches**: the parts that become code. **Leaves**: single files or functions. **Bark**: security, usability, operations, money and legal, checked on every node.

Three rules keep failures small and easy to find:
1. **Every node has an address** (`B2.1`), and every leaf a coordinate (`B2.1/parse.py:to_cents`), used everywhere.
2. **Every node has a contract**: what goes in, what comes out, what happens when it fails.
3. **Dependencies point toward the trunk only.** Branches never import each other.

`PROJECT_TREE.md`, at the project root, is the map and the single source of truth. If code and map disagree, fix one before doing anything else. In a chat with no repo, write the map as a file and send it.

## Which part is yours

| You are | Read |
|---|---|
| **Worker**: your brief gives you one leaf | `roles/worker.md` only |
| **Manager**: your brief gives you one branch | `roles/manager.md` |
| **Security lead** | `roles/security-lead.md`, `roles/bark.md` |
| **Planner** of one branch or leaf | `roles/blueprint.md` |
| **Executive**: the main session, talking to the user | This page, then the book |

No brief means you're the executive.

## The executive's book

The whole book is yours. Open each part when you reach it, so it's fresh, and reread it after a handoff or compaction.

| When | Read |
|---|---|
| New idea, "plan this" | `book/plan.md`, then `roles/blueprint.md` |
| Choosing models, handing out work, context limits | `book/agents.md` |
| "Run it as a company", Claude and Codex together | `book/company.md`, `roles/manager.md` |
| "Build", "start coding", "ship check" | `book/build.md`, `roles/bark.md` |
| "It's broken", "zoom out", "I'm lost" | `roles/fix.md` |
| Project with no map, "improve the method" | `book/improve.md` |

- "Open B3": show its card, its children's statuses and its open questions.
- "Show me the tree", "who is working?": start the tree page (`book/build.md`, The tree page).
- "Park this": add it to Parked with one line on why, then return to the current node.

Files to copy into projects are in `templates/`, `code/` and `roles/`.

## Always

- No real code before the plan passes its gates.
- [done] needs evidence: the command and what it printed.
- After every change, say what changed, why, and any possible flaws.
- If the method misses something or gets in the way, add a line to the map's Method log.
