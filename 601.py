import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 12:
        break

numbers = [int(input[i]) for i in range(12)]

count = 0
for i in range(12):
    print(f"{numbers[i]:3}", end="")
    count += 1
    if count % 3 == 0:
        print()

even_index_sum = 0
for i in range(0, 12, 2):
    even_index_sum += numbers[i]

print(even_index_sum)

