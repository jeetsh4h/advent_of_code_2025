answer = 0
with open("input_3.txt", "r") as f:
    for line in f:
        bank = list(map(int, line.strip()))
        l_digit = max(bank[:-1])
        l_digit_idx = bank.index(l_digit)
        answer += int(f"{l_digit}{max(bank[l_digit_idx + 1 :])}")

print(answer)
