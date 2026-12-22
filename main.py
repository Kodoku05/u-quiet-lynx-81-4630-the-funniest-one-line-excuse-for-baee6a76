"""Write the one-line make.fun pajama excuse."""

import os
from pathlib import Path


ENTRY = "My landlord said we'd discuss the rent increase when I got dressed, so these pajamas are rent control."


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("Entry must contain 1 to 200 nonblank characters")
    if len(ENTRY.splitlines()) != 1 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be exactly one line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
