import sys

ranges: list[range] = []
nums: list[int] = []
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    splits: list[str] = line.split("-")
    if len(splits) == 2:
        ranges.append(range(int(splits[0]), int(splits[1])))
        continue

    nums.append(int(line))



#0---4
#   3---7
#            11---12

sorted_ranges = sorted(ranges, key=lambda x : x.start)
final_ranges: list[range] = []
print(sorted_ranges)

# merge 2 at a time
# f(r1, r2) -> (range, range?) 
# keep doing that on all the outputs until they are no more merges
# could two ranges be the next merge step without having anything in between them?

# assume ranges r1, r2, and r3 such that 
# r1.start < r2.start and r2.start < r1.end (r2 and r1 overlap)
# and 
# r1.start < r1.end < r3.start (r1 and r2 do not overlap)
# and r3.start < r2.start
# therefore r2.start <

current_range = sorted_ranges[0]
result: int = 0
print("before loop current is", current_range)
for ran in sorted_ranges[1:]:
    print("new", ran, "current", current_range)
    if ran.stop < current_range.stop: # already coverd, since we know the start is greater than existing
        continue

    if ran.start <= current_range.stop:
        print("adjusting current")
        current_range = range(current_range.start, max(current_range.stop, ran.stop))
    elif ran.start > current_range.stop:
        print(f"adding {current_range} {len(current_range) + 1}")
        result += len(current_range) + 1
        current_range = ran
print(f"adding {current_range} {len(current_range) + 1}")
result += len(current_range) + 1
print(result)


