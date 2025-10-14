import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

n = input[0]

r_n = n[::-1]

print(r_n)