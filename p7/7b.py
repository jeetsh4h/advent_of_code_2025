from _collections_abc import Callable

start_index: tuple[int, int] = (-1, -1)
grid: list[list[str]] = []
with open("input_7.txt", "r") as f:
    for line in f:
        if "S" in line:
            s_index = line.index("S")
            start_index = (len(grid), s_index)
            stripped_line = list(line.strip())
            stripped_line[s_index] = "1"
            grid.append(stripped_line)
        else:
            grid.append(list(line.strip()))

assert start_index != (-1, -1)

is_tachyon_beam: Callable[[str], bool] = lambda char: char.isdigit()
SPLITTER = "^"
ROW_LEN = len(grid[0])
COL_LEN = len(grid)

curr_row = 0
tachyon_indices: list[tuple[int, int]] = []
while curr_row < COL_LEN - 1:
    tachyon_indices = [
        (curr_row, idx)
        for idx in range(ROW_LEN)
        if is_tachyon_beam(grid[curr_row][idx])
    ]

    for tachyon_x, tachyon_y in tachyon_indices:
        tachyon_value = int(grid[tachyon_x][tachyon_y])
        if grid[curr_row + 1][tachyon_y] == SPLITTER:
            if tachyon_y - 1 >= 0:
                try:
                    curr_value = int(grid[curr_row + 1][tachyon_y - 1])
                except ValueError:
                    curr_value = 0

                grid[curr_row + 1][tachyon_y - 1] = str(curr_value + tachyon_value)

            if tachyon_y + 1 < ROW_LEN:
                try:
                    curr_value = int(grid[curr_row + 1][tachyon_y + 1])
                except ValueError:
                    curr_value = 0

                grid[curr_row + 1][tachyon_y + 1] = str(curr_value + tachyon_value)

        else:
            try:
                curr_value = int(grid[curr_row + 1][tachyon_y])
            except ValueError:
                curr_value = 0
            grid[curr_row + 1][tachyon_y] = str(curr_value + tachyon_value)

    curr_row += 1

print(sum(int(x) for x in grid[-1] if is_tachyon_beam(x)))
