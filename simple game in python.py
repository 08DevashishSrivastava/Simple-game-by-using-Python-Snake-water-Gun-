'''
-2 for snake
3 for water 
5 for gun



'''
import random
devashish= random.choice([-2,3,5])
Ayushstr= input("Enter your choice:")
AyushDict={"d": -2, "s": 3, "h":5}
reverseDict={-2: "sanke", 3: "water", 5:"gun"}

Ayush = AyushDict[Ayushstr]
print(f"Ayush choose{reverseDict[Ayush]}\ndevashish choose {reverseDict[devashish]}")


if(devashish == Ayush):
    print("Its enjoy time")

else:
    if(devashish == -2 and Ayush == 3):
        print("Ayush win!")
    elif(devashish == -2 and Ayush == 5):
        print("Ayush loose!")
    elif(devashish == -2 and Ayush == 3): 
        print("Ayush loose!")
    elif(devashish == 3 and Ayush == 5):
        print("Ayush win!")
    elif(devashish == 5 and Ayush == 3):
        print("Ayush win!")
    elif(devashish == -2 and Ayush == 3):
        print("Ayush win!")
    elif(devashish == 5 and Ayush == -2):
        print("Ayush losse!")

    else:
        print("Something went wrong!")        
