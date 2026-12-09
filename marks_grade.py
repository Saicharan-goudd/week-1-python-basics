# Calculate total, percentage and grade for five subjects 
marks = [] 
for subject in range(1, 6): 
    score = float(input(f"Enter marks for subject {subject} (0-100): ")) 
    if score < 0 or score > 100: 
        print("Error: marks must be between 0 and 100.") 
        break 
    marks.append(score) 
 
if len(marks) == 5: 
    total = sum(marks) 
    percentage = total / 5  # Each subject is out of 100 
 
    if percentage >= 90: 
        grade = "A" 
    elif percentage >= 80: 
        grade = "B" 
    elif percentage >= 70: 
        grade = "C" 
    elif percentage >= 60: 
        grade = "D" 
    else: 
        grade = "Fail" 
 
    print(f"Total: {total:g} / 500") 
    print(f"Percentage: {percentage:.2f}%") 
    print("Grade:", grade) 

 