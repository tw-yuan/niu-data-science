import sys

def compute(a, b):
    return a ** b

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 2:
        break

a = int(input[0])
b = int(input[1])

result = compute(a, b)

print(result)

