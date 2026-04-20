import random #import module
playing = True #initialising
number = str(random.randint(1,10)) #built in 

print("i will pick a random number from 1 to 10, pick a number and you will have to pick one number digit")
print("the game ends when you get 1 hero")
#iterate loop
while playing:
    guess = input("give me your best shot! \n")
    if number == guess:
        print("You win!!!")
        print("the number was...",number)
        break

    else:
        print("you lost, a bad guess try again \n")