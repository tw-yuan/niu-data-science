import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 3:
        break

principal = float(input[0])
annual_rate = float(input[1])
months = int(input[2])

print("Month       Amount")

amount = principal
for month in range(1, months + 1):
    amount = amount + amount * annual_rate / 1200
    print(f"{month:<12}{amount:.2f}")