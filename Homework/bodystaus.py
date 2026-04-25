bmi = float (input("Enter your bmi: "))
if bmi < 18.5:
    print("You are underweight")
elif bmi <= 24.9:
    print("You are normal")
elif bmi <= 29.9:
    print("You are overweight")
else:
    print("You are obese")