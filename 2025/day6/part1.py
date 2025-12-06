import sys

grid: list[list[str]] = []
for line in sys.stdin:
    grid.append(line.split())

total: int = 0
operators: list[str] = grid[-1]
for idx, op in enumerate(operators):
    vals: list[str] = []
    for row in grid[:-1]:
       vals.append(row[idx]) 

    total += eval(op.join(vals))

print(total)

