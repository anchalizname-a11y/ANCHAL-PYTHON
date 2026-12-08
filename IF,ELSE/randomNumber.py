import random
num=int(input("ENTER ANY NUMBER 0 TO 10 :"))
com=random.randint(0,10)
print(com)
if(num==com):
    print("USER WIN")
elif(num>com):
    print("USER IS GREATHER")
elif(num<com):
    print("USER IS SMALLER")
else:
    print("INVALID NUMBER")
