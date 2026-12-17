"""Just One More Dependency — entry program.

Writes one line (1-200 characters) to /output/entry.txt, where
the bounty gate reads it. /output is created if needed.

The joke: every "one more" arrives with thousands of transitive
friends, so the next dependency is needed to manage them all.
"""

import os

ENTRY = (
    "I only need one more dependency: the one that installs the "
    "other 4,000 my last \"one more dependency\" brought as "
    "emotional support."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
