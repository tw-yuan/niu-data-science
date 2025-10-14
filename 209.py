import sys
import math

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 2:
        break

x = float(input[0])
y = float(input[1])

distance = math.sqrt((x - 5) ** 2 + (y - 6) ** 2)

if distance <= 15:
    print("Inside")
else:
    print("Outside")
