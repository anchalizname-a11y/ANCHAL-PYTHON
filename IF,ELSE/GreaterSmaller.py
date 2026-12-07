num1=int(input("ENTER FIRST NUMBER-: "))
num2=int(input("ENTER SECOND NUMBER-: "))
num3=int(input("ENTER THIRD NUMBER-: "))
if(num1>num2 and num1>num3):
    print(num1,"IS GREATHER")
elif(num2>num1 and num2>num3):
    print(num2," IS GREATHER")
elif(num3>num1 and num3>num2):
    print(num3," IS GREATHER")
elif(num1==num2 and num1==num3):
    print(num1," IS EQUAL")
else:
    print("ALL NUMBER ARE SAME")