import sys

grid: list[str] = []
for line in sys.stdin:
    grid.append(line)

def do_operation(nums: list[str], op: str) -> int:
    return eval(op.join(nums))


# iterate over each column, pull out the operator and values
print(grid[-1], len(grid[-1]))
print(len(grid[0]))
total: int = 0
numbers: list[str] = []
current_op: str = ""
for col in range(0, len(grid[0])):
    raw_num: str = ""
    for row in range(0, len(grid) - 1):
        raw_num += grid[row][col]


    op: str = grid[-1][col].strip()

    if op != "" or col == len(grid[0]) - 1:
        if current_op != "":
            print(numbers, current_op, do_operation(numbers, current_op))
            total += do_operation(numbers, current_op)
            numbers = []

        current_op = op
            
    cleaned_raw: str = raw_num.strip()
    if cleaned_raw != "":
        numbers.append(raw_num.strip())
    

print(total)
print(numbers)
