#!/usr/bin/env python3
# Revision 2026-12-15: submission revision, logic unchanged.
"""Running Late entry: emit the one-liner, handwritten dec15 v2."""
# Revision dec15 v2: fresh writer structure, entry line unchanged.
import os
import sys

ENTRY_LINE = (
    "I'm late because my toddler hid one shoe, then helpfully found it "
    "in the fridge, next to the cheese she had also relocated."
)
CHAR_CAP = 200


def validate_line(line):
    """Reject blank or over-long entry text before writing anything."""
    if line.strip() == "":
        return "entry text must not be blank"
    if len(line) > CHAR_CAP:
        return f"entry text has {len(line)} chars, cap is {CHAR_CAP}"
    return None


def emit_line(line, folder):
    """Atomically place entry.txt inside folder and read it back."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    staging = target + ".part"
    payload = (line + "\n").encode("utf-8")
    with open(staging, "wb") as handle:
        handle.write(payload)
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            print("read-back mismatch for entry.txt", file=sys.stderr)
            return 1
    print(f"entry.txt written ({len(line)} chars) to {folder}")
    return 0


def run():
    problem = validate_line(ENTRY_LINE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return emit_line(ENTRY_LINE, destination)


if __name__ == "__main__":
    sys.exit(run())
