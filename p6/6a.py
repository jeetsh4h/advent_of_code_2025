from math import prod

worksheet: list[list[str]] = []
with open("input_6.txt", "r") as f:
    for line in f:
        worksheet.append(line.strip().split())

operations: list[str] = worksheet[-1]
worksheet_nums: list[list[int]] = [list(map(int, nums)) for nums in worksheet[:-1]]

num_nums = len(worksheet_nums)
answer = 0
for problem_idx in range(len(operations)):
    if operations[problem_idx] == "*":
        answer += prod([worksheet_nums[i][problem_idx] for i in range(num_nums)])
    elif operations[problem_idx] == "+":
        answer += sum([worksheet_nums[i][problem_idx] for i in range(num_nums)])
    else:
        raise ValueError

print(answer)
