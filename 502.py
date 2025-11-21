import sys

def compute(x, y):
    return x * y

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 2:
        break

x = int(input[0])
y = int(input[1])

result = compute(x, y)

print(result)

