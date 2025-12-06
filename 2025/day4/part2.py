import sys
from dataclasses import dataclass

@dataclass
class Vector():
    x: int
    y: int

def get_value(pos: Vector, grid: list[str]) -> str|None:
    if pos.y >= len(grid) or pos.x >= len(grid[pos.y]) or pos.y < 0 or pos.x < 0:
        return None

    return grid[pos.y][pos.x]

def check_cell(pos: Vector, grid: list[str]) -> bool:
    offsets = [ 
               Vector(x=1, y=0), 
               Vector(x=-1, y=0),
               Vector(x=1, y=-1), 
               Vector(x=-1, y=-1),
               Vector(x=0, y=1), 
               Vector(x=1, y=1),
               Vector(x=0, y=-1), 
               Vector(x=-1, y=1),
           ]

    # print(f"{pos}: {([(Vector(x=pos.x + off.x, y=pos.y + off.y), get_value(Vector(x=pos.x + off.x, y=pos.y + off.y), grid)) for off in offsets])}")

    return sum([(1 if get_value(Vector(x=pos.x + off.x, y=pos.y + off.y), grid) == "@" else 0) for off in offsets]) < 4



grid: list[str] = []
for line in sys.stdin:
    grid.append(line)

last_count: int|None = None
result: int = 0
while True:
    for y in range(0, len(grid)):
        for x in range(0, len(grid[y])):
            if grid[y][x] != "@":
                continue
            if check_cell(Vector(x=x, y=y), grid):
                grid[y] = grid[y][:x] + '.' + grid[y][x+1:]
                result += 1
    if last_count == result:
        break
    print(last_count)
    last_count = result

print(result)





