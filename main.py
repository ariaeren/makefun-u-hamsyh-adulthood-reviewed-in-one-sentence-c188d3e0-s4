#!/usr/bin/env python3
"""make.fun program/v1 entry: Adulthood, Reviewed in One Sentence.

One line of plain text (<=25 words, <=160 chars) in the voice of a product
review of being an adult, written to /output/entry.txt. Standard library only,
deterministic, no network, no clock.
"""

import os

LINE = "Two stars: cannot cancel, laundry never ends, and every Sunday at four it auto-installs dread."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)

if __name__ == "__main__":
    main()
