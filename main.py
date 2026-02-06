# We all have played snake, water, gun game in our childhood. If you haven't, google the rules fo this game and write a python program capable of playing this game with the user.

import numpy

choices = ["Snake", "Water", "Gun"]


def main_game(user_in, bot_in):
    print(user_in, "You chose: ", choices[user_in - 1])
    print(bot_in, "Bot chose: ", choices[bot_in - 1])
    if bot_in == 1 and user_in == 2:
        print("Defeat! You Lost!")
        return 0
    elif bot_in == 2 and user_in == 3:
        print("Defeat! You Lost!")
        return 0
    elif bot_in == 3 and user_in == 1:
        print("Defeat! You Lost!")
        return 0
    elif bot_in == 1 and user_in == 3:
        print("Victory! You Won!")
    elif bot_in == 2 and user_in == 1:
        print("Victory! You Won!")
    elif bot_in == 3 and user_in == 2:
        print("Victory! You Won!")
    else:
        print("Draw! no one wins.")
        return 0
    return 1


u_in = int(input("1. Snake\n2. Water\n3. Gun\nEnter your choice: "))

while u_in < 1 or u_in > 3:
    print("\nINVALID CHOICE!\n")
    u_in = int(input("1. Snake\n2. Water\n3. Gun\nPLEASE ENTER A VALID CHOICE: "))
    if u_in <= 3 and u_in >= 1:
        break

b_in = numpy.random.randint(1, 4)
game_res = main_game(u_in, b_in)

while game_res != 1:
    print("\n")
    u_in = int(input("1. Snake\n2. Water\n3. Gun\nEnter your choice: "))
    while u_in < 1 or u_in > 3:
        print("\nINVALID CHOICE!\n")
        u_in = int(input("1. Snake\n2. Water\n3. Gun\nPLEASE ENTER A VALID CHOICE: "))
        if u_in <= 3 and u_in >= 1:
            break
    b_in = numpy.random.randint(1, 4)
    game_res = main_game(u_in, b_in)
