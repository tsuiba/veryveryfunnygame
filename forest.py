
def enter_forest():

    print("You enter the forest")
    print("A very big and angry troll appears front of you!")

    choice = input("Do you want to fight? (yes/no): ")
    onko_miekka = input('Do you have a sword? (yes/no): ')

    if (choice == "yes" and onko_miekka == "no"):
        print("You fight the troll and your ass is kicked!")

    elif (choice =="yes" and onko_miekka == "yes"):
        print("You plunge the sword up in the troll's ass, making shishtrollkebab!")

    else:
        print("You escape back to village.")
