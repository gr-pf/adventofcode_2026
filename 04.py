from collections import deque

example_input = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???",
]
input_list: list[str] = []

with open("04_input.txt", "r") as f:
    for line in f:
        input_list.append(line.strip())

cleaned_input = [x.strip("?") for x in input_list]
length = 20
print(input_list[:length])
print(cleaned_input[:length])


def get_solution_part1(input: list[str]) -> int:
    cleaned_input = [x.strip("?") for x in input]
    total = 0
    for barecode in cleaned_input:
        total += number_of_instructions(barecode)
    return total


def get_solution_part2(input: list[str]) -> int:
    full_barecode = "".join(input)
    full_barecode = full_barecode.strip("?")
    if len(full_barecode) < 50:
        print(full_barecode)

    return number_of_instructions(full_barecode)


def number_of_instructions(barcode: str) -> int:
    if len(barcode) < 2:
        return 1

    if len(barcode) == 2:
        return 2 if barcode[0] != barcode[1] else 1

    candidate = search_candidate(barcode)
    if candidate is None:
        raise ValueError(f"Invalid candidat for barecode {barcode}")
    return len(candidate)


def search_candidate(barcode: str) -> str | None:
    visited: deque[str] = deque()
    visited.append(barcode[0])

    candidate_letters = set(barcode)
    candidate_letters.discard("?")
    list_letters = list(candidate_letters)

    while visited:
        current_candidate = visited.popleft()
        if len(barcode) > 20:
            print(current_candidate)

        if len(current_candidate) > len(barcode):
            return None

        if is_valid_candidate(current_candidate, barcode):
            return current_candidate

        for letter in list_letters:
            new_candidate = f"{current_candidate}{letter}"
            visited.append(new_candidate)


def is_valid_candidate(candidate: str, barcode: str) -> bool:
    """On teste un candidat contre le barcode à générer.
    On normalise le candidat pour qu'il soit de la même taille que
    le barcode et on vérifie qu'il n'est pas en conflit avec le barcode.

    Args:
        candidate (str): une chaine de caractère candidate pour
        être une série d'instructions pouvant générer le barcode
        barcode (str): le barcode à générer

    Returns:
        bool: is valid or not
    """
    repetitions = len(barcode) // len(candidate) + 1
    full_candidate = candidate * repetitions
    full_candidate = full_candidate[: len(barcode)]

    for c, b in zip(full_candidate, barcode):
        if b == "?":
            continue
        if c != b:
            return False
    return True


print(is_valid_candidate("ob", "o??b"))
print(f"Recherche de candidat pour 'gb?b???r' : {search_candidate('gb?b???r')}")
total_length_candidates = get_solution_part1(input_list)
total_length_candidates_example = get_solution_part1(example_input)
print(f"Le test sur l'exemple de la solution part 1: {total_length_candidates_example}")
print(f"La solution part 1: {total_length_candidates}")
print("************")
length_instructions = get_solution_part2(input_list)
length_instructions_example = get_solution_part2(example_input)
print(f"Le test sur l'exemple de la solution part 2: {length_instructions_example}")
# print(f"La solution part 2: {length_instructions}")
