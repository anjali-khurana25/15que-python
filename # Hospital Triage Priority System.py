# Hospital Triage Priority System

age = int(input("Enter patient age: "))
oxygen = int(input("Enter oxygen level (%): "))
heart_rate = int(input("Enter heart rate (bpm): "))
severity = input("Enter symptom severity (mild/moderate/severe): ").lower()

if oxygen < 90:
    print("Priority: Emergency")

elif age >= 60 and severity == "severe":
    print("Priority: High")

elif severity == "mild":
    print("Priority: General Queue")

else:
    print("Priority: Medium")