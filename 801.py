import sys
for line in sys.stdin:
    string = line.strip()
    if not string:
        continue
    for index, char in enumerate(string):
        print(f"Index of '{char}': {index}")
    break

