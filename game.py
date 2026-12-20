import time

location = 'Safehouse'
supplies = 0
game_running = True

time.sleep(2)
name = input("Enter your name: ")
print(f"Welcome {name}! A zombie apocalypse has begun. Find 5 supplies and escape!")

while game_running:

    if location == 'Safehouse':
        print("\nYou see an abandoned military helicopter and a dark bunker.")
        print("1. Go to the helicopter")
        print("2. Enter the bunker")
        answer = input("Choose: ")

        if answer == '1':
            location = 'Helicopter'
        elif answer == '2':
            location = 'Bunker'
        else:
            print("Invalid input!")

    elif location == 'Helicopter':
        print(f"\nYou have {supplies} supplies.")

        if supplies >= 5:
            print("You fueled the helicopter and escaped the zombie apocalypse! Congratulations!")
            game_running = False
        else:
            print("You need 5 supplies to prepare the helicopter for escape.")
            location = 'Safehouse'

    elif location == 'Bunker':
        print("\nYou find a survival quiz, a scrambled code and a supply crate.")
        print("1. Survival Quiz")
        print("2. Scrambled Code")
        print("3. Leave bunker")
        print("4. Open supply crate")
        answer = input("Choose: ")

        if answer == '1':
            location = 'Survival Quiz'
        elif answer == '2':
            location = 'Scrambled Code'
        elif answer == '3':
            location = 'Safehouse'
        elif answer == '4':
            print("You found 3 supplies!")
            supplies += 3
        else:
            print("Invalid input!")

    elif location == 'Survival Quiz':
        answer = input("\nHow many provinces are there in Nepal? ")

        if answer == '7':
            print("Correct! You found 1 supply.")
            supplies += 1
        else:
            print("Wrong! The answer is 7.")

        location = 'Bunker'

    elif location == 'Scrambled Code':
        answer = input("\nUnscramble this emergency supply code: O C I N ")

        if answer.lower() == 'coin':
            print("Correct! You found 1 supply.")
            supplies += 1
        else:
            print("Wrong! The answer is coin.")

        location = 'Bunker'
