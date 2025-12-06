import sys

ranges: list[range] = []
nums: list[int] = []
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    splits: list[str] = line.split("-")
    print(splits, len(splits))
    if len(splits) == 2:
        print(splits)
        ranges.append(range(int(splits[0]), int(splits[1])))
        continue

    nums.append(int(line))

count: int = 0
for x in nums:
    for r in ranges:
        if x in r:
            count += 1
            break

print(count)
