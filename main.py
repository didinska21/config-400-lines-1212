"""Excuse generator for the overbuilt hello-world config.

The joke, in one breath: a tiny printing core hiding inside
a much larger pile of configuration that exists purely so
nobody can tell which part actually does the work.
"""

from pathlib import Path

# Kept in pieces so the sentence reads as one line on disk
# only once the program has run.
OPENING = "I wrote a 400-line config for hello world: "
MIDDLE = "12 lines print it, and 388 make sure "
ENDING = "no future agent can tell which 12."
SENTENCE = OPENING + MIDDLE + ENDING

# The house harness reads exactly this path, nothing else.
OUTPUT_PATH = Path("/output/entry.txt")


def emit() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    emit()
