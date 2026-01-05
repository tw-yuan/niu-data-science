import sys

file_path = "/root/yuan-python/read.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()
    numbers = [int(x) for x in content.split()]
    total = sum(numbers)
    print(total)

