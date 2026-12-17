"""Write one self-incriminating bug-report subject line to /output/entry.txt.

The joke is built to land in one breath for a non-technical reader: the
reporter complains that their password is visible in plain text, and only
the last three words reveal they keep typing it into the username box.
"""

import os

# Revision after a read-aloud test: dropped the "BUG:" prefix (the subject
# line reads faster without it) and added "again" -- he has done this
# before, reported it before, and still has not noticed.
LINE = "My password shows in plain text every time I type it into the username box again"


def main() -> None:
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
