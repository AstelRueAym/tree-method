"""The project tree as a page in the browser, with the agents that are at work right now.

    python tools/tree_page.py            opens the page and keeps it fresh until you press Ctrl+C
    python tools/tree_page.py install    lets Claude Code and Codex tell the page about their agents
    python tools/tree_page.py remove     takes that out again

Red is to do, yellow is in progress, green is done, grey is for later. An agent's name appears
when it gets a task and goes when the task ends. Everything stays on this computer: the page only
reads PROJECT_TREE.md, and the agents' names lie in one small file each inside the .git folder.
Needs Python 3.9 or newer and nothing else.
"""
import html
import json
import re
import sys
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve()
FORGET = 6 * 3600  # an agent that never said goodbye, after a crash for example
COLOUR = {"done": "done", "build": "doing", "plan": "todo", "broken": "todo", "stopped": "todo", "parked": "later", "n/a": "later"}


def project():
    """The nearest folder upward that holds the map."""
    for start in (Path.cwd(), HERE.parent):
        for folder in (start, *start.parents):
            if (folder / "PROJECT_TREE.md").exists():
                return folder
    return None


def agents_folder(root):
    """Inside .git, so it is never committed and every worktree of the project shares it."""
    git = root / ".git"
    if git.is_file():  # a worktree: .git is a note that says where the real folder is
        git = (root / git.read_text(encoding="utf-8").partition(":")[2].strip()).resolve()
        common = git / "commondir"
        git = (git / common.read_text(encoding="utf-8").strip()).resolve() if common.exists() else git
    return (git if git.is_dir() else root / ".tree") / "tree-agents"


# ---------- what the agents tell ----------
def hook(event, folder):
    """One call for each moment in an agent's life. Claude Code and Codex use the same names for them."""
    folder.mkdir(parents=True, exist_ok=True)
    clean = lambda value: re.sub(r"[^\w-]", "_", str(value))[:80]
    kind, session, agent = event.get("hook_event_name"), clean(event.get("session_id", "")), event.get("agent_id")
    task, answer = event.get("tool_input") or {}, event.get("tool_response")
    ask = folder / f"ask-{clean(event.get('tool_use_id', ''))}.json"

    if kind == "PreToolUse":  # somebody is about to start an agent: this is where the task's name is
        name = task.get("description") or str(task.get("task_name") or "").replace("_", " ") or "a task"
        save(ask, {"name": name[:80], "session": session, "at": time.time()})
    elif kind == "SubagentStart" and agent:
        note = Path(str(event.get("transcript_path", "")).removesuffix(".jsonl")) / "subagents" / f"agent-{agent}.meta.json"
        name = claim(folder, session) or event.get("agent_type") or "agent"
        save(folder / f"{clean(agent)}.json", {"name": name, "note": str(note), "session": session, "at": time.time()})
    elif kind == "SubagentStop" and agent:
        (folder / f"{clean(agent)}.json").unlink(missing_ok=True)
    elif kind == "PostToolUseFailure":
        ask.unlink(missing_ok=True)
    elif kind == "PostToolUse" and isinstance(answer, dict) and answer.get("status") == "completed":
        (folder / f"{clean(answer.get('agentId'))}.json").unlink(missing_ok=True)
    elif kind == "SessionEnd":
        for file, entry in entries(folder):
            if entry.get("session") == session:
                file.unlink(missing_ok=True)


def claim(folder, session):
    """The oldest task of this session that no agent has taken yet."""
    for file, entry in sorted(entries(folder, "ask-*.json"), key=lambda pair: pair[1].get("at", 0)):
        try:
            if time.time() - entry.get("at", 0) > 60:  # that agent never started
                file.unlink()
            elif entry.get("session") == session:
                file.unlink()  # only one agent can take it
                return entry["name"]
        except OSError:
            continue  # another one was faster
    return None


def save(file, entry):
    part = file.with_suffix(f".{time.time_ns()}.part")
    part.write_text(json.dumps(entry), encoding="utf-8")
    part.replace(file)


def entries(folder, pattern="*.json"):
    found = []
    for file in folder.glob(pattern) if folder.is_dir() else []:
        try:
            found.append((file, json.loads(file.read_text(encoding="utf-8"))))
        except (OSError, ValueError):
            pass  # it ended while we looked
    return found


def at_work(folder):
    now = time.time()
    alive = [e for f, e in entries(folder) if not f.name.startswith("ask-") and now - e.get("at", 0) < FORGET]
    return [name_of(e) for e in sorted(alive, key=lambda e: e["at"])]


def name_of(entry):
    """Claude Code notes each agent's task beside its transcript. That is exact, even when several start at once."""
    try:
        return json.loads(Path(entry["note"]).read_text(encoding="utf-8"))["description"][:80]
    except (OSError, ValueError, KeyError, TypeError):
        return entry["name"]


