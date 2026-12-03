import pytest
from assembler import *

def test_opcodes():
    assert(OPCODES.get("ADD") == 0b0000)
    assert (OPCODES.get("OR") == 0b0001)
    assert (OPCODES.get("AND") == 0b0010)
    assert (OPCODES.get("XOR") == 0b0011)
    assert (OPCODES.get("ADDI") == 0b0100)
    assert (OPCODES.get("ORI") == 0b0101)
    assert (OPCODES.get("ANDI") == 0b0110)
    assert (OPCODES.get("XORI") == 0b0111)
    assert (OPCODES.get("LD") == 0b1000)
    assert (OPCODES.get("ST") == 0b1001)
    assert (OPCODES.get("JUMP") == 0b1010)
    assert (OPCODES.get("BEQ") == 0b1011)
    assert (OPCODES.get("BLT") == 0b1100)
    assert (OPCODES.get("BGT") == 0b1101)
    assert (OPCODES.get("BLE") == 0b1110)
    assert (OPCODES.get("BGE") == 0b1111)

