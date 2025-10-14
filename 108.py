import sys
import math

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 4:
        break

x1, y1, x2, y2 = map(float, input[:4])

print(f"({input[0]}, {input[1]})")
print(f"({input[2]}, {input[3]})")

dist = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
print(f"Distance = {dist:.4f}")
