import os

LINE = (
    "Nutty, tangy, tall: stir 2c flour, 2T sugar, 2t baking powder, "
    "½t soda, ½t salt, 1¾c buttermilk, 1 yolk, 3T brown butter; "
    "rest 10 min, fold whipped white, fry medium-low, "
    "flip when bubbles stay open."
)


def output_paths():
    paths = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.insert(0, os.path.join(out_dir, "entry.txt"))
    return paths


def write_entry():
    assert 1 <= len(LINE) <= 200
    assert LINE.endswith(".") and LINE.count(".") == 1
    for path in output_paths():
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    write_entry()
