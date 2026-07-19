# IT Helpdesk Ticket Prioritization

severity = input("Enter issue severity (critical/high/medium/low): ").lower()
department = input("Enter department: ")
impact = input("Enter business impact (high/medium/low): ").lower()
vip = input("Is the user VIP? (yes/no): ").lower()

if severity == "critical" and vip == "yes":
    print("Priority: P1")

elif severity == "critical" and impact == "high":
    print("Priority: P1")

elif severity == "medium":
    print("Priority: P3")

elif severity == "low":
    print("Priority: P4")

else:
    print("Priority: P2")