num1=int(input("enter a first num-: "))
num2=int(input("Enter a number-: "))
opr=input("Enter your opr(+,-,/,*)")

if(opr=="+"):
    result=num1+num2
elif(opr=="-"):
    result=num1-num2
elif(opr=="*"):
    result=num1*num2
elif(opr=="/"):
    result=num1/num2
else:
    print("invalid opr...")

print(result)    
