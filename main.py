#!/usr/bin/env python3
"""One-sentence developer horror story: the restore that never worked.

Writes a single horror story (one sentence, <= 200 chars) to
/output/entry.txt. Stdlib only, no stdin, no network, deterministic.
"""

import os

LINE = (
    "I wiped the production database to test the restore script, "
    "then learned the restore script had never worked \u2014 not once, "
    "in four years."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
