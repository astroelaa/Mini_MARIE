"""Small MARIE interpreter for checking the project source locally.

This is a lightweight development helper, not a replacement for MARIE.js.
Usage: python marie.py matrix_calculator_bonus.mas < inputs.txt
"""

import sys


OPS = {
    "JNS": 0,
    "LOAD": 1,
    "STORE": 2,
    "ADD": 3,
    "SUBT": 4,
    "INPUT": 5,
    "OUTPUT": 6,
    "HALT": 7,
    "SKIPCOND": 8,
    "JUMP": 9,
    "CLEAR": 10,
    "ADDI": 11,
    "JUMPI": 12,
    "LOADI": 13,
    "STOREI": 14,
}
NOARG = {"INPUT", "OUTPUT", "HALT", "CLEAR"}


def assemble(source):
    lines = []
    for raw in source.splitlines():
        text = raw.split("/", 1)[0].strip()
        if not text:
            continue
        label = None
        if "," in text:
            label, text = (part.strip() for part in text.split(",", 1))
        parts = text.split()
        lines.append((label, parts[0].upper(), parts[1] if len(parts) > 1 else None))

    labels = {}
    address = 0
    for label, opcode, operand in lines:
        if opcode == "ORG":
            address = int(operand, 16)
            continue
        if label:
            if label in labels:
                raise ValueError(f"Duplicate label: {label}")
            labels[label] = address
        address += 1

    memory = [0] * 4096

    def value(operand):
        return labels[operand] if operand in labels else int(operand, 16)

    address = 0
    for _, opcode, operand in lines:
        if opcode == "ORG":
            address = int(operand, 16)
        elif opcode == "DEC":
            memory[address] = int(operand) & 0xFFFF
            address += 1
        elif opcode == "HEX":
            memory[address] = int(operand, 16)
            address += 1
        elif opcode in NOARG:
            memory[address] = OPS[opcode] << 12
            address += 1
        elif opcode in OPS:
            memory[address] = (OPS[opcode] << 12) | value(operand)
            address += 1
        else:
            raise ValueError(f"Unknown instruction/directive: {opcode}")

    return memory, labels


def run(memory, inputs, step_limit=5_000_000):
    accumulator = 0
    pc = 0
    output = []

    def signed(word):
        return word - 0x10000 if word >= 0x8000 else word

    for _ in range(step_limit):
        instruction = memory[pc]
        pc = (pc + 1) & 0xFFF
        opcode = instruction >> 12
        operand = instruction & 0xFFF

        if opcode == 0:
            memory[operand] = pc
            pc = operand + 1
        elif opcode == 1:
            accumulator = memory[operand]
        elif opcode == 2:
            memory[operand] = accumulator
        elif opcode == 3:
            accumulator = (accumulator + memory[operand]) & 0xFFFF
        elif opcode == 4:
            accumulator = (accumulator - memory[operand]) & 0xFFFF
        elif opcode == 5:
            if inputs is None:
                while True:
                    try:
                        accumulator = int(input().strip()) & 0xFFFF
                        break
                    except ValueError:
                        print("Please enter a decimal integer.")
            else:
                if not inputs:
                    print("\n[out of input]")
                    return output
                accumulator = int(inputs.pop(0)) & 0xFFFF
        elif opcode == 6:
            char = chr(accumulator & 0xFF)
            output.append(char)
            sys.stdout.write(char)
            sys.stdout.flush()
        elif opcode == 7:
            print("\n[Halt]")
            return output
        elif opcode == 8:
            value = signed(accumulator)
            condition = (instruction >> 10) & 0x3
            if ((condition == 0 and value < 0)
                    or (condition == 1 and value == 0)
                    or (condition == 2 and value > 0)):
                pc = (pc + 1) & 0xFFF
        elif opcode == 9:
            pc = operand
        elif opcode == 10:
            accumulator = 0
        elif opcode == 11:
            accumulator = (accumulator + memory[memory[operand]]) & 0xFFFF
        elif opcode == 12:
            pc = memory[operand]
        elif opcode == 13:
            accumulator = memory[memory[operand]]
        elif opcode == 14:
            memory[memory[operand]] = accumulator
        else:
            raise RuntimeError(f"Unknown opcode {opcode:X} at {(pc - 1) & 0xFFF:03X}")

    print("\n[step limit]")
    return output


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python marie.py <program.mas>")
    with open(sys.argv[1], encoding="utf-8") as source_file:
        memory, labels = assemble(source_file.read())
    if "--labels" in sys.argv:
        for name in ("PSIZE", "PMSGA", "PMSGB", "PMENU", "PINV"):
            print(name, hex(labels[name]))
    inputs = None if sys.stdin.isatty() else sys.stdin.read().split()
    run(memory, inputs)
