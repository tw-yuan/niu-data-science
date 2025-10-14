import sys
import math

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

s = float(input[0])

area = (5.0 * (s ** 2)) / (4.0 * math.tan(math.pi / 5.0))

print(f"Area = {area:.4f}")
