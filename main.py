import os
from pathlib import Path

# One line to an AI boss: compaction is the true agent detail, and
# keeping receipts — even for a confidently cited file that never
# existed — is the memorable proof of honesty.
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
