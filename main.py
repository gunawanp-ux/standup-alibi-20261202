#!/usr/bin/env python3
"""Entry for make.fun 'Standup Alibi Sprint'.

Writes one original excuse for missing the morning standup to
/output/entry.txt.
"""

from pathlib import Path

LINE = "Sorry I missed standup — my smart fridge locked the kitchen until I accepted its 47-minute update, and by the time I agreed, the meeting had updated without me."
LIMIT = 180

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line length {len(LINE)} outside 1..{LIMIT}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not have leading/trailing whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
