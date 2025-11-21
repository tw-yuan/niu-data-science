import sys

def compute(p, q):
    while q != 0:
        p, q = q, p % q
    return p

input_lines = []
for line in sys.stdin:
    stripped = line.strip()
    if stripped:
        input_lines.append(stripped)
    if len(input_lines) >= 2:
        break

parts1 = input_lines[0].replace(',', ' ').split()
x = int(parts1[0])
y = int(parts1[1])

parts2 = input_lines[1].replace(',', ' ').split()
m = int(parts2[0])
n = int(parts2[1])

p = x * n + m * y
q = y * n

gcd = compute(p, q)

p = p // gcd
q = q // gcd

print(f"{x}/{y} + {m}/{n} = {p}/{q}")

