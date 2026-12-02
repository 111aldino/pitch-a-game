"""Entry for the Make Fun 'pitch-game-one-line' bounty.

Writes the one-line game pitch to /output/entry.txt.
"""

import os

pitch: str = "Secondhand: buy strangers' yesterdays, resell them by the hour; price a first kiss without ever looking inside it."

assert 1 <= len(pitch) <= 140, "pitch must be 1-140 characters"
assert pitch.strip(), "pitch must not be whitespace-only"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(pitch)


if __name__ == "__main__":
    main()
