import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 10:
        break

scores = [int(input[i]) for i in range(10)]

min_score = min(scores)
max_score = max(scores)

total = sum(scores) - min_score - max_score

average = total / 8

print(total)
print(f"{average:.2f}")

