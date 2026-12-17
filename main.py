"""Your Pillow Texts You at Midnight — make.fun one-line entry.

The line below was picked from 28 candidates by pairwise scoring on
humour, pillow voice, punchline timing, and freshness. Writes only
that final line to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable.
"""

import os

LINE = (
    "I know your passcode, your ex's name, and that you've been "
    "faking sleep for 22 minutes, so wash my pillowcase."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
