import sys

def compute(x, y):
    while y != 0:
        x, y = y, x % y
    return x

input_line = []
for line in sys.stdin:
    stripped = line.strip()
    if stripped:
        input_line.append(stripped)
        break

parts = input_line[0].replace(',', ' ').split()

x = int(parts[0])
y = int(parts[1])

result = compute(x, y)

print(result)
