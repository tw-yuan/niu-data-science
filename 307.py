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
    for j in range(1, n + 1):
        print(f"{i:2} * {j:2} = {i*j:2}", end="    ")
    print()
