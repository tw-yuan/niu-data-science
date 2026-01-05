import sys

file_path = "/root/yuan-python/read.txt"

names = []
heights = []
weights = []

with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
        parts = line.strip().split()
        if len(parts) >= 3:
            names.append(parts[0])
            heights.append(int(parts[1]))
            weights.append(int(parts[2]))

avg_height = sum(heights) / len(heights)
avg_weight = sum(weights) / len(weights)

max_height = max(heights)
max_height_index = heights.index(max_height)
tallest_name = names[max_height_index]

max_weight = max(weights)
max_weight_index = weights.index(max_weight)
heaviest_name = names[max_weight_index]

print(f"Average height: {avg_height:.2f}")
print(f"Average weight: {avg_weight:.2f}")
print(f"The tallest is {tallest_name} with {max_height:.2f}cm")
print(f"The heaviest is {heaviest_name} with {max_weight:.2f}kg")

