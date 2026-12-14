import random
N=100

d = int(input("""ENTER THE DIFFICULTY LEVEL 
    --> EASY (unlimited chance to guess)    :  1
    --> MEDIUMM(only 9 guesses avalable )   :  2
    --> HARD (only 5 guess avalable)        :  3
    --> LETHAL (5 guesses and 5 x range)    :  4
    ---->"""))
    
if(d==4):
     N = 500

x = random.randint(1,N)
guess = 1
y = -1


print(f"GUESS A NUMBER BETWEEN 1 TO {N}")
while(x!=y):
    if(d==2 and guess == 10):
        print("YOU LOST !\n TRY AGAIN... ")
        print(f"THE NUMBER WAS : {x}")
        break

    elif((d==3 or d==4) and guess ==6 ):
        print("YOU LOST !! \n TRY AGAIN ...")  
        print(f"THE NUMBER WAS : {x}")
        break 

    y = int(input("enter your guess :"))
    if(y>N or y<0 ):
        print("INVALID INPUT !")
            
    elif(x>y):
        print("HIGHER")
        print(f"TOTAL GUESS = {guess}")
        guess = guess + 1
        
    elif(y>x):
        print("LOWER")
        print(f"TOTAL GUESS = {guess}")
        guess = guess +1
        
    else:
        print("CORRECT!")
        print(f"TOTAL NO. OF GUESS : {guess}")    

     
     
