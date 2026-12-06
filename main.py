#!/usr/bin/env python3
"""Write the entry: the single worst sentence in a code review.

The program writes one line to /output/entry.txt — the line itself, with
no setup or explanation: the reviewer's own words, one breath across a desk.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "You approved your own pull request, merged it yourself, and the only "
    "test that caught it was the one you wrote to prove it worked."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
