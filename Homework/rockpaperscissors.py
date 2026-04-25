import random
bot = 0
user = 0
def game(user_input):
    global bot,user
    ls = ["Rock", "Paper", "Scissors"]
    bot_choice = ls[random.randint(0,2)]
    print(bot_choice)
    if bot_choice == user_input:
        print("Draw")
    elif bot_choice == "Rock"  and user_input == "Paper":
        user += 1
    elif bot_choice == "Paper" and user_input == "Scissors":
        user += 1
    elif bot_choice == "Scissors" and user_input == "Rock":
        user += 1
    else:
        bot += 1
while bot < 3  and user < 3:
    user_choice = input("Rock, Paper, or Scissors: ").capitalize()
    game(user_choice)
    print(f"Score --->", "You: ", user, "Bot: ", bot)
if user == 3:
    print("You win!")
else:
    print("Bot wins!")






