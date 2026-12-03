"""CSE3015 assembler: assembly -> Logisim hex (v2.0 raw).
Usage: python assembler.py input.asm [output.hex]
"""
import sys

# 4-bit opcode for each instruction
OPCODES = {
    "ADD": 0b0000, "OR": 0b0001, "AND": 0b0010, "XOR": 0b0011,
    "ADDI": 0b0100, "ORI": 0b0101, "ANDI": 0b0110, "XORI": 0b0111,
    "LD": 0b1000, "ST": 0b1001, "JUMP": 0b1010,
    "BEQ": 0b1011, "BLT": 0b1100, "BGT": 0b1101, "BLE": 0b1110, "BGE": 0b1111,
}
# nzp bits for branch instructions
NZP = {"BEQ": 0b010, "BLT": 0b100, "BGT": 0b001, "BLE": 0b110, "BGE": 0b011}

R_TYPE = ("ADD", "OR", "AND", "XOR")
I_TYPE = ("ADDI", "ORI", "ANDI", "XORI")
MEM = ("LD", "ST")


def reg(tok: str):
    # "R0".."R15" -> 0..15
    if tok[:1] != "R" or not tok[1:].isdigit() or int(tok[1:]) > 15:
        raise ValueError(f"invalid register '{tok}'")
    return int(tok[1:])


def num(tok: str):
    # decimal integer (negative allowed)
    try:
        return int(tok)
    except ValueError:
        raise ValueError(f"invalid number '{tok}'")


def signed(tok: str, bits: int):
    # check range and convert to two's complement with given bit-width
    v = num(tok)
    lo, hi = -(1 << (bits - 1)), (1 << (bits - 1)) - 1
    if not lo <= v <= hi:
        raise ValueError(f"{v} out of range [{lo}, {hi}] for {bits}-bit signed")
    return v & ((1 << bits) - 1)


def unsigned(tok: str, bits: int):
    # check range for unsigned value (address)
    v = num(tok)
    if not 0 <= v < (1 << bits):
        raise ValueError(f"{v} out of range [0, {(1 << bits) - 1}] for {bits}-bit address")
    return v


def assemble(line: str):
    # split mnemonic and operands: "ADD R5, R0, R2" -> "ADD", ["R5","R0","R2"]
    parts = line.split(None, 1)
    mn = parts[0].upper()
    ops = [o.strip().upper() for o in parts[1].split(",")] if len(parts) > 1 else []

    if mn not in OPCODES:
        raise ValueError(f"unknown instruction '{mn}'")

    # check operand count
    expected = 1 if mn == "JUMP" else 2 if mn in MEM else 3
    if len(ops) != expected:
        raise ValueError(f"{mn} expects {expected} operands, got {len(ops)}")

    op = OPCODES[mn] << 14  # opcode -> bits 17-14

    if mn in R_TYPE:  # opcode | DST | SRC1 | SRC2 | 00
        return op | reg(ops[0]) << 10 | reg(ops[1]) << 6 | reg(ops[2]) << 2
    if mn in I_TYPE:  # opcode | DST | SRC1 | IMM(6, signed)
        return op | reg(ops[0]) << 10 | reg(ops[1]) << 6 | signed(ops[2], 6)
    if mn in MEM:     # opcode | REG | ADDR(10, unsigned)
        return op | reg(ops[0]) << 10 | unsigned(ops[1], 10)
    if mn == "JUMP":  # opcode | 00 | OFFSET(12, signed)
        return op | signed(ops[0], 12)
    # branch: opcode | nzp | SRC1 | SRC2 | OFFSET(3, signed)
    return op | NZP[mn] << 11 | reg(ops[0]) << 7 | reg(ops[1]) << 3 | signed(ops[2], 3)


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: python assembler.py input.asm [output.hex]")
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) == 3 else src.rsplit(".", 1)[0] + ".hex"

    words, errors = [], []
    with open(src) as f:
        for n, raw in enumerate(f, 1):
            line = raw.split("//")[0].strip()  # remove comment and whitespace
            if not line:
                continue
            try:
                words.append(assemble(line))
            except ValueError as e:
                errors.append(f"line {n}: {e}")

    # write nothing if there is any error
    if errors:
        sys.exit("\n".join(errors))

    # Logisim memory format: header + 5-digit hex per instruction
    with open(dst, "w") as f:
        f.write("v2.0 raw\n")
        f.write("\n".join(f"{w:05x}" for w in words) + "\n")
    print(f"{len(words)} instructions -> {dst}")


if __name__ == "__main__":
    main()
