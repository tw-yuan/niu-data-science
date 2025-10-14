import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 2:
        break

a = int(input[0])
b = int(input[1])

total = 0
for i in range(a, b + 1):
    if i % 2 == 0:
        total += i

print(total)

