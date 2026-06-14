import random

top_of_range = (input("Enter A Number : "))

if(top_of_range.isdigit()):
    top_of_range = int(top_of_range)

elif(top_of_range <= 0):
    print("Enter A NUmber Greater Than Zero ")
    quit()
else:
    print("Enter A Numerical Number ")
    quit()

random_number = random.randint(0,top_of_range)
# print(r)

guess = 0

while True:
    guess += 1
    user_guess = (input("Guess The Number "))

    if(user_guess.isdigit()):
         user_guess= int(user_guess)
    elif(user_guess<= 0):
        print("Enter A NUmber Greater Than Zero ")   
    else:
        print("Enter A Numerical Number ")
        continue 
    if(random_number == user_guess):
        print("You Guessed Right ")
        break
    elif(random_number > user_guess):
        print("You Are Below The Number ")
    else:
        print("You Are Above The Number ")

print("You Got in",guess,"Gusses")