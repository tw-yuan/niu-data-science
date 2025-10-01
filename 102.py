import sys

input = []
for line in sys.stdin:
    parts = line.split()
    for p in parts:
        input.append(float(p))
        if len(input) == 4:
            break
    if len(input) == 4:
        break

a, b, c, d = input[:4]

print(f"|{a:>7.2f} {b:>7.2f}|")
print(f"|{c:>7.2f} {d:>7.2f}|")

print(f"|{a:<7.2f} {b:<7.2f}|")
print(f"|{c:<7.2f} {d:<7.2f}|")


