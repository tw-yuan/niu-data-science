print("Create dict1:")
dict1 = {}
while True:
    key = input("Key: ")
    if key == "end":
        break
    value = input("Value: ")
    dict1[key] = value
print("Create dict2:")
dict2 = {}
while True:
    key = input("Key: ")
    if key == "end":
        break
    value = input("Value: ")
    dict2[key] = value
merged = dict1.copy()
merged.update(dict2)
for key in sorted(merged.keys()):
    print(f"{key}: {merged[key]}")

