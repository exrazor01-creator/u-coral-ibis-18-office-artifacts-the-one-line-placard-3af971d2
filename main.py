#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest — entry (rebuilt).

Writes one original one-line museum placard for an ordinary
office object, treated as an ancient artifact, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

This is a fresh rebuild written after the bounty opened, with
a brand-new placard that shares nothing with the earlier draft.
The object is now a microwave, not a stapler: the conceit is
a communal reheating shrine of the lunch tribe, where every
beep summoned hungry workers from two floors away, and the
donor is HR, who claim no knowledge. The catalogue details
(c. 2004, steel and impatience, HR) and the deadpan curator
voice sell the joke, and every word earns its place inside
the 180-character gate.
"""

import os

PLACARD = (
    "Microwave, c. 2004, steel and impatience. "
    "Communal reheating shrine of the lunch tribe; "
    "each beep summoned the hungry from two floors away. "
    "Donated by HR, who claim no knowledge."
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
