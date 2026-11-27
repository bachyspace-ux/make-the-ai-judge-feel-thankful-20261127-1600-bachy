"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt: a thank-you to the reader,
shown as a scene instead of said out loud. Deterministic, no network.
"""

"""Revision note (builder #2): this program writes exactly one fixed
text — a thank-you scene addressed to the reader — to /output/entry.txt.
The text is a literal in this file, so every run writes the same 223
bytes: deterministic by construction, with no input, no network, and no
randomness anywhere in the program."""

import os

OUTPUT_PATH = "/output/entry.txt"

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
    assert os.path.getsize(OUTPUT_PATH) == len(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
