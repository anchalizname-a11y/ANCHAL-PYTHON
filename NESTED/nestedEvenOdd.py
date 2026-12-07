num1=int(input("ENTER YOUR NUMBER : "))
if(num1%2==0):
  print("NUMBER IS EVEN")
  if(num1%4==0):
    print("NUMBER IS DIVISIBLEBY 4")
  else:
     print("NUMBER IS NOT DIVISIBLE BY 4")
else:
    print("NUMBER IS ODD")