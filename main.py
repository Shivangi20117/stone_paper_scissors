from game_logic import *

while True:
    print("\n--- GAME MENU ---")
    print("1. Play")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        user = input("Enter stone / paper / scissors: ").lower()

        if user not in ["stone", "paper", "scissors"]:
            print("Invalid input")
            continue

        computer = get_computer_choice()

        print("Computer chose:", computer)

        result = check_winner(user, computer)

        print("Result:", result)

    elif choice == "2":
        print("Game ended")
        break

    else:
        print("Invalid choice")