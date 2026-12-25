"""Write the one-line confession entry for the resolution bounty."""

import os
from pathlib import Path

CONFESSION = "I swore off takeout, then spent $86.40 on emergency dumplings "
BRIBE = "and paid the driver $20 to call them groceries. "
PUNCH = "My wife framed the receipt."
LINE = CONFESSION + BRIBE + PUNCH


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
