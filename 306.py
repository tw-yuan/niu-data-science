import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

n = int(input[0])

result = 1
for i in range(1, n + 1):
    result *= i

print(result)