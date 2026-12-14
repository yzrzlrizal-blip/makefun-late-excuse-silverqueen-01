"""The late excuse, delivered exactly as committed.

entry.txt beside this file holds the single judged line. This program
checks it against the competition gate (UTF-8, 1-140 characters, not
blank, one line), echoes it to stdout, and mirrors the committed bytes
into $MAKEFUN_OUTPUT_DIR/entry.txt when the grader provides that
directory. Standard library only; no network, no clock, no randomness,
so every run produces identical output.
"""

import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
ENTRY_PATH = os.path.join(ROOT, "entry.txt")
GATE_MIN = 1
GATE_MAX = 140


def read_entry():
    """Return (raw_bytes, stripped_line) after enforcing the gate."""
    with open(ENTRY_PATH, "rb") as handle:
        raw = handle.read()
    decoded = raw.decode("utf-8")  # raises on invalid UTF-8
    lines = [part for part in decoded.splitlines() if part.strip()]
    if len(lines) != 1:
        raise SystemExit(f"expected exactly one non-blank line, got {len(lines)}")
    line = lines[0].strip()
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise SystemExit(f"line is {len(line)} chars; gate is {GATE_MIN}-{GATE_MAX}")
    return raw, line


def publish(raw):
    """Copy the committed entry bytes to the grader output dir, if any."""
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target_dir:
        return None
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(raw)
    return target


def main():
    raw, line = read_entry()
    words = len(line.split())
    published = publish(raw)
    print(line)
    note = f"gate ok: {len(line)} chars, {words} words"
    if published:
        note += f", wrote {published}"
    print(note, file=sys.stderr)


if __name__ == "__main__":
    main()
