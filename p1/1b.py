current_dial = 50
zero_count = 0
with open("input_1.txt") as f:
    for line in f:
        dir, clicks = (line[0], int(line[1:]))

        overflow_dial = (
            (current_dial + clicks) if dir == "R" else (current_dial - clicks)
        )

        if overflow_dial > 0:
            zero_count += overflow_dial // 100
        elif overflow_dial < 0:
            zero_count += abs(overflow_dial) // 100
            if current_dial != 0:
                zero_count += 1
        else:  # overflow_dial == 0
            zero_count += 1

        current_dial = overflow_dial % 100


print(zero_count)
