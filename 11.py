INPUT = []
INPUT_EXAMPLE = []
with open(file="11_input.txt", mode="r", encoding="utf-8") as f:
    for line in f:
        INPUT.append(line[6:].strip().split(" "))

with open(file="11_input_example.txt", mode="r", encoding="utf-8") as f:
    for line in f:
        INPUT_EXAMPLE.append(line[6:].strip().split(" "))


def check_condition(current: int, condition: str, arg2: int) -> bool:
    if condition == "<":
        return current < arg2
    else:
        return current > arg2


def operation_acc(current: int, operator: str, arg1: int) -> int:
    if operator == "+":
        return current + arg1

    else:
        return arg1 - current


def process_line(current: int, line: list[str]) -> int:
    arg1_str = line[0] if line[0] != "acc" else line[2]
    arg1: int = int(arg1_str)
    operator = line[1]
    if len(line) == 3:
        return operation_acc(current=current, operator=operator, arg1=arg1)

    condition = line[5]
    arg2_str = line[6]
    arg2: int = int(arg2_str)

    if check_condition(current=current, condition=condition, arg2=arg2):
        return operation_acc(current=current, operator=operator, arg1=arg1)

    return current


def get_solution_part1(inputs: list[list[str]], init: int = 2026) -> int:
    current = init
    for line in inputs:
        current = process_line(current, line)
    return current


process_code = get_solution_part1(INPUT)
print(f"La solution part 1: {process_code}")

test_code = get_solution_part1(INPUT_EXAMPLE, 412)
print(f"Le test part 2: {test_code}")
