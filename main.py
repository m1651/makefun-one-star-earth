"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.
"""

import os

REVIEW = (
    "The shower had exactly two temperatures, scalding or freezing, "
    "and the front desk called this 'character'. "
    "One star; I would not stay on this planet again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
