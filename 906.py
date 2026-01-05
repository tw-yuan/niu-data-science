import sys

lines = []
for line in sys.stdin:
    stripped = line.strip()
    if stripped:
        lines.append(stripped)
    if len(lines) >= 3:
        break

file_name = lines[0]
s1 = lines[1]
s2 = lines[2]
file_path = f"/root/yuan-python/{file_name}"

print("=== Before the replacement")
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()
    print(content.strip())

content = content.replace(s1, s2)

print("=== After the replacement")
print(content.strip())

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)
