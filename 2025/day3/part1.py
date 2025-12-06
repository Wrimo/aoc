import sys

result: int = 0
for line in sys.stdin:
    largest: int = 0
    for idx, chr1 in enumerate(line.strip()):
        for chr2 in line.strip()[idx+1:]:
            largest = max(largest, int(chr1 + chr2))
    print(line, largest)
    result += largest
print(result)
