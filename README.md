# The Tree Method

Created by **Aymane Ait Ouazzaden** ([AstelRueAym](https://github.com/AstelRueAym)). Method by Aymane Ait Ouazzaden, written with Claude.

A skill for planning and building software with AI agents. It works with Claude and is written so other LLMs can follow it too.

Every project is planned as one tree before any code is written:

- **Roots**: why it exists, who it's for, and what success looks like.
- **Trunk**: the shared core: the main flow, the contracts between parts, settings and logging.
- **Branches**: the parts that become code. Each one can be built and tested on its own.
- **Leaves**: single files and functions.
- **Bark**: security, usability, operations, and money and legal, checked on every node.

The code mirrors the tree: folders are nodes, files are leaves, and dependencies only point toward the trunk. When something breaks, the log names the node, so you zoom into one branch to fix it instead of searching the whole project.

## What's inside

| Folder | For |
|---|---|
| `SKILL.md` | The entry point. It tells each agent which part to read. |
| `book/` | The full method for the main session: planning, building, agents, running a project like a company, improving the method. |
| `roles/` | Short briefs for each agent role: worker, manager, security lead, planner, fixer, and the bark checklists. |
| `templates/` | The project map (`PROJECT_TREE.md`), the node card, and the rules block for `CLAUDE.md` or `AGENTS.md`. |
| `code/` | A logging and wiring starter in Python, a tree guard test that enforces the import rules, and notes for Rust, JS/TS and Java. |

## Agents and models

Work is split by model tier, not by model name: **standard** for clear leaves, **strong** for complex or security-related ones, and **top** only for very sensitive work. Each LLM fills the tiers with its own family's models. A separate security lead writes security tests and reviews risky leaves, because nobody approves their own work.

## Install

**Claude Code**: clone it into your skills folder, so it works in every project:

```
git clone https://github.com/AstelRueAym/tree-method ~/.claude/skills/tree-method
```

**Claude app**: download the repository as a zip and upload it as a skill.

**Other tools** (Codex, Cursor, Gemini and others): they don't load skills on their own. Point the tool's rules file, such as `AGENTS.md`, at `SKILL.md`, or paste it into the conversation.

## Feedback

The method is meant to improve through use. If a rule misses a problem or gets in the way, open an issue.

## License

MIT. See [LICENSE](LICENSE).
