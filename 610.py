import sys

temps = []

for week in range(1, 5):
    print(f"Week {week}:")
    week_temps = []
    for day in range(1, 4):
        print(f"Day {day}: ", end="", flush=True)
        temp_input = []
        for line in sys.stdin:
            parts = line.split()
            if parts:
                temp_input.extend(parts)
            if temp_input:
                break
        temp = float(temp_input[0])
        week_temps.append(temp)
        temps.append(temp)

total = sum(temps)
average = total / len(temps)
highest = max(temps)
lowest = min(temps)

print(f"Average: {average:.2f}")
print(f"Highest: {highest}")
print(f"Lowest: {lowest}")

