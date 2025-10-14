import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

n = int(input[0])

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(f"{i * j:4}", end="")
    print()

