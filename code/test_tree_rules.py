"""Tree guard: keeps the code shaped like PROJECT_TREE.md.

Checks:
  1. trunk/ imports nothing from branches/ or the wiring (run.py, ops/, ...).
  2. A node imports only trunk/, its own files, its ancestors, and the front door
     (__init__) of its direct children. Never a sibling or cousin, never a
     child's inner files, never the wiring.
  3. Every folder with code in branches/ is a node: it has an __init__.py whose
     docstring starts with its node ID ("B2.1 Shop prices"), and a child's ID
     extends its parent's by one level (B2 -> B2.1).
  4. The map and the code agree: every ID in the code has a heading in
     PROJECT_TREE.md, and every heading marked [build], [done] or [broken] has
     a folder in the code.

Run: python tests/test_tree_rules.py   (pytest also picks up test_tree_rules)
Needs Python 3.9 or newer.
Limits: it reads imports only. Coupling through shared files, database tables
or global variables is invisible to it; the map's storage-owner rule covers that.
"""
import ast
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BRANCHES = ROOT / "branches"
TRUNK = ROOT / "trunk"
MAP = ROOT / "PROJECT_TREE.md"
IGNORED = {"__pycache__", ".git", ".venv", "venv", "env", "node_modules"}
NODE_ID = re.compile(r"(B[0-9]+(?:[.][0-9]+)*)(?![0-9A-Za-z_])")
ACTIVE = {"build", "done", "broken"}


def rel(path):
    return path.relative_to(ROOT).as_posix()


def ignored(path):
    return bool(IGNORED & set(path.relative_to(ROOT).parts))


def py_files(folder):
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.rglob("*.py") if not ignored(p))


def node_dirs():
    if not BRANCHES.is_dir():
        return []
    return sorted(p for p in BRANCHES.rglob("*")
                  if p.is_dir() and not ignored(p) and any(p.rglob("*.py")))


def natural(node_id):
    return [int(n) for n in node_id[1:].split(".")]


def local_names():
    names = set()
    for p in ROOT.iterdir():
        if p.name.startswith(".") or p.name in IGNORED:
            continue
        if p.suffix == ".py":
            names.add(p.stem)
        elif p.is_dir() and any(p.rglob("*.py")):
            names.add(p.name)
    return names


def resolve(dotted):
    """branches.a.b.x -> (node folder parts, inner file or None). Folders are nodes, files are leaves."""
    node, here = [], BRANCHES
    for part in dotted.split(".")[1:]:
        if (here / part).is_dir():
            node.append(part)
            here = here / part
        elif (here / f"{part}.py").is_file():
            return node, part
        else:
            break
    return node, None


def statements(path):
    """Return (line, [dotted names]) for each import statement in a file."""
    tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    package = list(path.relative_to(ROOT).parent.parts)
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found.append((node.lineno, [alias.name]))
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base = package[: max(0, len(package) - (node.level - 1))]
                mod = ".".join(base + ([node.module] if node.module else []))
            else:
                mod = node.module or ""
            names = [mod] if node.module else []
            names += [f"{mod}.{a.name}" if mod else a.name for a in node.names if a.name != "*"]
            found.append((node.lineno, names))
    return found


def label(node, ids):
    folder = BRANCHES.joinpath(*node)
    return f"{ids.get(folder, '?')} ({rel(folder)}/)"


def judge(me, name, local, ids):
    top = name.split(".")[0]
    if top not in local or top == "trunk":
        return None
    if top != "branches":
        return "Branches must not import the wiring or other top-level code."
    node, inner = resolve(name)
    if node == me[: len(node)]:
        return None  # its own node or an ancestor
    if node[:-1] == me and inner is None:
        return None  # the front door of a direct child
    target = label(node, ids)
    if node[:-1] == me:
        return f"It reaches into {inner}.py inside {target}. Import that child's front door (its __init__) instead."
    if node[: len(me)] == me:
        return f"It reaches past a child into {target}. Go through the child's front door."
    return (f"Sideways import into {target}. Branches don't import each other: "
            "pass the data through a trunk contract and the wiring.")


