import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 2:
        break

width = float(input[1])
height = float(input[0])

perimeter = 2 * (width + height)
area = width * height

print(f"Height = {height:.2f}")
print(f"Width = {width:.2f}")
print(f"Perimeter = {perimeter:.2f}")
print(f"Area = {area:.2f}")


