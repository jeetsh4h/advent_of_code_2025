from math import prod

worksheet: list[str] = []
with open("input_6.txt", "r") as f:
    for line in f:
        worksheet.append(line.rstrip("\n"))

digits = worksheet[:-1]
operations = worksheet[-1]

hit_an_operator = False
answer = 0
curr_problem_nums: list[int] = []
for i, char in enumerate(reversed(operations)):
    if hit_an_operator:
        hit_an_operator = False
        curr_problem_nums = []
        continue

    num: str = ""
    for r in digits:
        digits_row = r[::-1]
        num += digits_row[i]
    curr_problem_nums.append(int(num))

    if char != " ":
        # print(char, curr_problem_nums)
        hit_an_operator = True
        if char == "+":
            answer += sum(curr_problem_nums)
        elif char == "*":
            answer += prod(curr_problem_nums)
        else:
            raise ValueError


# THiS ASSUMES THAT THE input file has not been formatted, trailing whitespace is relevant
print(answer)
