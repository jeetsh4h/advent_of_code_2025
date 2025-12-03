with open("input_2.txt") as f:
    line = f.readline()
    ranges = [tuple(map(int, range.split("-"))) for range in line.strip().split(",")]

answer = 0

for min, max in ranges:
    for num in range(min, max + 1):
        id = str(num)
        id_len = len(id)
        if id_len % 2 == 0:
            if id[: id_len // 2] == id[id_len // 2 :]:
                answer += num

print(answer)
