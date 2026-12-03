import pytest
from assembler import *

def test_opcodes():
    assert len(OPCODES.values()) == 16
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

def test_nzp():
    assert len(NZP.values()) == 5
    assert NZP.get("BEQ") == 0b010
    assert NZP.get("BLT") == 0b100
    assert NZP.get("BGT") == 0b001
    assert NZP.get("BLE") == 0b110
    assert NZP.get("BGE") == 0b011

def test_op_types():
    assert len(R_TYPE) == 4
    r_types = ("ADD", "OR", "AND", "XOR")
    assert (r in R_TYPE for r in r_types)

    assert len(I_TYPE) == 4
    i_types = ("ADDI", "ORI", "ANDI", "XORI")
    assert (i in I_TYPE for i in i_types)

    assert len(MEM) == 2
    mem_types = ("LD", "ST")
    assert (mem in MEM for mem in mem_types)



def test_reg():
    assert reg("R5") == 5
    assert reg("R10") == 10
    with pytest.raises(ValueError):
        reg("invalid")
    with pytest.raises(ValueError):
        reg("i")

def test_num():
    assert num("10") == 10
    assert num("-3") == -3
    with pytest.raises(ValueError):
        num("i")
    with pytest.raises(ValueError):
        num("invalid")

def test_signed():
    assert signed("-4", 5) == 0b11100
    assert signed("3", 3) == 0b011
    with pytest.raises(ValueError):
        signed("8", 4)

def test_unsigned():
    assert unsigned("8", 4) == 0b1000
    assert unsigned("15", 4) == 0b1111
    with pytest.raises(ValueError):
        unsigned("-3", 6)

def test_assemble():
    # op not found
    with pytest.raises(ValueError):
        assemble("INVALID R0, R1, R2")
    assert assemble("ADD R1, R3, R5") == 0x004D4 # R_TYPE instruction
    assert assemble("ANDI R7, R13, -5") == 0x19F7B # I_TYPE instruction
    assert assemble("LD R8, 1023") == 0x223FF #MEM
    assert assemble("JUMP -1") == 0x28FFF
    assert assemble("BLT R3, R4, 2") == 0x321A2

