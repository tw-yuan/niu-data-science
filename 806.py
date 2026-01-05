import sys
lines = []
for line in sys.stdin:
    string = line.strip()
    if string:
        lines.append(string)
    if len(lines) >= 2:
        break

string = lines[0]
char = lines[1]
count = string.count(char)
print(f"{char} occurs {count} time(s)")

