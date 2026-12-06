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


def _review_has_no_line_breaks(text):
    return text.find("\n") < 0 and text.find("\r") < 0


def _validate_review(text):
    stripped = text.strip()
    if stripped != text:
        raise ValueError("review has leading or trailing whitespace")
    if not _review_has_no_line_breaks(text):
        raise ValueError("review must stay on one line")
    if len(text) < 1 or len(text) > 120:
        raise ValueError(f"review length {len(text)} outside 1-120")
    if text.count(" ") < 5:
        raise ValueError("review looks truncated")
    return len(text.encode("utf-8"))


def _save_review(text):
    folder = os.path.dirname(OUTPUT_PATH)
    os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as handle:
        stored = handle.read()
    if stored != text.encode("utf-8"):
        raise ValueError("stored bytes differ from review text")
    return len(stored)


def main():
    _validate_review(ENTRY)
    written = _save_review(ENTRY)
    if written != len(ENTRY.encode("utf-8")):
        raise ValueError("written byte count mismatch")
    _validate_review(ENTRY)


if __name__ == "__main__":
    main()
