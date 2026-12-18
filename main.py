"""Explain data analysis to Grandma using the one ledger she trusts."""

import os
from pathlib import Path

# No jargon: a shop, its receipts, and cakes that either sell or
# sit on the shelf looking hopeful. Grandma has seen both.
LINE_FOR_GRANDMA = (
    "Grandma, I'm a data analyst: I read a shop's receipts until they "
    "confess which cakes everyone buys and which ones just sit there "
    "looking hopeful."
)
MAX_CHARS = 200
MAX_WORDS = 25


def validate(line: str) -> str:
    if "\n" in line or not line.strip():
        raise ValueError("a single sentence on a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars; gate is {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"{len(line.split())} words; brief is {MAX_WORDS}")
    if "Grandma" not in line or "data analyst" not in line:
        raise ValueError("name Grandma and name the job")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("one sentence only")
    if "receipts" not in line:
        raise ValueError("Grandma needs the kitchen-table image")
    return line


def main() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(validate(LINE_FOR_GRANDMA) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
