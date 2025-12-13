answer = 0
with open("input_5.txt", "r") as f:
    parsing_ranges = True
    available_ingredient_ids: list[list[int]] = []
    for line in f:
        stripped_line = line.strip()
        if stripped_line == "":
            parsing_ranges = False
            continue

        if parsing_ranges:
            available_ingredient_ids.append(list(map(int, (stripped_line.split("-")))))
        else:
            id = int(stripped_line)
            for range_ in available_ingredient_ids:
                if range_[0] <= id <= range_[1]:
                    answer += 1
                    break

print(answer)
