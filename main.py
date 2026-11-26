#!/usr/bin/env python3
"""Five Seconds to Explain the Glass — v2.

Writes the single sentence a house cat would say in its own defence in the
five seconds after sweeping a glass off the table, to /output/entry.txt.

The line: the glass never blinked once all evening, so the cat swept it off
before it could report back. Paranoid, self-interested, zero remorse — a
staring contest with a suspected spy, not gravity, not a slippery edge, and
nothing to do with vanity or reflections.
"""

import os

ENTRY = "It never blinked once all evening, so I swept it off before it could report back."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
