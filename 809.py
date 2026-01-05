import sys
for line in sys.stdin:
    password = line.strip()
    if not password:
        continue
    
    is_valid = True
    
    # a. At least 8 characters
    if len(password) < 8:
        is_valid = False
    
    # b. Only letters and numbers
    if not password.isalnum():
        is_valid = False
        
    # c. At least one uppercase letter
    has_upper = False
    for char in password:
        if char.isupper():
            has_upper = True
            break
    if not has_upper:
        is_valid = False
        
    if is_valid:
        print("Valid password")
    else:
        print("Invalid password")
    break

