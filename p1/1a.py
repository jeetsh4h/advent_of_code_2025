current_dial = 50
zero_count = 0
with open("input_1.txt") as f:
    for line in f:
        dir, clicks = (line[0], int(line[1:]))
        current_dial = (
            (current_dial + clicks) if dir == "R" else (current_dial - clicks)
        ) % 100
        if current_dial == 0:
            zero_count += 1

print(zero_count)
