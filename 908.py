import sys

lines = []
for line in sys.stdin:
    stripped = line.strip()
    if stripped:
        lines.append(stripped)
    if len(lines) >= 2:
        break

file_name = lines[0]
target_count = int(lines[1])
file_path = f"/root/yuan-python/{file_name}"

word_counts = {}

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()
    words = content.split()
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

result_words = []
for word, count in word_counts.items():
    if count == target_count:
        result_words.append(word)

result_words.sort()

for word in result_words:
    print(word)


