# Agents, layers and context

For the executive.

## Agents: who does what

These rules work with any LLM family (Claude, GPT, Gemini, local models), and with several families in one project. They name tiers, not models. The map's header says which model fills each tier, so changing models is a one-line edit.

| Tier | What it is | Claude today |
|---|---|---|
| **standard** | A fast, cheaper model that's good at code | Sonnet |
| **strong** | The family's most reliable general model | Opus |
| **top** | The most capable and most expensive model, kept for very sensitive work | Fable |

For another family, fill the same three tiers with its models at the same price levels: for GPT, its mid-price coding model, its flagship, and its top reasoning model. If a family has no model for a tier, use the next tier up and note it in Decisions.

**The main session is the executive** (the orchestrator): the most reliable strong model on high effort. It keeps the map, plans, hands leaves to builder agents, checks their evidence, and runs zoom in and zoom out. It builds a leaf itself only when handing it off would cost more than doing it.

**Builders.** Each leaf gets the cheapest agent that can build it well. The tag goes next to the leaf in the card.

| Tag | Use for |
|---|---|
| `[standard]` | The default. Clear, well-specified leaves: parsing, glue code, UI, simple storage, tests, scripts. |
| `[strong]` | Leaves that are complex (tricky logic, money math, concurrency, many edge cases), that must be very efficient (hot paths, anything that costs money per call), or that do security work with proven libraries (sign-in, webhook checks, permission checks). |
| `+sec` | Added to any leaf where a mistake could expose data, money or accounts, e.g. `auth.py [strong +sec]`. |

**The security lead** is a separate agent from whoever builds a leaf, because nobody approves their own work. Its rules are in `roles/security-lead.md`.

**Scale the agents to the project** (record the lead in the map's header):

| Type | Agents |
|---|---|
| Script | The main session only |
| Personal tool | Main session and builders. Security lead (strong) only for money, accounts or very personal data |
| For others, free | Main session, builders, security lead (strong) |
| Paid | Main session, builders, security lead (top) |

**Escalation**, when an agent can't manage a leaf:
1. A leaf fails its done check twice, or its agent says it can't do it: move it up one tier (standard → strong).
2. A `[strong]` leaf that fails twice is usually a planning problem, not a model problem. Zoom out, then split the leaf or fix its contract and try again.
3. Only a `+sec` leaf can go to the security lead to be built, and only if zooming out didn't help. Then a fresh agent that didn't write it reviews it, and its security tests must pass. History says why.
4. Log every escalation in the Method log as `Miss pick`, so the tier choices improve over time.

Outside company mode, hand off one tier at a time: leaves with the same tag go to one agent together.

## Plan in layers: a fresh context at each level

Zooming in means changing agents, not only changing topic. Each level is planned by an agent whose context holds that level and nothing else, so the general view never drowns in details and the details get a whole context to themselves.

| Level | Planner | Is given | Writes |
|---|---|---|---|
| **Whole tree** (stages 0 to 2) | The main session (the executive) | The user's idea and answers | `PROJECT_TREE.md`, the trunk contracts |
| **One branch** (stage 3) | A fresh agent per branch, which can later be its manager | A brief for that branch | Its leaf list, waves, the shapes its leaves pass to each other, and the specs of its simple leaves, in `blueprint/<node ID>.md` |
| **One leaf** (stage 3) | A fresh agent per `[strong]` or `+sec` leaf | A brief for that leaf | That leaf's spec |

**The brief** carries down only what the next level needs:
- the breadcrumb, with each node's Job line, so the planner knows why its part exists
- the node's card and the contracts it uses, in full
- the constraints and decisions that affect it
- the file it writes to, and what counts as finished

Leave out the conversation, the other branches' details and rejected ideas. If a planner has to ask for something, add it to the brief.

**Then check on the way back up.** Splitting the planning can leave gaps between the parts, so every level checks the one below:
1. A leaf planner writes its spec to the file and reports up in a few lines.
2. The branch planner reads its leaf specs together: do they connect, and do they add up to the branch's contract?
3. The executive checks the seams between branches using the contracts and worked examples, not every spec.

If a planner finds that the level above is wrong, it stops and reports. The level above fixes it, then sends new briefs to every node it affects. Questions for the user also go up, and the executive asks them together.

Give each planner `roles/blueprint.md`, and nothing else of the method.

## Context budget

An agent gets less reliable as its context fills, well before it's full. So plan for the budget from the start:
- **Budget**: each job should fit in about half of its model's context window, counting what it reads, writes and prints. Record the figure in the map's header.
- **Estimate before starting**: roughly 1 token per 3 characters of the files it will read, then double that for the work itself. It's a rough guess, so round up.
- **If a job doesn't fit, split the node**, not the brief. A branch too big for one planner is really two or more sub-branches.
- **Files are the memory.** Every decision goes into the map or the blueprint as soon as it's made. Nothing important may exist only in a conversation.
- **Hand off early.** An agent can't always see how full its context is. It hands off at about 60% if it can see the figure, and otherwise at the end of each stage or branch, or as soon as it rereads files it already read or forgets a decision. It saves its work, writes a handoff note, and a fresh agent continues. Don't rely on automatic compaction, which can drop details silently.
- **Keep the map small**, about 300 lines. Move long History and closed Decisions to `blueprint/archive.md`.

```
Handoff: <node ID> · <stage>
Done: <what's finished, and in which files>
Decided: <decisions made, and where they're written>
Open: <questions and risks>
Next: <the very next step>
```

The budget also applies to managers and workers during Build, and to zooming in.

**Scale it**: a script, or a small tool whose whole plan fits the budget, is planned in one context. Fresh agents cost tokens and lose a little at each handoff, so use them when the plan is too big for one, not by habit.
