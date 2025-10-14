import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

num = int(input[0])

if 0 <= num <= 9:
    hex_value = str(num)
elif num == 10:
    hex_value = 'A'
elif num == 11:
    hex_value = 'B'
elif num == 12:
    hex_value = 'C'
elif num == 13:
    hex_value = 'D'
elif num == 14:
    hex_value = 'E'
elif num == 15:
    hex_value = 'F'
else:
    hex_value = ''

print(hex_value)
