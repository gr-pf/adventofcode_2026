INPUT = []
with open(file="11_input.txt", mode="r", encoding="utf-8") as f:
    for line in f:
        INPUT.append(line[6:].strip().split(" "))

print(INPUT)


def check_condition(arg1: int, condition: str, arg2: int) -> bool:
    if condition == "<":
        return arg1 < arg2
    else:
        return arg1 > arg2


def operation_acc(arg1: int, operator: str, arg2: int) -> int:
    if operator == "+":
        return arg1 + arg2

    else:
        return arg1 - arg2
