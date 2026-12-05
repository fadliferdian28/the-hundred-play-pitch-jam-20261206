"""JARLIGHT — a one-pitch game entry for make.fun's Hundred-Play Pitch Jam.

Writes the four-line pitch to entry.txt inside the output directory given
by MAKEFUN_OUTPUT_DIR (falling back to /output when that variable is unset).
Standard library only, no network, and the same bytes on every run.
"""

import os

PITCH = (
    "JARLIGHT\n"
    "You are a retired storm-chaser who bottles lightning in jam jars on a "
    "leaking rooftop, and every bolt you catch is a different colour of "
    "weather you can keep, trade, or set free.\n"
    "In the first thirty seconds a storm rolls over your roof, you sprint "
    "between copper rods with an empty jar, and when lightning strikes you "
    "raise the jar at the exact flash to trap the bolt before it grounds.\n"
    "Every storm brews a new lightning pattern, jarred bolts combine into "
    "weathers no forecast has named, and the rarest ball lightning only "
    "appears when you free ten bolts in a row, so each run is a new sky "
    "to chase.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
