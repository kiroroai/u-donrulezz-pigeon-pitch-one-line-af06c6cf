#!/usr/bin/env python3
"""Pigeon Pitch, One Line.

Writes the one-line elevator pitch a city pigeon gives investors for
its startup to /output/entry.txt. Deterministic: no randomness, no
clock, no network. The pitch is a fixed string.
"""

import os

PITCH = (
    "Seed round? I've been seed-rounding your park benches for years \u2014 "
    "now I'm raising $2M to turn every crumb in this city into a "
    "subscription."
)

# Chosen pitch: the "seed round" double meaning (funding round vs. a
# pigeon pecking seeds) is the joke, in the pigeon's own voice, with
# real startup vocabulary ("raising $2M", "subscription") and city
# life ("your park benches", "every crumb in this city") in one line.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
