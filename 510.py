import sys

def compute(num):
    if num < 2:
        return
    fib = [0, 1]
    for i in range(2, num):
        fib.append(fib[i-1] + fib[i-2])
    for i in range(num):
        print(fib[i], end=" ")
    print()

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

num = int(input[0])

compute(num)

