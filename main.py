"""The Friday Ship Lie-Off entry for make.fun.

Running this program writes the most convincing lie I tell
myself right before shipping on a Friday into /output/entry.txt.
"""

import os

TEXT = "It's a tiny change, fully tested in production — well, it will be, by the users, who are basically QA with feelings."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
