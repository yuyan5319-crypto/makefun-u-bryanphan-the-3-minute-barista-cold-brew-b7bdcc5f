"""Write one cold brew concentrate recipe (<=180 chars) to the output dir."""

import os

RECIPE = (
    "100g coarse coffee (sea-salt grind) + 800g cold water (1:8) in jar; "
    "stir 10s, lid, steep 16h room temp. Strain: paper filter. "
    "Dilute 1:1 water/milk. Secret: never squeeze grounds."
)


def main() -> None:
    # Gate self-check: 1..180 characters, not only whitespace.
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    # Read back and confirm what landed on disk matches the gate.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == RECIPE and 1 <= len(written) <= 180


if __name__ == "__main__":
    main()
