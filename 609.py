import sys

print("Enter matrix 1:")
matrix1 = [[0, 0], [0, 0]]
for i in range(2):
    for j in range(2):
        print(f"[{i+1}, {j+1}]: ", end="", flush=True)
        val_input = []
        for line in sys.stdin:
            parts = line.split()
            if parts:
                val_input.extend(parts)
            if val_input:
                break
        matrix1[i][j] = int(val_input[0])

print("Enter matrix 2:")
matrix2 = [[0, 0], [0, 0]]
for i in range(2):
    for j in range(2):
        print(f"[{i+1}, {j+1}]: ", end="", flush=True)
        val_input = []
        for line in sys.stdin:
            parts = line.split()
            if parts:
                val_input.extend(parts)
            if val_input:
                break
        matrix2[i][j] = int(val_input[0])

print("Matrix 1:")
for row in matrix1:
    print(" ".join(map(str, row)))

print("Matrix 2:")
for row in matrix2:
    print(" ".join(map(str, row)))

print("Sum of 2 matrices:")
for i in range(2):
    result_row = []
    for j in range(2):
        result_row.append(matrix1[i][j] + matrix2[i][j])
    print(" ".join(map(str, result_row)))
