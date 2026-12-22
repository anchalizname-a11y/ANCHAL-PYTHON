# num2=int(input("ENTER ANY NUMBER : "))
# org=num2
# res=0
# while(num2>0):
#     r=num2%10
#     res=res*10+r
#     num2=num2//10
# if(res==org):
#     print("palindrome",org)
# else:
#     print("INVALID")

# FIND LAST DIGIT OF NUMBER
# num3=int(input("ENTER ANY NUMBER : "))
# last=0
# re=num3%10
# last=last+re
# print(last)

# FIND FIRST DIGIT OF NUMBER
# num4=int(input("ENTER ANY NUMBER :"))
# first=0
# while(num4>=10): 
#     num4=num4//10
# first=num4   
# print(first)

# PRIME NUMBER
# prime=int(input("ENTER ANY NUMBER : "))
# isprime=True
# i=2
# while(i<prime):
#     if(prime%i==0):
#         isprime=False
#         break
#     i=i+1

# if(isprime):
#     print("prime")
# else:
#     print("not")    




# PALINDROME
# num=int(input("ENTER ANY NUMBER : "))
# org=num
# res=0
# while(num>0):
#     r=num%10
#     res=res*10+r
#     num=num//10
# if(org==res):
#     print("palindrome",org)
# else:
#     print("INVALID")


# FOR LOOP
# str=input("ENTER ANY WORD : ")
# rev=""
# for i in str:
#     rev=i+rev
# if(str==rev):
#     print("palindrome",rev)
# else:
#     print("not valid")

# print("a",end="\n\n\n")
# print("b")


# CHECK DIGIT IS EVEV AND ODD
num=int(input("ENTER ANY NUMBER : "))
i=0
o=num
while(num>0):
    r=num%10
    i=i*10+r
    num=num//10
if(o==i):
        print("palindrome",o)
else:
        print("invalid")


    
