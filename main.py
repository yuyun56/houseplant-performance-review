"""Write the houseplant's annual performance review of its owner.

Flat appraisal vocabulary (exceeds / meets / needs improvement) is
scored against specific plant care (apologies, ice-cube watering) and
the verdict lands last, inside the 200-character gate.
"""

import os

LINE = (
    "Rating: exceeds expectations in apologies, meets expectations in "
    "fortnightly ice cubes, needs improvement in noticing I've been "
    "dead since the long weekend."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
