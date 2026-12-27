#!/usr/bin/env python3
"""Count-check a furniture assembly plan.  Usage: python3 check_plan.py plan.json

Finds the misprints that counting can find: boards placed too often or never,
hardware that runs out, pins without locks, lookalike screws, odd step numbers.
Exit code 1 if something needs a look, 0 if the counts agree. Standard library only.
"""
import json
import re
import sys
from collections import Counter
from itertools import combinations


def size(text):
    """'M4 x 16 mm' -> (4.0, 16.0); '15 mm' -> (15.0, None); None if there is no size."""
    m = re.search(r"(\d+(?:\.\d+)?)(?:\s*[x×*]\s*(\d+(?:\.\d+)?))?", text or "")
    return (float(m[1]), float(m[2]) if m[2] else None) if m else None


def check(plan):
    problems, notes = [], []
    boards = {str(k): v for k, v in plan.get("boards", {}).items()}
    hardware = plan.get("hardware", {})
    steps = plan.get("steps", [])
    placed, used, where, last = Counter(), Counter(), {}, None

    for s in steps:
        n = s.get("step")
        if isinstance(n, int):
            if last is not None and n != last + 1:
                problems.append(f"Step {n} comes after step {last}. Repeated or skipped number?")
            last = n
        for b, count in s.get("boards", {}).items():
            placed[str(b)] += count
            where.setdefault(str(b), []).append(n)
        for h, count in s.get("hardware", {}).items():
            used[h] += count
        for b in s.get("onto", []):
            if not placed[str(b)]:
                problems.append(f"Step {n} attaches something to board {b}, but {b} isn't there yet.")

    for b in sorted(set(boards) | set(placed), key=lambda x: (len(x), x)):
        have, need = boards.get(b, 0), placed[b]
        if b not in boards:
            problems.append(f"Board {b} is used in step {where[b]} but isn't in the parts list.")
        elif need > have:
            problems.append(f"Board {b}: the list has {have}, the steps place {need} (steps {where[b]}).")
        elif need < have:
            seen = f"only {need} placed (steps {where[b]})" if need else "never placed"
            problems.append(f"Board {b}: the list has {have}, {seen}.")

    for h in sorted(set(hardware) | set(used)):
        if h not in hardware:
            problems.append(f"Hardware {h} is used but isn't in the hardware list.")
            continue
        if hardware[h].get("tool"):
            continue
        have, need = hardware[h].get("supplied", 0), used[h]
        if need > have:
            problems.append(f"Hardware {h}: {have} supplied, {need} needed.")
        elif need == 0:
            problems.append(f"Hardware {h}: {have} supplied, never used.")
        elif need == have:
            notes.append(f"{h}: {need} needed, {have} supplied. No spares.")
        else:
            notes.append(f"{h}: {need} needed, expect {have - need} left over.")

    for a, b in plan.get("pairs", []):
        if used[a] != used[b]:
            problems.append(
                f"{a} and {b} work in pairs, but the steps use {used[a]} {a} and {used[b]} {b}. "
                f"Look for a joint drawn two different ways."
            )

    sized = {h: size(v.get("size")) for h, v in hardware.items()}
    for a, b in combinations(sorted(h for h in sized if sized[h]), 2):
        (d1, l1), (d2, l2) = sized[a], sized[b]
        if (l1 is None) != (l2 is None):
            continue
        alike = abs(d1 - d2) <= 3 if l1 is None else abs(d1 - d2) <= 0.6 and abs(l1 - l2) <= 3
        if alike:
            notes.append(f"{a} ({hardware[a]['size']}) and {b} ({hardware[b]['size']}) look alike. Keep them apart.")
    return problems, notes


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            plan = json.load(f)
    except (OSError, ValueError) as e:
        sys.exit(f"Can't read the plan: {e}")
    problems, notes = check(plan)
    print(f"LOOK INTO ({len(problems)})")
    print("\n".join("  - " + p for p in problems) or "  Nothing. The counts agree.")
    print(f"\nTELL THE PERSON ({len(notes)})")
    print("\n".join("  - " + n for n in notes) or "  Nothing.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
