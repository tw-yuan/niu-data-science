import sys

lines = []
for line in sys.stdin:
    stripped = line.strip()
    if stripped:
        lines.append(stripped)
    if len(lines) >= 1:
        break

file_name = lines[0]
file_path = f"/root/yuan-python/{file_name}"

line_count = 0
word_count = 0
char_count = 0

with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        line_count += 1
        words = line.split()
        word_count += len(words)
        char_count += sum(len(word) for word in words) # characters without spaces

print(f"{line_count} line(s)")
print(f"{word_count} word(s)")
print(f"{char_count} character(s)")


