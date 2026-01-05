import sys
for line in sys.stdin:
    string = line.strip()
    if not string:
        continue
    # Left aligned
    print(f"|{string:<10}|")
    # Center aligned
    print(f"|{string:^10}|")
    # Right aligned
    print(f"|{string:>10}|")
    break

