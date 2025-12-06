import sys
from typing import Final

result: int = 0
span: Final[int] = 12
for line in sys.stdin:
    nums: list[int] = [int(x) for x in line.strip()]

    winning_sequence: list[int] = []
    starting_index: int = 0

    while len(winning_sequence) < span:
        new_max: int = 0
        items = enumerate(nums)
        new_starting: int = 0
        for idx, x in items:
            # how many more numbers we selet after this pick
            if idx < starting_index:
                continue
            nums_left: int = span - len(winning_sequence)
            print(f"index {idx} num {x} remaining numbers in line {len(nums) - idx} remaining numbers to pick {nums_left}")
            if len(nums) - idx < nums_left:
                break

            if x > new_max:
                new_max = x
                new_starting = idx
        print(f"picked {new_max} at {new_starting}")
        winning_sequence.append(new_max)
        starting_index = new_starting + 1
    line_result = int(''.join([str(x) for x in winning_sequence]))
    print(line, line_result)
    print()
    result += line_result

print(result)
