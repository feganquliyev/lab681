import random
a = random.randint(1,100)
attempt = int(input("Enter the number of attempts: "))
while attempt != 0:
    b = int(input("Enter the number: "))
    if b == a:
        print(" Good job " , "You guessed it in " ,str(attempt), "attempts")
        break
    else:
        attempt -= 1
        if b > a:
            print("Too high" "\n" , "You have" , str(attempt) , "attempts left")
        else:
            print("Too low" "\n" , "You have" , str(attempt) , "attempts left")
