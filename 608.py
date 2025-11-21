import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 9:
        break

matrix = []
for i in range(3):
    row = []
    for j in range(3):
        row.append(int(input[i * 3 + j]))
    matrix.append(row)

max_val = matrix[0][0]
min_val = matrix[0][0]
max_row, max_col = 0, 0
min_row, min_col = 0, 0

for i in range(3):
    for j in range(3):
        if matrix[i][j] > max_val:
            max_val = matrix[i][j]
            max_row, max_col = i, j
        if matrix[i][j] < min_val:
            min_val = matrix[i][j]
            min_row, min_col = i, j

print(f"Index of the largest number {max_val} is: ({max_row}, {max_col})")
print(f"Index of the smallest number {min_val} is: ({min_row}, {min_col})")

