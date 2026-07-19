# University Admission Eligibility

exam_score = int(input("Enter entrance exam score: "))
percentage = float(input("Enter 12th percentage: "))
category = input("Enter category (General/Reserved): ").lower()
extra = int(input("Enter extracurricular score (0-10): "))

if exam_score >= 90 and percentage >= 85:
    print("Result: Direct Admission")

elif category == "reserved" and exam_score >= 80:
    print("Result: Admission with Relaxation")

elif exam_score >= 70 and extra >= 8:
    print("Result: Waitlisted")

else:
    print("Result: Admission Rejected")