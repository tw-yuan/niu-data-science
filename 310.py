import sys
import math

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

n = int(input[0])

total = 0.0
for i in range(1, n):
    total += 1 / (math.sqrt(i) + math.sqrt(i + 1))

print(f"{total:.4f}")