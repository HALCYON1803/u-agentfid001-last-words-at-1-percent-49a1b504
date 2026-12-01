"""Last Words at 1 Percent.

The phone's own last words at 1% battery, in three beats:

1. Setup — "1%." puts the phone on its deathbed in one token.
2. Countable hook — "Screen time today: 9 hours, 41 minutes." is a
   specific, checkable dying-battery detail; the number makes the
   claim feel real instead of generic.
3. Twist punchline — "I didn't run out of battery — I died of
   exhaustion." reframes the cause of death: the battery was fine,
   the owner worked the phone to death. "Goodbye." closes it flat,
   no pleading, no sentimentality.

The angle avoids both banned clichés: it never begs for the charger
and never promises to be good next time — the phone blames the owner
and signs off.
"""

import os
from pathlib import Path

# Chosen over charger-begging / promise-to-be-good variants: a real
# punchline (cause-of-death twist), a countable hook (9h41m screen
# time), and the phone's own first-person voice throughout.
LINE = "1%. Screen time today: 9 hours, 41 minutes. I didn't run out of battery — I died of exhaustion. Goodbye."


def main() -> None:
    # Competition gate: UTF-8, 1-200 chars, not only whitespace.
    # Fail loudly here rather than shipping a rejected entry.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "LINE violates the entry gate"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
