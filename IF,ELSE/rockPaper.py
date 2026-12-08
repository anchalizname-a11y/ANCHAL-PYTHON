import random
user=input("ROCK,PAPER,SCISSOR ")
comp=random.choice(['ROCK','PAPER','SCISSOR'])
print(comp)
if(user==comp):
    print("DRAW")
elif(user=="ROCK" and comp=="SCISSOR"):
    print("USER WIN")
elif(user=="PAPER" and comp=="ROCK"):
    print("USER WIN")
elif(user=="SCISSOR" and comp=="PAPER"):
    print("USER WIN")
elif(user=="PAPER" or user=="ROCK" or user=="SCISSOR"):
    print("COMP WIN")
else:
    print("INVALID choice")











