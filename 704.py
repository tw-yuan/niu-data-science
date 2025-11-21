import sys
numbers = set()
for line in sys.stdin:
    tokens = line.strip().split()
    for token in tokens:
        num = int(token)
        if num == -9999:
            break
        numbers.add(num)
    if -9999 in [int(t) for t in line.strip().split()]:
        break
print(f"Length: {len(numbers)}")
print(f"Max: {max(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Sum: {sum(numbers)}")

