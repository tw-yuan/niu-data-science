import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 3:
        break

a = int(input[0])
b = int(input[1])
op = input[2]

if op == '+':
    result = a + b
elif op == '-':
    result = a - b
elif op == '*':
    result = a * b
elif op == '/':
    result = a / b
elif op == '//':
    result = a // b
elif op == '%':
    result = a % b
else:
    result = 0

print(result)
