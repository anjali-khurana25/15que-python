# Cloud Resource Billing System

compute_hours = int(input("Enter compute hours: "))
storage_used = float(input("Enter storage used (GB): "))
plan = input("Enter support plan (Basic/Premium/Enterprise): ").lower()

# Compute charges
if plan == "basic":
    compute_cost = compute_hours * 10
    support_fee = 500
    storage_cost = storage_used * 2

elif plan == "premium":
    compute_cost = compute_hours * 8
    support_fee = 1000
    storage_cost = storage_used * 2

elif plan == "enterprise":
    compute_cost = compute_hours * 6
    support_fee = 2000
    storage_cost = storage_used * 1.5

else:
    print("Invalid Plan")
    exit()

total_bill = compute_cost + storage_cost + support_fee

print("Compute Cost: ₹", compute_cost)
print("Storage Cost: ₹", storage_cost)
print("Support Fee: ₹", support_fee)
print("Final Bill: ₹", total_bill)