answer = 0
with open("input_3.txt", "r") as f:
    for line in f:
        bank = list(map(int, line.strip()))
        joltage: str = ""
        for i in range(12):
            # this because arr[:0] is []
            _bank = bank[: i - 11] if i < 11 else bank

            jolt = max(_bank)
            bank = bank[_bank.index(jolt) + 1 :]
            joltage += str(jolt)

        answer += int(joltage)


print(answer)
