// --- ALU: register + register ---
ADDI R1, R0, 5      // R1 = 5
ADDI R2, R0, -3     // R2 = -3
ADD  R3, R1, R2     // R3 = 2
OR   R4, R1, R2     // R4 = -3
AND  R5, R1, R2     // R5 = 5
XOR  R6, R1, R2     // R6 = -8
// --- ALU: register + immediate ---
ORI  R7, R1, 8      // R7 = 13
ANDI R8, R1, 4      // R8 = 4
XORI R9, R1, 15     // R9 = 10
// --- memory ---
ST   R3, 100        // M[100] = 2
LD   R10, 100       // R10 = 2
// --- branches (taken ones skip the next line) ---
BEQ  R10, R3, 1     // 2 == 2   -> taken
ADDI R11, R0, 1     // skipped
BLT  R2, R1, 1      // -3 < 5   -> taken
ADDI R11, R0, 2     // skipped
BGT  R1, R2, 1      // 5 > -3   -> taken
ADDI R11, R0, 3     // skipped
BLE  R3, R3, 1      // 2 <= 2   -> taken
ADDI R11, R0, 4     // skipped
BGE  R2, R1, 1      // -3 >= 5  -> NOT taken
ADDI R12, R0, 7     // runs: R12 = 7
// --- jump ---
JUMP 1              // skip next line
ADDI R13, R0, 9     // skipped
JUMP -1             // halt (jumps to itself)