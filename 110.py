import sys
import math

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 2:
        break

n = float(input[0])
s = float(input[1])

area = (n * (s ** 2)) / (4.0 * math.tan(math.pi / n))

print(f"Area = {area:.4f}")
