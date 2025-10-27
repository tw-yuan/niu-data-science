import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 2:
        break

a = int(input[0])
b = int(input[1])

multiples = []
for i in range(a, b + 1):
    if i % 4 == 0 or i % 9 == 0:
        multiples.append(i)

count = 0
for num in multiples:
    print(f"{num:<4}", end="")
    count += 1
    if count % 10 == 0:
        print()

if count % 10 != 0:
    print()

print(len(multiples))

print(sum(multiples))

