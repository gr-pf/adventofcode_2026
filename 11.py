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

# acc = 2026
# acc = acc + -244 => 2026 = acc + -244 => acc = 2026 - -244 = 2270
# acc = 5108 - acc => 2270 = 5108 - acc => acc = 5108 - 2270 = 2838
# acc = 5677 - acc if acc > 2838
#                   acc = 2838 => acc = acc (acc ne satisfait pas la conditon, on peut conserver la même valeur)
#                   acc = 5677 - 2838 => acc = 2839 (si on fait l'opération, la valeur de acc satisfait la conditon)
#                   => 2 valeurs de acc possibles 2838 et 2839


def reverse_operation_acc(current: int, operator: str, arg1: int) -> int:
    if operator == "+":
        return current - arg1

    else:
        return arg1 - current


def reverse_process_line(currents: list[int], line: list[str]) -> list[int]:
    candidates: set[int] = set()
    arg1_str = line[0] if line[0] != "acc" else line[2]
    arg1: int = int(arg1_str)
    operator = line[1]
    if len(line) == 3:
        for current in currents:
            candidates.add(
                reverse_operation_acc(current=current, operator=operator, arg1=arg1)
            )
        return list(candidates)

    condition = line[5]
    arg2_str = line[6]
    arg2: int = int(arg2_str)

    for current in currents:
        if not check_condition(current=current, condition=condition, arg2=arg2):
            candidates.add(current)
        new_current = reverse_operation_acc(
            current=current, operator=operator, arg1=arg1
        )
        if check_condition(current=new_current, condition=condition, arg2=arg2):
            candidates.add(new_current)

    return list(candidates)


def get_solution_part2(inputs: list[list[str]], init: list[int]) -> list[int]:
    currents = init

    for count, line in enumerate(inputs):
        currents = reverse_process_line(currents, line)

        print(f"Line #{count}: taille de la liste {len(currents)}")

    return currents


coord_list = get_solution_part2(INPUT[::-1], [2026])
print(f"La liste de coord pour la solution part 2: {coord_list}")
print(f"La taille de la liste de coord pour la solution part 2: {len(coord_list)}")
# coord_list_example = get_solution_part2(INPUT_EXAMPLE[::-1], [2026])
# print(f"La liste de coord pour l'exemple de la part 2: {coord_list_example}")
# print(
#     f"La liste de coord pour l'exemple de la part 2 est de taille : {len(coord_list_example)}"
# )
