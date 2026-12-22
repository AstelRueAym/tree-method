# Plan: stages 0 to 2

For the executive. Stage 3, the blueprint, is in `roles/blueprint.md`.

## The tree in full

A general method for turning any idea into organized work. Organized work is simpler and cheaper to build, maintain and change.

Every project is planned and built as one tree, going from the general to the specific:

- **Roots**: why it exists. The problem, who has it, and what success looks like. If the roots are wrong, nothing above them survives, so they're checked first.
- **Trunk**: the shared core everything stands on. The main flow, the data shapes branches hand to each other (contracts), settings, and logging.
- **Branches**: the parts that become code. There's one per step of the main flow, plus one per surface people use. A branch can split into sub-branches.
- **Leaves**: the smallest units. Files and functions in code, tasks in the plan.
- **Bark**: what wraps every node: security, usability, operations, and money and legal once people pay. It isn't built once; every node is checked against it.

No structure is flawless. The goal is that when something fails, the failure is small, sits in one branch, and is quick to find. Three rules make that true:
1. **Every node has an address** (B2.1), and every leaf has a **coordinate**: address, file and function, e.g. `B2.1/parse.py:to_cents`. The map, blueprint, code, logs, reports and conversation all use the same one. Go no finer than the function by hand; the log adds the line number by itself (`trunk/log.py`).
2. **Every node has a contract**: what goes in, what comes out, and what happens when it fails. A node with a contract can be tested on its own.
3. **Dependencies point toward the trunk only.** Branches never reach sideways into each other, so a break can't spread sideways.

In a chat with no repo yet, the map is a file you send. It moves to the project root when coding starts.

## Scale it to the project

The method has to cost less than it saves. Pick the type at stage 0 and record it in the map's header.

| Type | Map | Bark |
|---|---|---|
| **Script**: one file, under ~200 lines, just for you | 3 lines of roots and one node card. No tree. | Secrets and input checks |
| **Personal tool** | Short roots, full trunk and branches | S, O |
| **For others, free** | Full | S, U, O |
| **Paid** | Full, plus evidence that real people want it | S, U, O, M, and a ship check before the first payment |

## Plan: stages 0 to 3, before any code

Work one level at a time. At each level:
1. Draft what you can from what the user already said, and ask only for what's missing (at most 3 questions at a time).
2. Show the level and get a yes before going deeper.
3. End the stage by showing the zoomed-out view.

Be honest, gently. If the roots look weak, say so now, while changing course is cheapest.

### Stage 0: Roots
- **Idea**: one sentence on who it helps and how.
- **Problem**: what hurts today, and how people cope with it now.
- **Who**: specific people or a specific group, not "everyone".
- **Why they'd switch**, or pay.
- **First fruit**: the smallest version that proves the idea works.
- **Success**: something you can measure.
- **Kill criteria**: what would make you stop.

**Gate 0:** the idea fits in one sentence, and the first fruit takes days or weeks to build, not months. **Paid:** a few real target users have also confirmed the problem and the price. A pre-sale or a waitlist counts for more than opinions.

### Stage 1: Trunk
- **Core job**: the one thing everything else serves.
- **Main flow**: the path the data takes from input to output in 3 to 8 steps, written as one line, e.g. `items in → price → score → alert out`.
- **Contracts**: the shapes passed between steps, with their fields, e.g. `Deal(id, cost, value, margin)`. They live in `trunk/contracts.py`.
- **Storage owners**: every stored thing (table, file, cache) has exactly one node that writes it. Every other node reads it through a contract.
- **Constraints**: money, time, platform, legal.
- **Speed target**: how long a full run, or one user action, may take.
- **Time budget**: for each flow step, estimate the time spent **waiting** (network, delays between requests, disk) and **computing**, e.g. `120 requests × 10 s = 20 min waiting, 5 s computing`. In an existing project, measure it. The larger one decides the fix:
  - Waiting: run independent sources side by side, each keeping its own polite delay; fetch only what's new; cache. A faster language doesn't help here. Never go faster by ignoring a site's limits.
  - Computing: a better algorithm or data structure first, then a faster language.
- **Language**, chosen per branch and written on its card with the reason:

| Use | When |
|---|---|
| **Rust** | The default for bigger projects: heavy computing, large data, long-running services, many users, and the trunk they share |
| **Python** | Speed isn't a priority: the step mostly waits, computes little either way, or needs a library only Python has. Also scripts and small tools |
| **C** | Only when something requires it, such as an existing C library or a tiny device |

  Use one language per branch, and as few as possible overall. Two languages meet only through a trunk contract: a file, a database, JSON, or a Rust module called from Python.
- **Fast feedback**: every branch can replay saved fixtures without the network, so a bug is retried in seconds instead of after a full run.
- **Non-goals**: what you're deliberately not doing.

**Gate 1:** every flow step names its input and output contract, every stored thing has exactly one owner, and the time budget meets the speed target.

### Stage 2: Branches
Each step of the main flow becomes a branch (B1, B2...). So does each surface people use, like a website, a bot or a CLI. Write a node card (`templates/node-card.md`) for every branch. Split a branch into sub-branches (B2.1, B2.2) when it has parts that can fail independently, such as two different data sources.

**Map what depends on what.** Fill in the dependency table in the map's Trunk section, one row per branch and sub-branch (`templates/PROJECT_TREE.md`). It lists everything a node needs: contracts, stored data, and outside things such as a site, an API, a key or a library. Update it whenever a card changes. It's what decides the waves, and what stops when something breaks.

**Gate 2** must pass before the blueprint is written:
- The dependency table is complete: every "Needs" is produced by a named node or is a named outside thing, nothing depends on itself in a circle, and every outside thing has a probe or a fallback.
- Each branch takes and returns trunk contracts.
- No branch needs another branch's insides.
- Each branch can be tested on its own with saved sample data.
- Every card has its Fails how and Security lines filled in, plus Usability for anything people see.
- The Bark sections that apply to this type have a first draft.
- If the project has a security lead (`book/agents.md`), the lead has drafted the S section and the threat model, and reviewed every card's Security line.

## The map

Start it from `templates/PROJECT_TREE.md`. Node headings look like `### B2 <name> [status]`, with one more `#` per level of depth. Only nodes that become code get a B number. IDs are permanent: never renumber a node, and never reuse a number.

The plan is made in layers, by different agents, within a context budget: see `book/agents.md`.
