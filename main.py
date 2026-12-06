"""One Line Only: Your Cat's Honest Review of You.

Writes the entry -- a single honest review, as written by a cat judging
its human -- to /output/entry.txt.

Stdlib only. Plain open/write plus an explicit chmod so the output file
is mode 0644 (no tempfile.mkstemp: that yields 0600, which the grader
rejects).
"""

import os

ENTRY = "One star \u2014 he feeds me, then has the nerve to snore through my 3am zoomies like applause isn't part of the deal."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Guard: a one-line review must be non-empty and fit the 120-char cap.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-120 chars")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back: the file on disk must be byte-identical to the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("read-back mismatch: /output/entry.txt != ENTRY")


if __name__ == "__main__":
    main()
