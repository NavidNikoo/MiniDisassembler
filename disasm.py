#!/usr/bin/env python3

import sys


def read_hex_file(path):
    """
    Reads a .hex file and returns a list of 32-bit integers.
    Ignores blank lines and comments starting with '#'.
    """
    words = []

    with open(path, "r") as f:
        for line in f:
            line = line.strip()

            # Skip empty lines or full-line comments
            if not line or line.startswith("#"):
                continue

            # Remove inline comments
            if "#" in line:
                line = line.split("#")[0].strip()

            # Remove optional 0x prefix
            if line.lower().startswith("0x"):
                line = line[2:]

            # Convert hex to integer
            value = int(line, 16) & 0xFFFFFFFF
            words.append(value)

    return words


def decode(word):
    """
    Day 1 decoder (placeholder).
    For now, just output raw machine word.
    """
    return f".word 0x{word:08X}"


def main():
    # Expect exactly two arguments
    if len(sys.argv) != 3:
        print("Usage: python3 disasm.py <input.hex> <output.s>")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    # Read input
    words = read_hex_file(input_path)

    # Write output
    with open(output_path, "w") as out:
        for w in words:
            asm = decode(w)
            out.write(asm + "\n")


if __name__ == "__main__":
    main()
