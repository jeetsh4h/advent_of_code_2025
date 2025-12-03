with open("input_2.txt") as f:
    line = f.readline()
    ranges = [tuple(map(int, range.split("-"))) for range in line.strip().split(",")]

answer = 0

for min, max in ranges:
    for num in range(min, max + 1):
        id = str(num)
        id_len = len(id)
        for seq_len in range((id_len // 2), 0, -1):
            if id_len % seq_len == 0:
                curr_seq = id[:seq_len]
                for sep in range(seq_len, id_len, seq_len):
                    if curr_seq == id[sep : sep + seq_len]:
                        curr_seq = id[sep : sep + seq_len]
                    else:
                        break
                else:
                    answer += num
                    break

print(answer)
