import sys

print("Create tuple1:")
nums1 = []
for line in sys.stdin:
    parts = line.split()
    for part in parts:
        num = int(part)
        if num == -9999:
            break
        nums1.append(num)
    if parts and int(parts[-1]) == -9999:
        break

tuple1 = tuple(nums1)

print("Create tuple2:")
nums2 = []
for line in sys.stdin:
    parts = line.split()
    for part in parts:
        num = int(part)
        if num == -9999:
            break
        nums2.append(num)
    if parts and int(parts[-1]) == -9999:
        break

tuple2 = tuple(nums2)

combined_tuple = tuple1 + tuple2

combined_list = list(combined_tuple)
combined_list.sort()

print(f"Combined tuple before sorting: {combined_tuple}")
print(f"Combined list after sorting: {combined_list}")

