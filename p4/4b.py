grid: list[list[str]] = []
with open("input_4.txt", "r") as f:
    for line in f:
        grid.append(list(line.strip()))

ROLL = "@"
ROW_LEN = len(grid[0])
COL_LEN = len(grid)

answer: int = 0
prev_answer: int = 0
while True:
    for x in range(ROW_LEN):
        for y in range(COL_LEN):
            if grid[x][y] != ROLL:
                continue

            adjacent_roll_count = 0
            y_start = y - 1 if y != 0 else y
            y_end = y + 1 if y != COL_LEN - 1 else y

            # left column
            if x != 0:
                adjacent_roll_count += grid[x - 1][y_start : y_end + 1].count(ROLL)

            # right column
            if x != ROW_LEN - 1:
                adjacent_roll_count += grid[x + 1][y_start : y_end + 1].count(ROLL)

            # mid
            adjacent_roll_count += grid[x][y_start : y_end + 1].count(ROLL) - 1

            if adjacent_roll_count < 4:
                grid[x][y] = "x"
                answer += 1

    if prev_answer == answer:
        break
    else:
        prev_answer = answer

print(answer)
