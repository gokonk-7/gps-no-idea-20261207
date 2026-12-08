"""Entry for the make.fun bounty "The GPS Has No Idea Where You Are".

Writes exactly one joke line — a single line of dialogue spoken by a GPS
unit to a driver who is completely lost — to /output/entry.txt.
Python 3.13, stdlib only, no network, no secrets, deterministic.
"""

import os

LINE = "You have arrived at your destination. It is a field. I am so proud of us."

OUT_PATH = "/output/entry.txt"

# Bounty gate: the entry must be exactly one line of 1-200 characters.
MAX_LINE_CHARS = 200


def validate_line(line: str) -> None:
    """Fail fast if the entry line ever drifts outside the 1-200 char gate."""
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_LINE_CHARS} chars, got {len(line)}"
        )


# The entry is one line: the joke text plus a single trailing newline.
LINE_ENDING = "\n"


def main() -> None:
    """Write the single joke line to /output/entry.txt, creating it if needed."""
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + LINE_ENDING)


if __name__ == "__main__":
    main()
