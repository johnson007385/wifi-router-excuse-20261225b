#!/usr/bin/env python3
"""Write the one-line Wi-Fi router excuse to the output file."""
import os


LINE = (
    "I didn't drop your call, I released your packets — "
    "my antennas decided they deserved a stronger signal."
)


def validate(line):
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    return line


def main():
    out_dir = "/output" if os.path.isdir("/output") else os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
