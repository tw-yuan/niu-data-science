import sys
print("Input to set1:")
set1 = set()
for i in range(5):
    num = int(input())
    set1.add(num)
print("Input to set2:")
set2 = set()
for i in range(3):
    num = int(input())
    set2.add(num)
print("Input to set3:")
set3 = set()
for i in range(9):
    num = int(input())
    set3.add(num)
is_subset = set2.issubset(set1)
is_superset = set3.issuperset(set1)
print(f"set2 is subset of set1: {is_subset}")
print(f"set3 is superset of set1: {is_superset}")

