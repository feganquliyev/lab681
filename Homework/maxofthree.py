number1, number2, number3 = input().split()
if number1 > number2:
    if int(number1) > int(number3):
        print(number1)
elif int(number2) > int(number3):
    print(number2)
else:
    print(number3)
