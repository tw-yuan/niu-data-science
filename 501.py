import sys

def compute():
    lines = []
    for line in sys.stdin:
        stripped = line.strip()
        if stripped:
            lines.append(stripped)
        if len(lines) >= 3:
            break
    
    department = lines[0]
    student_id = lines[1]
    name = lines[2]
    
    print(f"Department: {department}")
    print(f"Student ID: {student_id}")
    print(f"Name: {name}")

compute()
