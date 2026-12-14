import random

x = random.randint(1,100)
guess = 1
y = -1
print("GUESS A NUMBER BETWEEN 1 TO 100")
while(x!=y):
    
    y = int(input("enter your guess :"))
    if(y>100 or y<0 ):
            print("INVALID INPUT !")
            
    elif(x>y):
        print("HIGHER")
        guess = guess + 1
        
    elif(y>x):
        print("LOWER")
        guess = guess +1
        
    else:
        print("CORRECT!")
        print(f"TOTAL NO. OF GUESS : {guess}")    
        