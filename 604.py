import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 10:
        break

numbers = [int(input[i]) for i in range(10)]

count_dict = {}
for num in numbers:
    if num in count_dict:
        count_dict[num] += 1
    else:
        count_dict[num] = 1

mode = None
max_count = 0
for num, count in count_dict.items():
    if count > max_count:
        max_count = count
        mode = num

print(mode)
print(max_count)

