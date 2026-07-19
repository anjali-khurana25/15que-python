# DevOps Deployment Approval System

coverage = float(input("Enter test coverage (%): "))
security = input("Security scan passed? (yes/no): ").lower()
review = input("Code review status (approved/pending): ").lower()
environment = input("Environment (development/staging/production): ").lower()

if environment == "production" and coverage >= 80 and security == "yes" and review == "approved":
    print("Deployment Approved")

elif environment == "staging" and security == "yes":
    print("Deployment Allowed with Warning")

elif security == "no":
    print("Deployment Rejected")

elif environment == "development" and review == "pending":
    print("Conditional Approval")

else:
    print("Deployment Not Approved")