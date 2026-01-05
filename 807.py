import sys
for line in sys.stdin:
    string = line.strip()
    if not string:
        continue
    numbers = [int(x) for x in string.split()]
    total = sum(numbers)
    average = total / len(numbers)
    print(f"Total = {total}")
    print(f"Average = {average}")
    break

