import sys
strings = []
for line in sys.stdin:
    tokens = line.strip().split()
    for token in tokens:
        if token == "end":
            break
        strings.append(token)
    if "end" in line.strip().split():
        break
print(tuple(strings))
print(tuple(strings[:3]))
print(tuple(strings[-3:]))

