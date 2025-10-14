import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 3:
        break

x = float(input[0])
y = float(input[1])
z = float(input[2])

hours = (x * 60.0 + y) / 3600.0
kmph = z / hours if hours > 0 else 0.0
mph = kmph / 1.6

print(f"Speed = {mph:.1f}")
