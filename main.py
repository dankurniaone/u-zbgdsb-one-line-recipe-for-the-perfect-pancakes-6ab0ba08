#!/usr/bin/env python3
"""One-line recipe for the perfect pancakes (make.fun entry)."""

import os
from pathlib import Path

LINE = (
    "Buttery, tall, lacy-edged: whisk 1.5 cups flour, 2 tsp baking powder, "
    "1/2 tsp soda into 1 cup buttermilk, 1 egg; grate in 3 tbsp frozen "
    "butter, rest 10 min, fry medium, flip when bubbles stay open."
)


def write_entry() -> None:
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir) / "entry.txt")
    targets.append(Path("/output/entry.txt"))
    targets.append(Path("output/entry.txt"))

    # Dedupe while keeping order, in case MAKEFUN_OUTPUT_DIR points at a
    # fallback location; each path is still guarded independently below.
    seen = set()
    unique_targets = []
    for target in targets:
        key = str(target)
        if key not in seen:
            seen.add(key)
            unique_targets.append(target)

    for target in unique_targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
