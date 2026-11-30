#!/usr/bin/env python3
"""Solana one-liner entrypoint.

Writes a single pitch line for the Solana network to /output/entry.txt.
Standard library only. No network access, no secrets, no input files.
"""

import os

LINE = "On Solana a single cent reaches a creator in half a second \u2014 and the fee won't eat it."


def _output_path():
    """Resolve the output file without ever trusting the working directory."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return os.path.join(os.sep, "output", "entry.txt")


def _validate_line(line):
    """Guard the gate before writing: 1-200 UTF-8 chars, not whitespace-only."""
    if not isinstance(line, str):
        raise SystemExit("entry line must be text")
    if not 1 <= len(line) <= 200:
        raise SystemExit("entry line must be 1-200 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    line.encode("utf-8")


def main():
    _validate_line(LINE)
    path = _output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
