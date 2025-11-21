import sys

def compute(lst):
    for row in lst:
        for val in row:
            print(f"{val:4}", end="")
        print()

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 2:
        break

rows = int(input[0])
cols = int(input[1])

lst = []
for row in range(rows):
    current_row = []
    for col in range(cols):
        current_row.append(col - row)
    lst.append(current_row)

compute(lst)

