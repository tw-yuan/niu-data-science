import sys
for line in sys.stdin:
    string = line.strip()
    if not string:
        continue
    print(string.upper())
    print(string.title())
    break

