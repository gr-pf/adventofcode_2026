input_list: list[str] = []

with open("03_input.txt", "r") as f:
    for line in f:
        input_list.append(line.strip())


def count_square_in_map(grid: list[str]) -> int:
    nb_rows: int = len(grid)
    nb_cols: int = len(grid[0])
    counter = 0

    for r in range(nb_rows):
        for c in range(nb_cols):
            if grid[r][c] == ".":
                continue
            next_c = c + 1

            while next_c < nb_cols and (r + next_c - c) < nb_rows:
                if grid[r][next_c] == ".":
                    next_c += 1
                    continue

                side = next_c - c
                if grid[r + side][c] == "#" and grid[r + side][next_c] == "#":
                    counter += 1
                next_c += 1
    return counter


def count_rotated_square_in_map(grid: list[str]) -> int:
    nb_rows: int = len(grid)
    nb_cols: int = len(grid[0])
    counter = 0

    for r in range(nb_rows):
        for c in range(nb_cols):
            if grid[r][c] == ".":
                continue

            for nr in range(nb_rows - r):
                for nc in range(1, nb_cols - c):
                    if grid[r + nr][c + nc] == ".":
                        continue

                    bl_corner: tuple[int, int] = (r + nc, c - nr)
                    br_corner: tuple[int, int] = (r + nr + nc, c + nc - nr)

                    if r + nr + nc < nb_rows and c - nr >= 0 and c + nc - nr < nb_cols:
                        if (
                            grid[r + nc][c - nr] == "#"
                            and grid[r + nr + nc][c + nc - nr] == "#"
                        ):
                            counter += 1

    return counter


test_list = ["##", "##"]
print(f"La solution part 1: {count_square_in_map(input_list)}")
print(f"La solution test1: {count_square_in_map(test_list)}")
test_list = [".#...", "....#", ".....", "#....", "...#."]
print(f"La solution part 2: {count_rotated_square_in_map(input_list)}")
print(f"La solution test2: {count_rotated_square_in_map(test_list)}")
