import sys
import re

for line in sys.stdin:
    ssn = line.strip()
    if not ssn:
        continue
    # Check format ddd-dd-dddd
    if re.match(r"^\d{3}-\d{2}-\d{4}$", ssn):
        print("Valid SSN")
    else:
        print("Invalid SSN")
    break

