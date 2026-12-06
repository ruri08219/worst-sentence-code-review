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
    # Write via a temp file and replace, so entry.txt always lands with
    # mode 0644 no matter the caller's umask.
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(tmp, 0o644)
    os.replace(tmp, out)
    print(f"wrote {out} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
