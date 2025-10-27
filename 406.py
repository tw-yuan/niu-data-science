import sys

tokens = []
for line in sys.stdin:
    parts = line.split()
    if parts:
        tokens.extend(parts)
    while len(tokens) >= 2:
        height = float(tokens[0])
        if height == -9999:
            exit()
        weight = float(tokens[1])
        tokens = tokens[2:]
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        print(f"BMI: {bmi:.2f}")
        if bmi < 18.5:
            print("State: under weight")
        elif 18.5 <= bmi < 25:
            print("State: normal")
        elif 25.0 <= bmi < 30:
            print("State: over weight")
        else:
            print("State: fat")
    if tokens and float(tokens[0]) == -9999:
        break
