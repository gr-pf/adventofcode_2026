input_list = []

with open("day1_input.csv", "r") as f:
    for line in f:
        input_list.append(int(line[:-1]))

d: dict[int, int] = {}

for num in input_list:
    d[num] = d.get(num, 0) + 1

first = None
second = None
third = None

for key, value in d.items():
    if first is None:
        first = (key, value)
        continue

    if value > first[1]:
        third = second
        second = first
        first = (key, value)
        continue

    if second is None:
        second = (key, value)
        continue
    if value > second[1]:
        third = second
        second = (key, value)
        continue

    if third is None:
        third = (key, value)
        continue

    if value > third[1]:
        third = (key, value)
        continue

if first is not None and second is not None and third is not None:
    print("First most common index")
    print(first[0] * second[0] * third[0])
    print(f"{first[0]}, {second[0]}, {third[0]}")
    print(f"{first[1]}, {second[1]}, {third[1]}")
    print("**********************")


first = None
second = None
third = None

for key, value in d.items():
    if first is None:
        first = (key, value)
        continue

    if value < first[1]:
        third = second
        second = first
        first = (key, value)
        continue

    if second is None:
        second = (key, value)
        continue
    if value < second[1]:
        third = second
        second = (key, value)
        continue

    if third is None:
        third = (key, value)
        continue

    if value < third[1]:
        third = (key, value)
        continue

if first is not None and second is not None and third is not None:
    print("First least common index")
    print(first[0] * second[0] * third[0])
    print(f"{first[0]}, {second[0]}, {third[0]}")
    print(f"{first[1]}, {second[1]}, {third[1]}")
    print("**********************")
