import sys
import math

def compute(a, b, c):
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        print("Your equation has no root.")
    elif discriminant == 0:
        root = -b / (2 * a)
        print(root)
    else:
        root1 = (-b - math.sqrt(discriminant)) / (2 * a)
        root2 = (-b + math.sqrt(discriminant)) / (2 * a)
        if root1 > root2:
            root1, root2 = root2, root1
        print(f"{root1}, {root2}")

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 3:
        break

a = int(input[0])
b = int(input[1])
c = int(input[2])

compute(a, b, c)