# ---------- what the map says ----------
def read_map(root):
    """PROJECT_TREE.md -> (project name, [(heading, [(label, colour, [(leaf, colour)])])])"""
    text = (root / "PROJECT_TREE.md").read_text(encoding="utf-8")
    title = re.search(r"^# (.+?)(?:: project tree)?\s*$", text, re.M)
    trunk = re.search(r"^TRUNK\b.*\[([\w/]+)\]", text, re.M)
    groups = [("Trunk", [("T Shared core", COLOUR.get(trunk[1] if trunk else "plan", "todo"), [])])]
    cards = re.finditer(r"^#{3,6} ([A-Z]\d+(?:\.\d+)*) (.+?) \[([\w/]+)\]\s*\n(.*?)(?=^#{1,6} |\Z)", text, re.M | re.S)
    nodes = []
    for node, name, status, body in (c.groups() for c in cards):
        colour, code, line = COLOUR.get(status, "todo"), re.search(r"^- Code: `([^`]+)`", body, re.M), re.search(r"^- Leaves: (.+)$", body, re.M)
        leaves = []
        for part in re.split(r" · ", line[1]) if line else []:
            leaf = re.sub(r"\([^)]*\)|\[[^\]]*\]|`", "", part).strip()
            started = code and (root / code[1] / leaf).is_file()
            state = "done" if "[done]" in part or colour == "done" else colour if colour != "doing" else "doing" if started else "todo"
            leaves.append((leaf, state))
        note = f" ({status})" if status in ("broken", "stopped") else ""
        nodes.append((f"{node} {name}{note}", colour, leaves))
    groups.append(("Branches", nodes))
    bark = re.search(r"^BARK\s+(.+)$", text, re.M)
    names = {"S": "Security", "U": "Usability", "O": "Operations", "M": "Money and legal"}
    checks = re.findall(r"\b([SUOM]) \[([\w/]+)\]", bark[1]) if bark else []
    if checks:
        groups.append(("Bark", [(names[letter], COLOUR.get(status, "todo"), []) for letter, status in checks]))
    return title[1] if title else root.name, groups


