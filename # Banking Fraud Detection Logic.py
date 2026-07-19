# Banking Fraud Detection Logic

amount = float(input("Enter transaction amount: ₹"))
location = input("Location mismatch? (yes/no): ").lower()
login = input("Unusual login time? (yes/no): ").lower()
account_age = int(input("Enter account age (months): "))
activity = input("Repeated unusual activity? (yes/no): ").lower()

if amount > 100000 and location == "yes":
    print("Fraud Alert!")

elif account_age < 6 and login == "yes":
    print("Risk Alert!")

elif amount > 50000 and activity == "yes":
    print("Transaction Under Review")

else:
    print("Transaction Approved")