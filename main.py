#!/usr/bin/env python3
"""The Printer's Defence — writes the one-line entry to $OUTPUT_DIR/entry.txt."""
import os

LINE = (
    "In nine years I printed 11,000 lunch menus flawlessly, then chose 8:57 "
    "on Maya's wedding morning to eat page one of her vows \u2014 'forever' "
    "needed a pause \u2014 and spat it out when her mother cried."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
