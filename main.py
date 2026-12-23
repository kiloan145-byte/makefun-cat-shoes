"""Cat Shoes: one funny line.

Writes a single line (under 160 characters) excusing being late because
the cat sat on the shoes, to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting
to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "Sorry I'm late — my cat claimed my warm shoes, gave me the "
    "unblinking landlord stare, and this meeting starts when she blinks."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159 and LINE.strip() and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