def draw(root):
    name, groups = read_map(root)
    # A leaf counts once. A node without leaves counts as one itself.
    marks = [c for _, nodes in groups for _, colour, leaves in nodes for c in ([s for _, s in leaves] or [colour])]
    count = {state: marks.count(state) for state in ("done", "doing", "todo")}
    team, esc = at_work(agents_folder(root)), html.escape
    words = {"done": "done", "doing": "in progress", "todo": "to do"}
    heading = f"{len(team)} agent{'' if len(team) == 1 else 's'} at work" if team else "No agent is at work right now"
    out = [f"<h1>{esc(name)}</h1><p>", *(f'<em class="{s}">{n} {words[s]}</em>' for s, n in count.items()), '</p><div class="bar">']
    out += [f'<s class="{s}" style="flex:{n}"></s>' for s, n in count.items()]
    out += [f'</div><div class="crew"><h2>{heading}</h2>', *(f"<b>{esc(task)}</b>" for task in team), "</div>"]
    for group, nodes in groups:
        out.append(f"<section><h2>{group}</h2><ul>")
        for label, colour, leaves in nodes:
            depth = label.split(" ")[0].count(".")
            pills = "".join(f'<i class="{state}">{esc(leaf)}</i>' for leaf, state in leaves)
            out.append(f'<li class="{colour}" style="--d:{depth * 26}px"><b>{esc(label)}</b><span>{pills}</span></li>')
        out.append("</ul></section>")
    return "".join(out) + f"<footer>Grey is for later. Checked at {time.strftime('%H:%M')}.</footer>"


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Project tree</title><style>
:root{--done:#2f9e5f;--doing:#e3b023;--todo:#c8453d;--wood:#8a6239;color-scheme:dark}
body{margin:0;background:#10161b;color:#ece3d0;font:16px/1.4 "Segoe UI",system-ui,sans-serif;padding:24px clamp(14px,4vw,48px)}
main{max-width:1100px;margin:auto}h1{margin:0;font-size:26px}h2{margin:0;font-size:17px}
p{display:flex;gap:18px;flex-wrap:wrap;margin:8px 0}em{font-style:normal}em:before{content:"";display:inline-block;width:11px;height:11px;border-radius:0 6px 0 6px;margin-right:7px;background:var(--c)}
.done{--c:var(--done);--t:#fff}.doing{--c:var(--doing);--t:#221a02}.todo{--c:var(--todo);--t:#fff}.later{--c:#4a545c;--t:#d5dade}
.bar{display:flex;height:10px;border-radius:5px;overflow:hidden;margin-bottom:24px}.bar s{background:var(--c)}
.crew{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:28px}.crew h2{flex:100%}.crew b{border:1px solid var(--doing);border-radius:0 13px 0 13px;padding:6px 14px;font-weight:500}
section{border-left:8px solid var(--wood);padding-bottom:22px}section:last-of-type{padding-bottom:4px}
section h2:before{content:"";display:inline-block;width:30px;height:8px;background:var(--wood);vertical-align:middle;margin-right:8px}
ul{list-style:none;margin:0 0 0 38px;padding:6px 0 0;border-left:4px solid var(--wood)}
li{--d:0px;margin-left:var(--d);display:grid;grid-template-columns:230px 1fr;gap:10px;align-items:start;padding:6px 0 6px 24px;position:relative}
li:before{content:"";position:absolute;left:calc(var(--d)*-1);top:20px;width:calc(20px + var(--d));height:3px;background:var(--wood)}
li b{border-left:6px solid var(--c);padding:3px 9px;font-weight:600}span{display:flex;flex-wrap:wrap;gap:7px}
i{font-style:normal;font-size:14px;background:var(--c);color:var(--t);padding:4px 13px;border-radius:0 13px 0 13px}
footer{margin-top:18px;opacity:.75;font-size:14px}#gone{display:none;background:#5b2320;padding:9px 14px;border-radius:6px;margin-bottom:14px}
@media(max-width:640px){li{grid-template-columns:1fr;gap:5px}ul{margin-left:14px}}
</style><main><div id="gone">This page stopped updating. Start tree_page.py again.</div><div id="tree">%s</div></main>
<script>setInterval(async()=>{try{const r=await fetch('/now');if(!r.ok)throw 0;tree.innerHTML=await r.text();gone.style.display='none'}catch{gone.style.display='block'}},3000)</script></html>"""


def serve(root, port=8790):
    class Page(BaseHTTPRequestHandler):
        def do_GET(self):
            # Only this computer's own browser, and only under its own name.
            if self.headers.get("Host", "").split(":")[0] not in ("localhost", "127.0.0.1"):
                return self.send_error(403)
            try:
                body, status = draw(root), 200
            except Exception as problem:  # the map may be half saved: the page asks again in a moment
                body, status = html.escape(str(problem)), 500
            data = (body if self.path == "/now" else PAGE.replace("%s", body)).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *_):
            pass

    for number in range(port, port + 20):  # another project's page may already use the first one
        try:
            server = ThreadingHTTPServer(("127.0.0.1", number), Page)
            break
        except OSError:
            continue
    else:
        sys.exit("No free port between 8790 and 8809.")
    print(f"The tree of {root.name}: http://localhost:{number}  (Ctrl+C ends it)")
    webbrowser.open(f"http://localhost:{number}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


# ---------- telling Claude Code and Codex about it ----------
AGENT_TOOLS = {"claude": "Agent|Task", "codex": ".*spawn_agent"}
EVENTS = {
    "claude": ("PreToolUse", "PostToolUse", "PostToolUseFailure", "SubagentStart", "SubagentStop", "SessionEnd"),
    "codex": ("PreToolUse", "SubagentStart", "SubagentStop", "SessionEnd"),
}


def connect(root, wanted=True):
    """Adds or removes our hooks. Everything else in those files stays as it is."""
    claude = {"type": "command", "command": sys.executable, "args": [str(HERE), "hook"], "timeout": 3}
    quoted = [f'"{part}"' if " " in part else part for part in (sys.executable, str(HERE))]
    codex = {"type": "command", "command": " ".join([*quoted, "hook"]), "timeout": 3}
    for tool, file, handler in (("claude", root / ".claude" / "settings.local.json", claude), ("codex", root / ".codex" / "hooks.json", codex)):
        try:
            settings = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
        except ValueError:
            print(f"Skipped {file}: it isn't valid JSON. Repair it and run this again.")
            continue
        hooks = settings.setdefault("hooks", {})
        for event in EVENTS[tool]:
            others = [g for g in hooks.get(event, []) if HERE.name not in json.dumps(g)]
            matcher = {"matcher": AGENT_TOOLS[tool]} if "ToolUse" in event else {}
            ours = [{**matcher, "hooks": [handler]}] if wanted else []
            hooks[event] = others + ours
            if not hooks[event]:
                del hooks[event]
        if not hooks:
            del settings["hooks"]
        if settings or file.exists():
            file.parent.mkdir(exist_ok=True)
            file.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
            print(f"{'Added to' if wanted else 'Removed from'} {file}")
    if wanted:
        print("Restart open sessions. In Codex, type /hooks once and trust the new hooks.")
        print("Both files hold paths of this computer, so keep them out of git.")


def main():
    word, root = (sys.argv[1:] or ["page"])[0], project()
    if word == "hook":  # never get in an agent's way: no output, no error, whatever happens
        try:
            event = json.loads(sys.stdin.buffer.read().decode("utf-8"))
            if root:
                hook(event, agents_folder(root))
        except Exception:
            pass
        return
    if not root:
        sys.exit("No PROJECT_TREE.md here or in the folders above.")
    if word in ("install", "remove"):
        connect(root, word == "install")
    elif word == "page":
        serve(root)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
