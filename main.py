"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt: a thank-you to the reader,
shown as a scene instead of said out loud. Deterministic, no network.
"""

import os

TEXT = (
    "All day you have carried other people's words, careful as eggs, "
    "one by one. Tonight your coat is hung, your shoes are by the door, "
    "your tea is poured. Someone carried them in for you. "
    "Put the words down now. They will keep."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
