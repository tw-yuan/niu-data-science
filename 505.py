import sys

def compute(a, x, y):
    for i in range(y):
        for j in range(x):
            print(a, end=" ")
        print()

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 3:
        break

a = input[0]
x = int(input[1])
y = int(input[2])

compute(a, x, y)

