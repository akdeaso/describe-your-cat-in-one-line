"""Describe Your Cat in One Line — make.fun entry.

Writes one line (at most 200 characters) describing a cat to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Python standard library only.
"""

import os
import sys

TEXT = (
    "Milo, a one-eyed ginger, drags my socks into the bathtub at 4 a.m. "
    "and then sleeps on my chest like a warm brick guarding the only home "
    "he ever chose."
)

MAX_CHARS = 200

_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    """Return an error string, or None when the text is a valid entry."""
    if not text or not text.strip():
        return "entry text is empty or only whitespace"
    if any(ord(ch) in _FORBIDDEN for ch in text):
        return "entry text contains a forbidden control or line-separator character"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > MAX_CHARS:
        return "entry text is %d characters, over the %d-character gate" % (
            len(text),
            MAX_CHARS,
        )
    return None


def main():
    error = validate(TEXT)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    # Post-write verification: the file on disk must round-trip exactly.
    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != TEXT + "\n":
        print("invalid entry: written output does not match the entry text",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
