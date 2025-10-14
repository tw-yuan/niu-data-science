import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

n = int(input[0])

if n % 2 == 0:
    print(f"{n} is an even number.")
else:
    print(f"{n} is not an even number.")
