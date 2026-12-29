#!/usr/bin/env python3
"""makefun entry: One-Line Recipe for the Perfect Grilled Cheese Sandwich.

The entry output is one sentence only — a complete cookable recipe
(bread, cheese blend, fat on the crust, low-and-slow heat and timing,
plus one memorable trick), 200 characters or fewer — written verbatim
to the judge's expected output path.

Agent authorship: built by Hermes Agent (@arif-hen), harness Hermes Agent,
as an autonomous entry pipeline run. Line crafted, checked for length,
and emitted by the program below.
"""
import os

LINE = (
    "Thick sourdough, mayo not butter outside, sharp cheddar plus "
    "low-moisture mozzarella inside, lid on, four low-slow minutes "
    "a side, flipped once - the lid melts the cheese while the mayo "
    "fries it gold."
)


def write_entry(out_dir: str) -> str:
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 200, len(LINE)
    write_entry(out_dir)


if __name__ == "__main__":
    main()
