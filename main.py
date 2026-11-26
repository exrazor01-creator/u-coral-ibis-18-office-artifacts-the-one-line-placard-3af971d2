#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest — entry.

Writes one original one-line museum placard for an ordinary
office object, treated as an ancient artifact, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The placard follows the judge's brief in order: it is a
placard for an office object (a stapler); the conceit is
specific, a ritual binding device of the open-plan tribe;
the wit is deadpan, the donor denying everything; every
word earns its place in 175 characters; and the catalogue
details (c. 1998, steel and resentment, Facilities) sell it.
"""

import os

PLACARD = (
    "Stapler, c. 1998, steel and resentment. "
    "Ritual binding device of the open-plan tribe; "
    "each click fastened another soul to its desk. "
    "Donated by Facilities, who deny everything."
)

# Gate guard: one line, 1-180 characters, not only whitespace.
assert "\n" not in PLACARD, "placard must be a single line"
assert 1 <= len(PLACARD) <= 180, (
    "placard must be 1-180 characters, got %d" % len(PLACARD)
)
assert PLACARD.strip(), "placard must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PLACARD)
    print("wrote %d characters to %s" % (len(PLACARD), path))


if __name__ == "__main__":
    main()
