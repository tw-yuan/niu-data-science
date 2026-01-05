import sys

file_path = "/root/yuan-python/read.dat"

male_count = 0
female_count = 0

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()
    
    # Print header
    if len(lines) > 0:
        print(lines[0].strip())
    
    # Process data
    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue
        print(line)
        parts = line.split()
        if len(parts) >= 3:
            gender = parts[2]
            if gender == '1':
                male_count += 1
            elif gender == '0':
                female_count += 1

print(f"Number of males: {male_count}")
print(f"Number of females: {female_count}")


