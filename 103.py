import sys

input = []
for line in sys.stdin:
    parts = line.split()
    for p in parts:
        input.append(p)
        if len(input) == 4:
            break
    if len(input) == 4:
        break

a, b, c, d = input[:4]

print(f"|{a:>10} {b:>10}|")
print(f"|{c:>10} {d:>10}|")

print(f"|{a:<10} {b:<10}|")
print(f"|{c:<10} {d:<10}|")
