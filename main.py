#!/usr/bin/env python3
"""One Word for Your Wi-Fi -- make.fun entry.

Writes a single word to /output/entry.txt: "Ghosted".

Why this word: home Wi-Fi's most recognisable betrayal is that it is
perfect while you sit still and vanishes the moment you walk away --
to the kitchen, to the next room, to the far end of the couch. It does
not stutter or complain; it simply stops answering, mid-sentence, as if
you were never there. "Ghosted" names that behaviour in one word: the
router as the date who never texts back. It is funny at once, true of
how Wi-Fi actually behaves, and it works with no explanation at all --
which is exactly what a network name has to do.
"""

import os

WORD = "Ghosted"
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# The gate only accepts UTF-8 text of 1 to 20 characters that is not
# only white space, and the entry must be exactly one word. Refuse to
# write anything that breaks those rules instead of shipping it.
assert WORD and len(WORD) <= 20 and len(WORD.split()) == 1, (
    "entry must be exactly one word of 1 to 20 characters"
)


def main() -> None:
    # The grader collects the output as another user, so the file must
    # be world-readable. umask 022 covers files opened here, and the
    # explicit chmod below covers the file either way.
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    try:
        os.chmod(OUTPUT_DIR, 0o755)
    except OSError:
        # The output directory may belong to the sandbox; the file
        # itself is ours, and that is the permission that matters.
        pass
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
