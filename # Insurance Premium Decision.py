# Insurance Premium Decision

age = int(input("Enter customer age: "))
smoker = input("Do you smoke? (yes/no): ").lower()
bmi = float(input("Enter BMI: "))
disease = input("Severe pre-existing disease? (yes/no): ").lower()

if disease == "yes" and age > 60:
    print("Application Rejected")

elif smoker == "yes" and age > 50:
    print("Premium Category: High Premium")

elif bmi >= 25:
    print("Premium Category: Medium Premium")

elif age < 30 and smoker == "no" and bmi < 25 and disease == "no":
    print("Premium Category: Low Premium")

else:
    print("Premium Category: Standard Premium")