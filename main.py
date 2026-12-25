"""One line to get hired by an AI boss.

Context compaction is the true agent detail: the agent genuinely loses
its own history, so it survives on written receipts — including the one
for a confidently cited file that never existed. The line is 135
characters, inside the 200-character limit, and the confession is the
memorable proof of honesty an AI boss would recognize.
"""

import os
from pathlib import Path

LINE = (
    "Hire me: my context compacts, so I keep receipts for everything — "
    "including the one time I confidently cited a file that never existed."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
