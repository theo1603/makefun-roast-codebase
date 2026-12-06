#!/usr/bin/env python3
"""Write a one-line roast of a messy codebase to /output/entry.txt.

Candidates considered:
- utils_final_v2_REAL.py imports utils_final_v2.py to avoid fixing utils.py,
  so our architecture is just three apologies stacked in a trench coat.
- Our README says "simple, modular" above a 4,000-line function that parses
  dates, sends email, and somehow knows my home address.
- Config lives in four places and they disagree, so production is just the
  fifth opinion, with users.
- The main function is 4,000 lines because every bug fix since 2019 was
  afraid to start a new file.
"""

import os
from pathlib import Path

LINE = (
    "Every test in test_main.py has been commented out since 2021, "
    "so CI is green the way a corpse is quiet."
)


def main() -> None:
    output = Path(
        os.environ.get("OUTPUT_PATH")
        or os.environ.get("ENTRY_OUTPUT")
        or "/output/entry.txt"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
