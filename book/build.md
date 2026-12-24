# Build: stage 4

For the executive.

Order:
1. **Trunk**: contracts, config, logging (`code/log.py`, saved as `trunk/log.py`), the tree guard (`code/test_tree_rules.py`, saved as `tests/test_tree_rules.py`), and the wiring (`code/run.py`, saved as `run.py`). Run the tree guard after every change, on its own or through pytest. Put `templates/project-rules.md` in the project's CLAUDE.md, and also in AGENTS.md if Codex or another tool works on it. Copy the skill's `roles/` folder into the project root, so every agent can read its part, whichever tool it runs in.
2. **Walking skeleton**: every branch exists as a stub that returns saved sample data matching its contract. `run.py` runs end to end and the tree guard passes, so the whole tree is standing before any branch is real.
3. **Riskiest branch first**: replace the stub you're least sure can work, such as an API you haven't tried or a site that might block you. If it can't work, you find out before building the rest.
4. **The rest, one branch at a time**, in flow order, or several at once in company mode (`book/company.md`). For each branch: check its blueprint still matches the trunk (write it now if the branch was left at card level), build it, test it, then mark it [done] with evidence.
5. **Ship check**, if anyone besides the user will use it.

While building:
- Name the node before every change. Each agent changes only one node at a time.
- If a change needs two branches, the problem isn't in either branch. It's in the contract between them, so zoom out and change the contract in the map first.
- New ideas go to Parked, not into the code.
- **[done] needs evidence.** A node is [done] only when its History records each test command with what it printed, plus one full run whose log shows no ERROR lines. A report that the tests passed is not evidence, whoever makes it. The full run matters because `step()` keeps a run going when a branch fails, so a broken run can look clean.
- When a node is finished, update its status, show the zoomed-out view and name the next node.
- After every change, say what changed, why, and any possible flaws or limitations.

**Handing a node to an implementer** (Claude Code, Codex, or another agent or session). Whoever owns a whole node is its manager, even when it builds the leaves itself. To hand over a single leaf, use the worker brief in `roles/manager.md`.

```
Role: manager. Read roles/manager.md first, and nothing else of the method.
Build node <ID> <name> from PROJECT_TREE.md, leaves <list>. Model: the one the map's header names for the leaves' tier (<standard|strong>).
For each +sec leaf, make its security tests pass, then report so the security lead can review it before it's marked [done].
Scope: only <code path> and <test path>. Don't edit other nodes. If you think you must, stop and tell me why.
Contract: <in> → <out>. Fails how: <...>. Done when: <...>.
STOP file: <full path to STOP.md in the main project folder>.
Step 0: read PROJECT_TREE.md, trunk/contracts.py and blueprint/<ID>.md. Follow the blueprint; if it's wrong or leaves you guessing, stop and tell me. Check that the card matches the code that exists, and report any mismatch before writing code.
After: run the node's tests and tests/test_tree_rules.py, and paste each command with what it printed. Report what changed, why, and any possible flaws or limitations. Then update the node's status and History in PROJECT_TREE.md, including that evidence.
```

## The tree page

`code/tree_page.py`, saved as `tools/tree_page.py`, shows the user the whole tree in the browser: red is to do, yellow is in progress, green is done, grey is for later. On top it lists the agents at work. A name appears when an agent gets a task and goes when the task ends. It needs Python 3.9 or newer and nothing else, whatever language the project uses.

1. Tell the user what `python tools/tree_page.py install` does and run it once they agree. It adds hooks for this project to `.claude/settings.local.json` and `.codex/hooks.json`, and `remove` takes them out again. In Codex the user also types `/hooks` once and trusts them. Run it in every worktree that has its own session. Both files hold paths of one computer, so list them in `.gitignore`.
2. `python tools/tree_page.py` opens the page. Leave it running.
3. **Give every agent a short task name that says what it does** ("Parse the shop pages", not "worker 2"). That name is what the user sees.
4. **Colours come from the map.** A leaf turns green when `[done]` stands behind it on its card's Leaves line, or when its whole node is [done]. In a [build] node, a leaf is yellow once its file exists.

It lists agents that a session starts, not the main session itself. After a crash a name can stay for up to 6 hours.

## Code that mirrors the tree

**Folders are nodes, files are leaves.**

```
project/
  PROJECT_TREE.md   the map
  CLAUDE.md         project rules; points to the map
  roles/            copied from this skill: what each kind of agent reads
  blueprint/        one file per node with its leaf specs, e.g. B2.1.md
  run.py            wiring: calls the branches in flow order. No logic, only order and error isolation.
  trunk/            T: contracts.py, config.py, log.py. Imports nothing from the rest of the project.
  branches/
    price/          B2: __init__.py is its front door; its docstring starts with "B2 Price"
      logic.py      pure rules and calculations: no network, files or printing
      edges.py      talks to the outside world: APIs, scraping, databases, files
      shop/         B2.1: a sub-branch, with the same shape inside
  tests/            mirrors branches/; saved real inputs go in fixtures/ folders
  ops/              scheduler entries, deploy and backup scripts. They only start things; the logic lives in code.
```

Every branch has the same shape inside, so zooming in always lands somewhere familiar. Splitting logic from edges means the calculations can be tested without the internet. A small node can be just a folder holding its `__init__.py`.

**Import rules**, enforced by the tree guard (`tests/test_tree_rules.py`; for Rust, JS/TS and Java see `code/other-languages.md`):
1. `trunk/` imports nothing from `branches/` or the wiring.
2. A node may import `trunk/`, its own files, its ancestors' files, and the front door (`__init__`) of each direct child. Nothing else.
3. Branches never import each other. When one branch needs another's result, the wiring (or their shared parent) calls the first one, gets a trunk contract back, and hands it to the second.

Every log line carries its coordinate (`trunk/log.py`), so an error tells you which leaf to open. When a leaf works through many items, its messages also name the item, e.g. `item A1: no price`.

Each fallback in `run.py` is whatever that node's Fails how line says. A quiet empty result can mislead people, so failures must also reach the user as an alert (see O in `roles/bark.md`).

## Ship check

Before anyone besides the user relies on it, go through every Bark checklist (`roles/bark.md`) that applies to the project's type. Mark each item done, n/a (with the reason), or open.
- Open S items block the release. If the project has a security lead, it signs off the S items.
- Open U, O or M items need the user's explicit "ship anyway".

Record the result in the map's Decisions section.
