import sys

for line in sys.stdin:
    parts = line.split()
    for part in parts:
        year = int(part)
        if year == -9999:
            exit()
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            print(f"{year} is a leap year.")
        else:
            print(f"{year} is not a leap year.")

