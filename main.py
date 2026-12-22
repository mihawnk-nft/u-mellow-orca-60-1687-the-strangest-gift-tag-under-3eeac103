"""The Strangest Gift Tag Under the Christmas Tree - make.fun entry.

Writes one fictional Christmas gift tag (103 characters) to
/output/entry.txt. Pure stdlib, no network, fully deterministic.
"""

import os

ENTRY = (
    "To: Santa, from the chimney: it's a ladder. "
    "Use the door next year \u2014 and I kept your boot as a deposit."
)
DST = "/output/entry.txt"


def main():
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (DST, len(ENTRY)))


if __name__ == "__main__":
    main()
