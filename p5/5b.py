ranges: list[list[int]] = []
with open("input_5.txt", "r") as f:
    for line in f:
        stripped_line = line.strip()
        if stripped_line == "":
            break

        ranges.append(list(map(int, (stripped_line.split("-")))))
ranges.sort(key=lambda x: x[0])

updated_ranges: list[list[int]] = [ranges[0]]
# range_[0] is always going to be >= updated_ranges[-1][0] because of the sort
for range_ in ranges[1:]:
    # range_ is a subset
    if range_[1] <= updated_ranges[-1][1]:
        continue

    # range_ start intersects with the tail end of updated_ranges[-1]
    if range_[0] <= updated_ranges[-1][1]:
        range_[0] = updated_ranges[-1][1] + 1

    updated_ranges.append(range_)

print(sum([r[1] - r[0] + 1 for r in updated_ranges]))
