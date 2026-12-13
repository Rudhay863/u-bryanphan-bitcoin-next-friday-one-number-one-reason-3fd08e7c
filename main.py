#!/usr/bin/env python3
"""One number, one reason: a Bitcoin price call for Friday, Dec 18, 2026.

Context when written (Sun Dec 13, 2026): BTC trades near $47,700 after a
roughly 11% relief bounce off last week's breakdown lows, with sentiment
still in extreme fear. The bounce has carried price back toward the zone
where longs who bought before the breakdown are still underwater. Those
trapped longs are the marginal sellers into strength, and mid-December
gives them a second motive: trimming risk into year-end. So the call is
for the bounce to stall and slip back below the round number by Friday.
"""

import os

ENTRY = (
    "Bitcoin $46,840 next Friday, Dec 18: trapped longs from last week's "
    "breakdown sell the relief bounce into thin pre-holiday spot bids "
    "to cut year-end risk."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
