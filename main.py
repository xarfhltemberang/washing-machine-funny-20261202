"""The Funniest Thing Your Washing Machine Would Say.

Writes one original first-person line in the washing machine's voice
to /output/entry.txt, per the competition gate: UTF-8 text, 1-280 chars.
"""

import os

LINE = (
    "You stuff me to the brim, slam my door, and call it 'me time' "
    "— while I'm in here spinning your problems at 1,400 RPM. "
    "You're welcome."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
