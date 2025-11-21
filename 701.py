import sys

nums = []
for line in sys.stdin:
    parts = line.split()
    for part in parts:
        num = int(part)
        if num == -9999:
            break
        nums.append(num)
    if parts and int(parts[-1]) == -9999:
        break

nums_tuple = tuple(nums)

print(nums_tuple)
print(f"Length: {len(nums_tuple)}")
print(f"Max: {max(nums_tuple)}")
print(f"Min: {min(nums_tuple)}")
print(f"Sum: {sum(nums_tuple)}")

