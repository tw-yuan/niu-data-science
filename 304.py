import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

a = int(input[0])

total = 0
for i in range(1, a + 1):
    if i % 5 == 0:
        total += i

print(total)

