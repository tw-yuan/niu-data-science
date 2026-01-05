import sys

file_path = "/root/yuan-python/data.dat"

with open(file_path, "w", encoding="utf-8") as f:
    for i in range(5):
        line = sys.stdin.readline()
        if not line:
            break
        f.write(line)

print('The content of "data.dat":')
with open(file_path, "r", encoding="utf-8") as f:
    print(f.read().strip())


