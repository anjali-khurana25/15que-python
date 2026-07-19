# Manufacturing Quality Check

defects = int(input("Enter defect count: "))
temperature = float(input("Enter machine temperature (°C): "))
speed = float(input("Enter production speed: "))
experience = int(input("Enter operator experience (years): "))

if defects > 20:
    print("Batch Status: Rejected")

elif temperature > 80 and speed > 100:
    print("Batch Status: Risk")

elif experience < 2 and defects > 10:
    print("Batch Status: Warning")

else:
    print("Batch Status: Accepted")