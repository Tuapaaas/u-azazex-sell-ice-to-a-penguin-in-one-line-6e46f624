"""Sell Ice to a Penguin in One Line.

Writes one original sales pitch (1-199 chars, per the gate) to /output/entry.txt.
"""
import os

LINE = (
    "Why waddle to the floe when the floe comes to you? "
    "Hand-chipped from a 10,000-year-old glacier, cubed, bagged, "
    "and the first cube is free — it even comes with a tiny umbrella."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
