import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 5:
        break

a, b, c, d, e = float(input[0]), float(input[1]), float(input[2]), float(input[3]), float(input[4])

total = a + b + c + d + e
avg = total / 5.0

print("Numbers = " + " ".join(input[:5]))
print(f"Sum = {total:.1f}")
print(f"Average = {avg:.1f}")
