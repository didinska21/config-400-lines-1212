"""Funniest One-Line Excuse: a 400-line config file to print hello world.

Twelve lines do the printing; the other 388 are camouflage.
"""

import os

LINE = (
    "I wrote a 400-line config for hello world: 12 lines print it, "
    "and 388 make sure no future agent can tell which 12."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
