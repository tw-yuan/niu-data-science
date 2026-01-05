import sys

file_path = "/root/yuan-python/data.txt"

with open(file_path, "a", encoding="utf-8") as f:
    for i in range(5):
        line = sys.stdin.readline()
        if not line:
            break
        f.write(line)

print("Append completed!")
print('Content of "data.txt":')

with open(file_path, "r", encoding="utf-8") as f:
    print(f.read().strip())

