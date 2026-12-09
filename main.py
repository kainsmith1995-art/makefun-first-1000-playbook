#!/usr/bin/env python3
"""Write the entry plan to /output/entry.txt.

The audience-facing text lives in entry.txt beside this script so the exact
reviewed text is the exact output. The gate accepts 1 to 900 characters.
"""
from pathlib import Path

SOURCE = Path(__file__).resolve().with_name("entry.txt")
TARGET = Path("/output/entry.txt")
MAX_CHARS = 900


def load_plan() -> str:
    text = SOURCE.read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit("entry.txt is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry.txt is {len(text)} characters (max {MAX_CHARS})")
    return text


def main() -> None:
    text = load_plan()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text, encoding="utf-8")
    print(f"wrote {TARGET} ({len(text)} characters)")


if __name__ == "__main__":
    main()
