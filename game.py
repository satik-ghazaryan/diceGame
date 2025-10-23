import random
game=True
while  game==True:
    dice1=random.randint(1,6)
    dice2=random.randint(1,6)
    dice=dice1+dice2
    print(dice)
    if(dice==7 or dice==11):
        print("The player won")
        game=False
    elif (dice==2 or dice==3 or dice==12):
        print("The casino won")
        game=False
