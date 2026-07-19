# Server Health Monitoring Decision

cpu = float(input("Enter CPU usage (%): "))
memory = float(input("Enter Memory usage (%): "))
disk = float(input("Enter Disk usage (%): "))
latency = float(input("Enter Network latency (ms): "))

if cpu > 90 and memory > 85:
    print("Status: Critical Alert")

elif disk > 95:
    print("Status: Storage Critical")

elif latency > 150:
    print("Status: Network Issue")

elif cpu < 70 and memory < 70 and disk < 80:
    print("Status: Healthy")

else:
    print("Status: Warning")