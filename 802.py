import sys
for line in sys.stdin:
    string = line.strip()
    if not string:
        continue
    total = 0
    for char in string:
        code = ord(char)
        print(f"ASCII code for '{char}' is {code}")
        total += code
    print(total)
    break

