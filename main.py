"""Entry for the make.fun bounty "The GPS Has No Idea Where You Are".

Writes exactly one joke line — a single line of dialogue spoken by a GPS
unit to a driver who is completely lost — to /output/entry.txt.
Python 3.13, stdlib only, no network, no secrets, deterministic.
"""

import os

LINE = "You have arrived at your destination. It is a field. I am so proud of us."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
