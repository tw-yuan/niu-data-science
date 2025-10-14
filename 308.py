import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

count = int(input[0])

for i in range(count):
    num_input = []
    for line in sys.stdin:
        parts = line.split()
        if parts:
            num_input.extend(parts)
        if num_input:
            break
    num = num_input[0]
    digit_sum = sum(int(d) for d in num)
    print(f"Sum of all digits of {num} is {digit_sum}")