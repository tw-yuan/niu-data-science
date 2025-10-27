import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

n = input[0]

if n == "0":
    print("0")
else:
    reversed_n = n[::-1]
    reversed_num = int(reversed_n)
    print(reversed_num)

