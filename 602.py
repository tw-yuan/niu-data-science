import sys

input = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        input.extend(parts)
    if len(input) >= 5:
        break

cards = input[:5]

total = 0
for card in cards:
    if card == 'J':
        total += 11
    elif card == 'Q':
        total += 12
    elif card == 'K':
        total += 13
    elif card == 'A':
        total += 1
    else:
        total += int(card)

print(total)

