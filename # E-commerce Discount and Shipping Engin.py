# E-commerce Discount and Shipping Engine

cart_value = float(input("Enter cart value: ₹"))
customer_type = input("Enter customer type (Regular/Premium): ").lower()
coupon = input("Enter coupon code: ").upper()
membership = input("Membership status (yes/no): ").lower()

discount = 0

# Discount
if cart_value > 5000:
    discount = cart_value * 0.20
elif cart_value > 2000:
    discount = cart_value * 0.10

# Coupon
if coupon == "SAVE100":
    discount += 100

# Shipping
if membership == "yes":
    shipping = 0
else:
    shipping = 100

final_amount = cart_value - discount + shipping

print("\n----- Bill Summary -----")
print("Cart Value: ₹", cart_value)
print("Discount: ₹", discount)
print("Shipping Charges: ₹", shipping)
print("Final Payable Amount: ₹", final_amount)