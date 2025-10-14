import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

x = int(input[0])

if x % 3 == 0 and x % 5 == 0:
    print(f"{x} is a multiple of 3 and 5.")
elif x % 3 == 0:
    print(f"{x} is a multiple of 3.")
elif x % 5 == 0:
    print(f"{x} is a multiple of 5.")
else:
    print(f"{x} is not a multiple of 3 or 5.")
