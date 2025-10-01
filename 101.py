import sys
input = []
for line in sys.stdin:
    input.extend(map(int, line.split()))
    if len(input) >= 4:
        break

a, b, c, d = input[:4]


print(f"|{a:>5} {b:>5}|")
print(f"|{c:>5} {d:>5}|")

print(f"|{a:<5} {b:<5}|")
print(f"|{c:<5} {d:<5}|")