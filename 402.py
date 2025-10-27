import sys

numbers = []
for line in sys.stdin:
    parts = line.split()
    for part in parts:
        num = int(part)
        if num == 9999:
            break
        numbers.append(num)
    if parts and int(parts[-1]) == 9999:
        break

min_value = min(numbers)

print(min_value)
