import sys
print("Enter group X's subjects:")
setX = set()
for line in sys.stdin:
    subject = line.strip()
    if subject == "end":
        break
    setX.add(subject)
print("Enter group Y's subjects:")
setY = set()
for line in sys.stdin:
    subject = line.strip()
    if subject == "end":
        break
    setY.add(subject)
union = sorted(setX | setY)
intersection = sorted(setX & setY)
difference = sorted(setY - setX)
symmetric_difference = sorted(setX ^ setY)
print(union)
print(intersection)
print(difference)
print(symmetric_difference)

