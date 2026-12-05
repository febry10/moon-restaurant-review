"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if the diner
had just eaten there, to ``entry.txt``.

The sentence turns on one comic idea — in lunar gravity the soup will not
stay on the spoon — and carries a dry critic's verdict (three stars),
a complaint (the soup escaped and was never seen again), concrete
Moon-only detail (a silent grey crater for a dining room, a $180
consommé that orbits the table), and a recommendation at the close
(come for the crater, skip the soup).

Deterministic: the output is a fixed string, byte-identical on every run.
Standard library only; no network, no randomness, no file reads.

Usage:
    python3 main.py
    # writes $OUTPUT_DIR/entry.txt (default /output)
"""

import os
import sys

ENTRY = (
    "The $180 consommé left my spoon, orbited the table, and was never "
    "seen again — three stars anyway, because the dining room is a silent "
    "grey crater where your dinner leaves before you do, so come for the "
    "crater and skip the soup."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
