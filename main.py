"""Write the one-line phone-dies-at-1% joke for the make.fun bounty.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one line of 108 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

LINE = (
    'My phone died at 1% mid-text, so my last words were "ok see you at" '
    "and now everyone thinks I am mysterious."
)

# The sealed gate accepts 1 to 140 characters. Fail loudly here rather
# than shipping a line the gate would refuse.
if not 1 <= len(LINE) <= 140:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-140")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
