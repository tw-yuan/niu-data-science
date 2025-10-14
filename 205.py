import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

ch = input[0][0] if input and input[0] else ''

if ch.isalpha():
    print(f"{ch} is an alphabet.")
elif ch.isdigit():
    print(f"{ch} is a number.")
else:
    print(f"{ch} is a symbol.")
