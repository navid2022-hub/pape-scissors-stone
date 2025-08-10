import random

# گزینه‌ها
choices = ["stone", "paper", "scissors"]

while True:
    print("\n--- game stone paper scissors---")
    user_choice = input("select one of (stone/paper/scissors) or exit the game) ").strip()

    if user_choice == "exit":
        print("game is finish!")
        break

    if user_choice not in choices:
        print("wrong input!try again.")
        continue

    computer_choice = random.choice(choices)
    print(f"select BOT: {computer_choice}")

    # بررسی برنده
    if user_choice == computer_choice:
        print("equal!")
    elif (user_choice == "stone" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "stone"):
        print("you win! 🎉")
    else:
        print("loose 😅")