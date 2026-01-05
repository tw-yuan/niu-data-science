import sys

lines = []
for line in sys.stdin:
    stripped = line.strip()
    if stripped:
        lines.append(stripped)
    if len(lines) >= 2:
        break

file_name = lines[0]
delete_str = lines[1]
file_path = f"/root/yuan-python/{file_name}"

print("=== Before the deletion")
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()
    print(content.strip())

content = content.replace(delete_str, "").replace("  ", " ")

print("=== After the deletion")
print(content.strip())

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

