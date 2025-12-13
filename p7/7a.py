start_index: tuple[int, int] = (-1, -1)
grid: list[list[str]] = []
with open("input_7.txt", "r") as f:
    for line in f:
        if "S" in line:
            s_index = line.index("S")
            start_index = (len(grid), s_index)
            stripped_line = list(line.strip())
            stripped_line[s_index] = "|"
            grid.append(stripped_line)
        else:
            grid.append(list(line.strip()))

assert start_index != (-1, -1)

TACHYON_BEAM = "|"
SPLITTER = "^"
ROW_LEN = len(grid[0])
COL_LEN = len(grid)

curr_row = 0
tachyon_indices: list[tuple[int, int]] = []
answer = 0
while curr_row < COL_LEN - 1:
    tachyon_indices = [
        (curr_row, idx) for idx in range(ROW_LEN) if grid[curr_row][idx] == TACHYON_BEAM
    ]

    for tachyon_x, tachyon_y in tachyon_indices:
        if grid[curr_row + 1][tachyon_y] == SPLITTER:
            if tachyon_y - 1 >= 0:
                grid[curr_row + 1][tachyon_y - 1] = TACHYON_BEAM
            if tachyon_y + 1 < ROW_LEN:
                grid[curr_row + 1][tachyon_y + 1] = TACHYON_BEAM
            answer += 1
        else:
            grid[curr_row + 1][tachyon_y] = TACHYON_BEAM

    curr_row += 1

print(answer)
