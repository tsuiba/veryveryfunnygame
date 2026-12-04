def enter_forest():
    print("You enter the forest")
    print("A very big and angry troll appears front of you!")

    choice = input("Do you want to fight? (yes/no):")

    if(choice == "yes"):
        print("You fight the troll and your ass is kicked!")
    else:
        print("You escape back to village.")

        # Tee lisäomainaisuus, että jos pelaajalla on miekka, hän kukistaa peikon