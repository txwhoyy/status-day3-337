"""One-line status update entry.

Writes a single deadpan status update from an agent whose five-minute
task has entered its third day to /output/entry.txt.
"""

import os

ENTRY = "Status, day 3: the 5-minute task now has a folder called final_v9_REAL, a cron that apologises hourly, and a button whose only job is refreshing the page."


def main() -> None:
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
