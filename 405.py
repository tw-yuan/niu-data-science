import sys

for line in sys.stdin:
    parts = line.split()
    for part in parts:
        score = int(part)
        if score == -9999:
            break
        if 90 <= score <= 100:
            print("A")
        elif 80 <= score <= 89:
            print("B")
        elif 70 <= score <= 79:
            print("C")
        elif 60 <= score <= 69:
            print("D")
        else:
            print("E")
    if parts and int(parts[-1]) == -9999:
        break

