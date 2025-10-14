import sys
import math

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

r = float(input[0])

perimeter = 2 * math.pi * r
area = math.pi * r * r

print(f"Radius = {r:.2f}")
print(f"Perimeter = {perimeter:.2f}")
print(f"Area = {area:.2f}")
