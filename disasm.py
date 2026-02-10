#!/usr/bin/env python3

import sys

# ---------- Bit utility functions (Day 2) ----------

def get_bits(value: int, hi: int, lo: int) -> int:
    """
    Extract bits from position hi down to lo (inclusive).
    Example: get_bits(0b101100, 4, 2) -> 0b110
    """
    mask = (1 << (hi - lo + 1)) - 1
    return (value >> lo) & mask


def sign_extend(value: int, bits: int) -> int:
    """
    Sign-extend a value that uses 'bits' bits.
    Example: sign_extend(0b111111111111, 12) -> -1
    """
    sign_bit = 1 << (bits - 1)
    return (value ^ sign_bit) - sign_bit


def parse_riscv_fields(inst: int) -> dict:
    """
    Extract common RISC-V instruction fields.
    Useful for debugging before full decoding.
    """
    return {
        "opcode": get_bits(inst, 6, 0),
        "rd": get_bits(inst, 11, 7),
        "funct3": get_bits(inst, 14, 12),
        "rs1": get_bits(inst, 19, 15),
        "rs2": get_bits(inst, 24, 20),
        "funct7": get_bits(inst, 31, 25),
    }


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

    for w in words:
        fields = parse_riscv_fields(w)
        print(fields)


if __name__ == "__main__":
    main()
