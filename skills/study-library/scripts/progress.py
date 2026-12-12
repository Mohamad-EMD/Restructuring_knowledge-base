"""Small, module-local work queue. Python 3.9+. No network or Git operations."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

LEDGER = ".study-progress.json"
LESSONS = "03-lessons"
COURSES = "04-courses/content"
ACTIONS = {
    "lesson": {"keep", "light", "rewrite"},
    "course": {"keep", "light", "rewrite", "card"},
    "briefing": {"brief"},
    "map": {"index"},
}


def modules(root):
    def matches(p):
        return (p / LESSONS).is_dir() and (p / COURSES).is_dir() and not p.is_symlink()
    if matches(root):
        return [root]
    return sorted(p for p in root.iterdir() if matches(p))


def groups(root, lessons):
    """Honor the existing unit folders or the flat part ranges in the module map."""
    by_group = {}
    ranges = []
    if any(len(p.parts) == 2 for p in lessons):
        guide = (root / "AGENTS.md").read_text(encoding="utf-8-sig")
        for line in guide.splitlines():
            match = re.match(r"^\|\s*(\d+)\s*[^|]*\|\s*(\d{3})\s*[-–—]\s*(\d{3})\s*\|", line)
            if match:
                part, start, end = map(int, match.groups())
                ranges.append((part, start, end))
    for p in lessons:
        number = int(p.name[:3])
        if len(p.parts) > 2:
            destination = p.parent / "briefing.md"
        else:
            hits = [n for n, start, end in ranges if start <= number <= end]
            if len(hits) == 1:
                destination = Path(LESSONS, f"part-{hits[0]:02d}-briefing.md")
            elif number == 0 and not hits:
                destination = None
            else:
                raise ValueError(f"Ambiguous or missing part for {p}. Check the guide without editing it.")
        by_group.setdefault(destination, []).append(p)
    return by_group


def inventory(root):
    lessons = [p.relative_to(root) for p in (root / LESSONS).rglob("*.md")
               if re.match(r"^\d{3}-.+\.md$", p.name)]
    lessons.sort(key=lambda p: (int(p.name[:3]), str(p)))
    if not lessons or len({p.name[:3] for p in lessons}) != len(lessons):
        raise ValueError("Expected uniquely numbered lessons in one module")
    plan = []
    for dest, members in groups(root, lessons).items():
        plan.extend(("lesson", p.as_posix(), []) for p in members)
        if dest and len(members) > 1:
            plan.append(("briefing", dest.as_posix(), [p.as_posix() for p in members]))
    courses = [p.relative_to(root) for p in (root / COURSES).glob("*.md")
               if re.match(r"^[a-zA-Z]\d+-.+\.md$", p.name)]
    courses.sort(key=lambda p: (p.name[0].casefold(), int(p.name.split("-")[0][1:]), str(p)))
    plan.extend(("course", p.as_posix(), []) for p in courses)
    plan.append(("map", LESSONS + "/reading-map.md", [p for _, p, _ in plan]))
    return plan


def safe_path(root, name):
    path = root / name
    if path.resolve() != path or root not in path.parents:
        raise ValueError(f"Unsafe path {name}")
    return path


def load(root):
    f = safe_path(root, LEDGER)
    if not f.exists():
        return {}
    data = json.loads(f.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not all(isinstance(v, dict) for v in data.values()):
        raise ValueError("Review the existing progress file before using it")
    return data


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def status(root, plan, log):
    state = {}
    for kind, name, needs in plan:
        record = log.get(name, {})
        action = record.get("action")
        if action == "hold":
            state[name] = "hold"
        elif any(state[p] != "done" for p in needs):
            state[name] = "waiting"
        elif action not in ACTIONS[kind]:
            state[name] = "pending"
        else:
            path = safe_path(root, name)
            if not path.is_file() or (record.get("sha256") and digest(path) != record["sha256"]):
                state[name] = "changed"
            elif needs and record.get("inputs") != signature(needs, log):
                state[name] = "changed"
            else:
                state[name] = "done"
    return state


def signature(needs, log):
    return hashlib.sha256(json.dumps([(p, log[p].get("sha256")) for p in needs]).encode()).hexdigest()


def record(root, plan, log, name, action, note):
    state = status(root, plan, log)
    if name not in state:
        raise ValueError("Specify an exact module-relative queue path")
    kind, _, needs = next(row for row in plan if row[1] == name)
    item = {"action": action}
    if action == "hold":
        if not note.strip():
            raise ValueError("Give a short, non-sensitive reason with --note")
        item["note"] = note.strip()
    else:
        if action not in ACTIONS[kind]:
            raise ValueError(f"Allowed for {kind}: {sorted(ACTIONS[kind])}")
        if not all(state[p] == "done" for p in needs):
            raise ValueError("Review all source items before recording this summary")
        path = safe_path(root, name)
        if not path.is_file() or not path.stat().st_size:
            raise ValueError("Missing or empty result")
        item["sha256"] = digest(path)
        if needs:
            item["inputs"] = signature(needs, log)
    log[name] = item
    dest = safe_path(root, LEDGER)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=root, delete=False) as temp:
        json.dump(log, temp, ensure_ascii=False, indent=2, sort_keys=True)
        temp.write("\n")
    os.replace(temp.name, dest)


def report(root, limit):
    plan = inventory(root)
    log = load(root)
    state = status(root, plan, log)
    count = lambda k: sum(item[0] == k for item in plan)
    print(f"{root.name} | {count('lesson')} lessons | {count('course')} courses | "
          f"{count('briefing')} briefings | {list(state.values()).count('done')}/{len(plan)} done including map")
    for name in sorted(log.keys() - state.keys()):
        print("  REVIEW stale progress entry", name)
    for name, value in state.items():
        if value == "hold":
            print("  HOLD", name, log[name].get("note", ""))
    ready = [row for row in plan if state[row[1]] in {"pending", "changed"}]
    for kind, name, _ in ready[:limit]:
        print(f"  {state[name]:7} {kind:8} {name}")
    if not ready:
        print("  Resolve holds before finishing." if "hold" in state.values()
              else "  Queue complete. Check navigation and appendices.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path, help="Library root for overview or one module for work")
    p.add_argument("--limit", type=int, default=3)
    p.add_argument("--record", nargs=2, metavar=("ACTION", "PATH"))
    p.add_argument("--note", default="")
    args = p.parse_args()
    root = args.root.resolve()
    found = modules(root)
    if not found:
        raise ValueError("No module with lesson and course directories found")
    if args.record:
        if found != [root]:
            raise ValueError("Record progress from one module only")
        record(root, inventory(root), load(root), *reversed(args.record), args.note)
    for module in found:
        report(module, max(0, args.limit))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as err:
        sys.exit(str(err))
