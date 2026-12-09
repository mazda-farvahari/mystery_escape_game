def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    has_key = False

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Go to the bathroom")
        print("5. Go to the hint system")

        choice = input("Choose 1, 2, 3, 4 or (5 for hint system): ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")

                print("Congratulations! You escaped the room!")

                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            print()
            print("You found a clue:")
            print(" Search under the table to find the key.")

        elif choice == "5":
            print()
            print("You must select one of the options displayed to you in order to find the door key, and then use it to exit the room.")

        else:
            print()
            print("Game over!")
            return


def main():
    show_intro()
    play_room()


main()