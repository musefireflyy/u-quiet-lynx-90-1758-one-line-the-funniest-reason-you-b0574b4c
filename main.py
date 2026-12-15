"""Entry for: One Line: The Funniest Reason You Are Running Late Today.

Writes the one-line excuse to /output/entry.txt, as the kit requires.
"""

import os

# Tightened on a second read: the parrot answering in my own voice makes
# the excuse self-incriminating, which is the part that lands.
EXCUSE = (
    "My neighbor's parrot learned my alarm and kept snoozing it in my "
    "own voice, so technically I told myself to stay in bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
