"""Your Houseplant Writes Your Performance Review.

Writes exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "Overall rating: Needs Improvement - strong verbal encouragement "
    "and excellent window placement, but watering remains aspirational "
    "and Q3 leaf retention fell materially below target."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
