import sys

line = sys.stdin.readline()
if not line:
    exit()
try:
    k = int(line.strip())
except ValueError:
    exit()

for _ in range(k):
    line = sys.stdin.readline()
    if not line:
        break
    try:
        numbers = [float(x) for x in line.split()]
        if numbers:
            diff = max(numbers) - min(numbers)
            print(f"{diff:.2f}")
    except ValueError:
        continue
