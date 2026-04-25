def gcd(a, b):
    while a != b:
        if a > b:
            a -= b
        else:
            b -= a
    return a
user_choice = input("Do you want to calculate? (y/n) ")
while user_choice == "y":
    number_1 = int(input("Enter the first number: "))
    number_2 = int(input("Enter the second number: "))
    print(f"Great Common Divisor is:" , gcd(number_1, number_2))
    user_choice = input("Do you want to try again? (y/n) ")

