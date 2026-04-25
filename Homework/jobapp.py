age = int(input("Enter your age: "))
degree = input("Enter your degree: ")
experience = int(input("How many years of experience do you have? "))
if age >= 22 and age <= 45:
    if degree == "CS" or experience >= 5:
        print("You are accepted!")
    else:
        print("You are rejected!")
else:
    print("You are too young!")