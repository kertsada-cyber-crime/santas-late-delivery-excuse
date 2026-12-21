"""Santa's Late Delivery Excuse — make.fun entry.

Writes one line (109 characters): the funniest excuse Santa can give
for a late Christmas delivery. Standard library only; deterministic
output. The em dash in the line is a single character.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I got stuck in your chimney, ate your cookies "
    "to survive, and now I'm too full to climb out."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text and 1 <= len(text) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)


if __name__ == "__main__":
    main()
