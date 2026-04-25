price = float(input("Enter the amount of the price: "))
member = input("Are you a member? (yes/no): ").lower()
if price > 100:
    print("Shipping cost: 0$")
elif member == "yes":
    print("Shipping cost: 3$")
else:
    print("Shipping cost: 7$")