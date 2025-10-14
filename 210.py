import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 3:
        break

a = float(input[0])
b = float(input[1])
c = float(input[2])

if (a + b > c) and (a + c > b) and (b + c > a):
    perimeter = a + b + c
    print(int(perimeter))
else:
    print("Invalid")
