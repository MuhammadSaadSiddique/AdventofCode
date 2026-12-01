import math

with open("input.txt") as f:
    ids = [int(line.strip()) for line in f if line.strip()]

counts = {}
for num in ids:
    counts[num] = counts.get(num, 0) + 1

# Sort by frequency ascending
sorted_ids = sorted(counts.items(), key=lambda item: item[1])

# Part 1: 3 most common
top_three = [num for num, _ in sorted_ids[-3:]]
print("Part 1:", math.prod(top_three))

# Part 2: 3 least common
bottom_three = [num for num, _ in sorted_ids[:3]]
print("Part 2:", math.prod(bottom_three))
