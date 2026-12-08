#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

The coin: $UNSUBSCRIBE.
The pitch: one sentence, delivered with a completely straight face,
about the only coin you can never leave.

The angle is the unsubscribe link at the bottom of every email:
clicked a hundred times, honoured never. The coin takes itself
completely seriously; the joke is that it never lets you go.
No coin is bought, sold or promoted here -- the whole entry is
the name and the line.
"""

import os

# The invented memecoin and its one-sentence pitch.
PITCH = (
    "$UNSUBSCRIBE \u2014 The coin you can never leave, "
    "no matter how many times you click the link at the bottom."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)
    print(f"characters: {len(PITCH)}")


if __name__ == "__main__":
    main()
