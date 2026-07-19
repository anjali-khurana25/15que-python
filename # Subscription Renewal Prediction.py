# Subscription Renewal Prediction

usage = int(input("Enter monthly usage (hours): "))
missed_payments = int(input("Enter missed payments: "))
tickets = int(input("Enter support tickets count: "))
satisfaction = int(input("Enter satisfaction score (1-10): "))

if usage >= 100 and satisfaction >= 8:
    print("Prediction: Likely to Renew")

elif usage < 30 and tickets > 5:
    print("Prediction: High Churn Risk")

elif missed_payments > 2:
    print("Prediction: Payment Risk")

else:
    print("Prediction: Moderate Renewal Probability")