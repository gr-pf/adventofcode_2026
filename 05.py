INPUTS = ["*8", "8", "oct", "/2", "*9", "1->9", "0->9", "bksp", "2"]
EX_INPUTS = ["9", "*9", "/2", "1->9", "oct", "bksp"]


def get_result_1(value: int, input: str) -> int:
    if input.isdigit() and value == 0:
        return int(input)
    if input.isdigit():
        return int(f"{value}{input}")

    if input[0] in {"/", "+", "-", "*"}:
        operator = input[0]
        operand: int = int(input[1:])
        if operator == "/":
            return value // operand
        if operator == "*":
            return value * operand
        raise ValueError(f"{operator} is not implemented yet !")

    if len(input) == 4 and input[1:3] == "->":
        replaced = input[0]
        replacement = input[3]
        return int(str(value).replace(replaced, replacement))

    if input == "oct":
        oct_str = oct(value)
        return int(oct_str[2:])

    if input == "bksp":
        if value < 10:
            return 0
        return int(str(value)[:-1])

    raise ValueError(f"{input} is not a valid input !")


def get_solution_part1(inputs: list[str]) -> set[int]:
    unique_numbers: set[int] = set()
    for first_input in inputs:
        value = 0
        first_cacl: int = get_result_1(value, first_input)
        unique_numbers.add(first_cacl)
        for second_input in inputs:
            value = first_cacl
            second_cacl = get_result_1(value, second_input)
            unique_numbers.add(second_cacl)
            for third_input in inputs:
                value = second_cacl
                third_cacl = get_result_1(value, third_input)
                unique_numbers.add(third_cacl)
    return unique_numbers


def check_valid_value(init_value: int, value: int) -> int:
    if value >= 10000:
        return init_value
    return value


def get_result_2(init_value: int, input: str) -> int:
    value = get_result_1(init_value, input)
    return check_valid_value(init_value=init_value, value=value)


def get_solution_part2(inputs: list[str]) -> set[int]:
    unique_numbers: set[int] = set()
    unique_numbers.add(0)
    values_stack = [0]

    while True:
        value = values_stack.pop()

        for input in inputs:
            calc: int = get_result_2(value, input)

            if calc not in unique_numbers:
                unique_numbers.add(calc)
                values_stack.append(calc)

        if len(values_stack) == 0:
            break

    return unique_numbers


test = INPUTS
# test = EX_INPUTS
unique_numbers = get_solution_part1(test)

somme_uniques = sum(unique_numbers)
print(f"La solution part 1: {somme_uniques}")

unique_numbers = get_solution_part2(test)

somme_uniques = sum(unique_numbers)
print(f"La solution part 2: {somme_uniques}")
