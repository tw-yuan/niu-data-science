import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if input:
        break

amount = float(input[0])

if amount >= 38000:
    discount = 0.7
elif amount >= 28000:
    discount = 0.8
elif amount >= 18000:
    discount = 0.9
elif amount >= 8000:
    discount = 0.95
else:
    discount = 1.0

final_amount = amount * discount
print(final_amount)
