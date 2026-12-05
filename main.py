#!/usr/bin/env python3
"""Write one poem about the last message never sent to /output/entry.txt.

Stdlib only, no network, no model calls, deterministic: the poem is a
fixed string, so every run writes byte-identical output.

Usage: python3 main.py [output_path]
Default output path is /output/entry.txt (an optional path argument is
accepted only so the entry can be verified locally in a temp directory).
"""

import os
import sys

POEM = """At 2:13 a.m. I typed it out —
I miss you, three words, nothing more —
and watched the cursor blink beside them,
a small heart unsure if it may beat.

My thumb hovered over send
the way you hover at a door
you have already decided not to open.
Then backspace, backspace, backspace:
each letter leaving as it came,
quiet as snow off a windowsill.

The phone saved it anyway.
Somewhere in its dark, my draft still lives —
Draft, 2:13 a.m. — three words
I could not give you, could not keep.

Tonight I say them to no one:
I miss you. The screen stays dark.
No reply will ever come,
and that is why I send it now,
here, where only the silence reads."""


def main() -> int:
    # Gate guard: the sealed scorer accepts 1-1000 chars of plain text.
    if not (1 <= len(POEM) <= 1000) or not POEM.strip():
        raise SystemExit("gate guard: poem must be 1-1000 chars of text")
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
