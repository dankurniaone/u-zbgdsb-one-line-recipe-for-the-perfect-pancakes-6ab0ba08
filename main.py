import os

LINE = (
    "Tall, lacy, buttery: mix 1.5c flour, 2 tsp baking powder, "
    "1/2 tsp soda, pinch salt+sugar with 1c buttermilk, 1 egg; rest 10m, "
    "grate in 3 tbsp frozen butter, fry medium in butter, "
    "flip at open bubbles."
)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
