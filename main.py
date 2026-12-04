#Haetaan enter_forest metodi forest.py tiedostosta
from forest import enter_forest
from shop import open_shop

print("Welcome to play very very funny game")
print("You enter a village.")

shop_choice = None

def enter_village():
    global shop_choice

    choice = input("Where do you want to go? (1:forest/2:shop/3:cave)")

    if(choice == "1"):
        enter_forest()
    elif(choice == "2"):
        shop_choice = open_shop()
        print('Tultiin kaupasta, shop choice:', shop_choice)
    elif(choice == "3"):
        enter_cave()

def enter_cave():
    print('Caven shop_choice:', shop_choice)
    if shop_choice == "3":
        print("You can see awesome cave paintings of a huge giraffe with your torch. As you admire them you accidentally set your shirt and pants on fire. You run back to the village.")
    else:
        print("You entered a cave, but there was a huge giraffe so you run right back to the village.")

while True:
    enter_village()



    # Tee main.py:sta kylä, johon pääsee palaamaan kaupasta ja metsästä ja kylässä on mahdollisuus
    # tehdä uudestaan valinta seuraavasta toiminnosta
    # Tee lisäominaisuus, että voi mennä luolaan, mutta sinne mennäkseen tarvitsee kaupasta soihdun. 