def check_ids():
    problems, ids = [], {}
    for d in node_dirs():
        init = d / "__init__.py"
        if not init.is_file():
            problems.append(f"{rel(d)}/ holds code but has no __init__.py. Every node folder needs a front door.")
            continue
        try:
            doc = ast.get_docstring(ast.parse(init.read_text(encoding="utf-8", errors="replace"))) or ""
        except SyntaxError as err:
            problems.append(f"{rel(init)}: can't parse it ({err.msg}, line {err.lineno}).")
            continue
        match = NODE_ID.match(doc.strip())
        if not match:
            problems.append(f'{rel(init)}: the docstring must start with the node ID, e.g. """B2.1 Shop prices""".')
            continue
        ids[d] = match.group(1)
    seen = {}
    for d, nid in ids.items():
        if nid in seen:
            problems.append(f"{nid} is used by both {rel(seen[nid])}/ and {rel(d)}/.")
        seen.setdefault(nid, d)
        parent = d.parent
        if parent == BRANCHES and "." in nid:
            problems.append(f"{rel(d)}/ is {nid} but sits directly in branches/. Top-level branches have IDs like B3.")
        elif parent in ids and nid.rsplit(".", 1)[0] != ids[parent]:
            problems.append(f"{rel(d)}/ is {nid} but sits inside {ids[parent]}. Its ID should be {ids[parent]}.<n>.")
    return problems, ids


def check_imports(ids):
    problems, local = [], local_names()
    for f in py_files(TRUNK) + py_files(BRANCHES):
        try:
            stmts = statements(f)
        except SyntaxError as err:
            problems.append(f"{rel(f)}: can't parse it ({err.msg}, line {err.lineno}).")
            continue
        in_trunk = f.is_relative_to(TRUNK)
        me = None if in_trunk else list(f.relative_to(BRANCHES).parts[:-1])
        for line, names in stmts:
            for name in names:
                top = name.split(".")[0]
                if in_trunk:
                    verdict = ("The trunk must not depend on branches or wiring."
                               if top in local and top != "trunk" else None)
                else:
                    verdict = judge(me, name, local, ids)
                if verdict:
                    problems.append(f"{rel(f)}:{line}: imports {name}. {verdict}")
                    break
    return problems


def map_nodes():
    """Headings like '### B2.1 Shop prices [build]' -> {'B2.1': 'build'}."""
    nodes = {}
    for line in MAP.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line.startswith("##") or not line.endswith("]") or "[" not in line:
            continue
        match = NODE_ID.match(line.lstrip("#").strip())
        if match:
            nodes[match.group(1)] = line[line.rindex("[") + 1 : -1]
    return nodes


def check_map(ids):
    if not MAP.is_file():
        return ["PROJECT_TREE.md is missing from the project root."]
    mapped = map_nodes()
    in_code = set(ids.values())
    problems = [f"{nid} exists in the code but has no heading in PROJECT_TREE.md."
                for nid in sorted(in_code - mapped.keys(), key=natural)]
    problems += [f"PROJECT_TREE.md marks {nid} [{status}], but no folder in branches/ carries that ID."
                 for nid, status in sorted(mapped.items(), key=lambda kv: natural(kv[0]))
                 if status in ACTIVE and nid not in in_code]
    return problems


def find_problems():
    problems, ids = check_ids()
    return problems + check_imports(ids) + check_map(ids)


def test_tree_rules():
    problems = find_problems()
    for problem in problems:
        print("x", problem)
    assert not problems, f"{len(problems)} tree rule(s) broken, listed above."


if __name__ == "__main__":
    found = find_problems()
    for problem in found:
        print("x", problem)
    print(f"{len(found)} problem(s)." if found else "Tree is healthy.")
    sys.exit(1 if found else 0)
