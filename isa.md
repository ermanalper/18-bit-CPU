---- OPCODE TABLE BEGIN ----

Opcode Table

+-------------+--------+--------+
| Instruction | Opcode | Format |
+-------------+--------+--------+
| ADD         | 0000   | R      |
| OR          | 0001   | R      |
| AND         | 0010   | R      |
| XOR         | 0011   | R      |
| ADDI        | 0100   | I      |
| ORI         | 0101   | I      |
| ANDI        | 0110   | I      |
| XORI        | 0111   | I      |
| LD          | 1000   | Memory |
| ST          | 1001   | Memory |
| JUMP        | 1010   | Jump   |
| BEQ         | 1011   | Branch |
| BLT         | 1100   | Branch |
| BGT         | 1101   | Branch |
| BLE         | 1110   | Branch |
| BGE         | 1111   | Branch |
+-------------+--------+--------+

For arithmetic/logic instructions (opcode[3] = 0):
  opcode[1:0] = ALUcontrol (00 ADD, 01 OR, 10 AND, 11 XOR)
  opcode[2]   = 0: second operand is SRC2, 1: second operand is immediate
  
---- OPCODE TABLE END ----
  
---- INSTRUCTION FORMATS BEGIN ----

{ ADD, OR, AND, XOR }
 17    14 13    10 9      6 5      2 1  0
+--------+--------+--------+--------+----+
| opcode |  DST   |  SRC1  |  SRC2  | -- |
+--------+--------+--------+--------+----+


{ ADDI, ORI, ANDI, XORI }
 17    14 13    10 9      6 5            0
+--------+--------+--------+-------------+
| opcode |  DST   |  SRC1  |  immediate  | immediate: 6-bit two's complement.
+--------+--------+--------+-------------+

{ LD, ST }
 17    14 13    10 9                     0
+-----------------+----------------------+
| opcode |   REG  |        address        | address: 10-bit Data Memory address. Data Memory has 2^12 addresses, but only 2^10 of them are useable
+-----------------+----------------------+

{ JUMP }
 17    14 13 12 11                        0
+--------+----+---------------------------+
| opcode | -- |        jump_offset        | jump: 12-bit two's complement integer. PC <- (PC + 1 + (jump_offset))
+--------+----+---------------------------+

{ BEQ, BLT, BGT, BLE, BGE }
 17    14 13    11 10      7 6      3 2  0
+--------+--------+--------+--------+----+
| opcode |  nzp   |  SRC1  |  SRC2  |jjj | compare SRC1 : SRC2 according to "nzp".  jjj: 3-bit two's complement offset, sign-extended to 12 bits.
+--------+--------+--------+--------+----+ If the condition holds: PC <- PC + 1 + jjj, otherwise PC <- PC + 1 (next instrution) (PC-relative to the next instruction, same convention as JUMP.)

Additional Technical Information:
	Immediates are sign-extended to 18 bits when being fed to ALU.
	Addresses are zero-extended to 12 bits.

---- INSTRUCTION FORMATS END ----

---- NZP TABLE BEGIN ----

Branch Condition Codes (nzp)

+-------------+---+---+---+------------------------+
| Instruction | n | z | p | Branch taken if        |
+-------------+---+---+---+------------------------+
| BEQ         | 0 | 1 | 0 | SRC1 == SRC2           |
| BLT         | 1 | 0 | 0 | SRC1 <  SRC2           |
| BGT         | 0 | 0 | 1 | SRC1 >  SRC2           |
| BLE         | 1 | 1 | 0 | SRC1 <= SRC2           |
| BGE         | 0 | 1 | 1 | SRC1 >= SRC2           |
+-------------+---+---+---+------------------------+

n: SRC1 < SRC2,  z: SRC1 == SRC2,  p: SRC1 > SRC2
Branch is taken if (n & N) | (z & Z) | (p & P) == 1,
where N, Z, P are the comparison results.

---- NZP TABLE END ----