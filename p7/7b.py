from math import prod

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
        else:
            grid[curr_row + 1][tachyon_y] = TACHYON_BEAM

    curr_row += 1

LEAF_NODE_INDICES = [
    (COL_LEN - 1, i) for i in range(ROW_LEN) if grid[COL_LEN - 1][i] == TACHYON_BEAM
]

answer = 0
for leaf_node in LEAF_NODE_INDICES:
    num_paths = 0
    path_nodes = [leaf_node]
    while len(path_nodes) != 0:
        current_x, current_y = path_nodes.pop()
        if (current_x, current_y) == start_index:
            num_paths += 1
            continue

        if current_x > 0:
            if grid[current_x - 1][current_y] == TACHYON_BEAM:  # check top
                path_nodes.append((current_x - 1, current_y))

            if current_y > 0:
                if grid[current_x][current_y - 1] == SPLITTER:  # check left
                    if (
                        grid[current_x - 1][current_y - 1] == TACHYON_BEAM
                    ):  # check top-left
                        path_nodes.append((current_x - 1, current_y - 1))

            if current_y < ROW_LEN - 1:
                if grid[current_x][current_y + 1] == SPLITTER:  # check right
                    if (
                        grid[current_x - 1][current_y + 1] == TACHYON_BEAM
                    ):  # check top-right
                        path_nodes.append((current_x - 1, current_y + 1))

    answer += num_paths

print(answer)
