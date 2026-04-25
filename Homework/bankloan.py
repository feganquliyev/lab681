income = float(input("Enter your income: "))
credit = float(input("Enter your credit: "))
if income > 50000 and credit > 700:
    print("Loan approved")
else:
    print("Loan denied")