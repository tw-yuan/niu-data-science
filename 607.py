import sys

students = []

for student_num in range(1, 4):
    if student_num == 1:
        print("The 1st student:")
    elif student_num == 2:
        print("The 2nd student:")
    else:
        print("The 3rd student:")
    
    scores = []
    for i in range(5):
        score_input = []
        for line in sys.stdin:
            parts = line.split()
            if parts:
                score_input.extend(parts)
            if score_input:
                break
        scores.append(int(score_input[0]))
    
    students.append(scores)

for i, scores in enumerate(students, 1):
    total = sum(scores)
    average = total / 5
    print(f"Student {i}")
    print(f"#Sum {total}")
    print(f"#Average {average:.2f}")
