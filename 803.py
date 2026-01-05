import sys
for line in sys.stdin:
    sentence = line.strip()
    if not sentence:
        continue
    words = sentence.split()
    if len(words) >= 3:
        print(f"{words[-3]} {words[-2]} {words[-1]}")
    break

