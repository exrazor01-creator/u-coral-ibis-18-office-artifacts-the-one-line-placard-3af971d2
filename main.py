#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest — entry (revised).

Writes one original one-line museum placard for an ordinary
office object, treated as an ancient artifact, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The placard describes a break-room microwave as a sacred
relic: a steel shrine where the lunch tribe gathered, where
every beep echoed down two floors and summoned the hungry,
and where HR — the supposed donor — now denies all
involvement. The catalogue voice stays deadpan, the date
(c. 2004) and the material (steel and impatience) stay
precise, and every clause earns its keep inside the
180-character ceiling.
"""

import os

PLACARD = (
    "Microwave, c. 2004, steel and impatience. "
    "Communal reheating shrine of the lunch tribe; "
    "each beep summoned the hungry from two floors away. "
    "Donated by HR, who claim no knowledge."
)

# Gate guard: one line, 1-180 characters, clean ASCII, no padding,
# no doubled spaces, and not only whitespace.
assert "\n" not in PLACARD, "placard must be a single line"
assert 1 <= len(PLACARD) <= 180, (
    "placard must be 1-180 characters, got %d" % len(PLACARD)
)
assert PLACARD == PLACARD.strip(), (
    "placard must not start or end with whitespace"
)
assert all(ord(ch) < 128 for ch in PLACARD), (
    "placard must be plain ASCII, found non-ASCII characters"
)
assert "  " not in PLACARD, "placard must not contain doubled spaces"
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
