# <Project>: project tree
Type: script | personal | free | paid
Method: tree-method v<version>
Models: orchestrator <model, effort> · standard <model> · strong <model> · top <model>
Security lead: none | strong | top
Crew: solo | company (executive: <family>; B1 <family>, B2 <family>)
Context budget: <about half of each model's window, e.g. standard <tokens>, strong <tokens>>
Now: <node> [status], next: <node>

## Zoomed-out view
```
ROOT   <idea in one sentence>
TRUNK  contracts · config · logging            [plan]
├─ B1  <name>                                   [plan]
├─ B2  <name>                                   [plan]
│  ├─ B2.1 <name>                               [plan]
│  └─ B2.2 <name>                               [plan]
└─ B3  <name>                                   [plan]
BARK   S [plan] · U [plan] · O [plan] · M [n/a]
```
Statuses: [plan] [build] [done] [broken] [stopped] [parked] [n/a]

## R. Roots
## T. Trunk
### What depends on what
| Node | Needs from nodes | Needs from outside | Used by | If it breaks |
|---|---|---|---|---|
| B1 Collect | nothing | the shop's site | B2, B3 | B2 and B3 stop |
| B2 Price | B1: `list[Item]` | nothing | B3 | B3 stops |
## Branches
### B1 <name> [plan]
#### B1.1 <name> [plan]
## Bark
### S. Security
### U. Usability
### O. Operations
### M. Money and legal
## Parked
- <idea>: why it's parked, and when to revisit it
## Decisions
- <date> <node>: chose X over Y because Z
## Method log
- <date> v<version> <miss|friction|gap|skip> <rule>: what happened → what would have helped
