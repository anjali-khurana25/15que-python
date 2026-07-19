# Data Center Power Usage Classification

power = float(input("Enter total power consumption (kW): "))
cooling = input("Cooling efficiency (good/poor): ").lower()
rack_load = float(input("Enter rack load percentage: "))

if power > 1000 and cooling == "poor":
    print("Status: Critical")

elif rack_load > 85:
    print("Status: Warning")

elif cooling == "good" and rack_load <= 70:
    print("Status: Normal")

else:
    print("Status: Moderate Risk")