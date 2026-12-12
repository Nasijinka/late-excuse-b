"""A different late excuse: social, not logistical (200 chars max).

Where a stock entry blames transport, this one blames manners. The
speaker waved back at a stranger's wave, committed fully, and then
paid for it with a detour. Drafts about keys in a "safe place" and a
phone's leave-now alert were dropped as too familiar; the mistaken
wave is small, human and slightly shameful, which is why it lands.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — I waved back at someone who wasn't waving at "
    "me, committed with both hands, then took the long way round the "
    "block so neither of us had to live with it."
)
LIMIT = 200


def write_entry() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= LIMIT:
        raise ValueError("entry must be a single line within the limit")
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
    print(LINE)
    print(f"({len(LINE)} characters)")
