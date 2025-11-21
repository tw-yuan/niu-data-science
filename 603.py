import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 10:
        break

numbers = [int(input[i]) for i in range(10)]

numbers.sort(reverse=True)

print(f"{numbers[0]} {numbers[1]} {numbers[2]}")

