# FIND A NUMBER IS POSITIVE NEGETATIVE OR ZERO
# CHECH WEATHER A NUMBER IS DIVIDED BY BOTH 3 AND 5
# CHECK WEATHEAR A PERSON IS ELIGIBLE FOR A DRIVING LINCINCE IF AGE 18 AND 18 ABOVE
# CHECK WEATHERAR A CHR IS A VOWEL OR CON
# FIND THE SUM OF NUMBER FROM 1 TO 100
# PRINT NUMBER FROM 10 TO 1
# PRINT ALL THE NUMBER DIVIDSIBLE BY 3 AND 6 FROM 1 TO 100
# FIND THE SUM OF EVEN NUMBER FROM 1 TO 100
# COUNT HOW MUNY NUMBERS ARE DIVISIBLE BY 5 BETWEEN 1 TO 100
# FIND A FACTORICAL OF A GIVEN NUMBER 
# FIND THE SUM OF DIGIT OF A NUMBER
# RESVERSE A GIVEN NUMBER
# 


# num=int(input("ENTER ANY NUMBER OF CHECKING NUMBER IS POSITIVE,NEGATIVE,ZERO : "))
# if(num>0):
#     print("NUMBER IS POSITIVE")
# elif(num<0):
#     print("NUMBER IS NEGATIVE")
# else:
#     print("NUMBER IS ZERO")


# CHECH WEATHER A NUMBER IS DIVIDED BY BOTH 3 AND 5
# num1=int(input("ENTER ANY NUMBER "))
# if(num1%3==0 and num1%5==0):
#     print(num1,"NO IS DIVISIBLE BY BOTH 3 AND 5 :")
# else:
#     print("NUMBER IS NOT DIVISIBLE ")

# CHECK WEATHEAR A PERSON IS ELIGIBLE FOR A DRIVING LINCINCE IF AGE 18 AND 18 ABOVE

# age=int(input("ENTER YOUR AGE : "))
# if(age>=18):
#     res="YOU ARE ELEGIBLE "
# else:
#     res="YOU ARE NOT ELEGIBLE"
# print(res)


# CHECK WEATHERAR A CHR IS A VOWEL OR CONS
# str=input("ENTER ANY LETTER : ")
# if(str=="a" or str=="e" or str=="i" or str=="o" or str=="u"):
#     print("VOWEL")
# else:
#     print("CONS")


    # FIND THE SUM OF NUMBER FROM 1 TO 100



    # PRINT NUMBER FROM 10 TO 1
# for i in range(10,0,-1):
#    print(i)


  # PRINT ALL THE NUMBER DIVIDSIBLE BY 3 AND 6 FROM 1 TO 100
# for a in range(1,101):
#     if(a%3==0 and a%6==0):
#         print(a)
        
# FIND THE SUM OF EVEN NUMBER FROM 1 TO 100
# num2=0
# for b in range(1,100):
#    if(b%2==0):
#     num2= (num2+b)
# print(num2)        

# COUNT HOW MANY NUMBERS ARE DIVISIBLE BY 5 BETWEEN 1 TO 100
# count=0
# for c in range(1,101):
#   if(c%5==0):
#     count=count+1
# print(count)


# FIND A FACTORICAL OF A GIVEN NUMBER 

# fac=int(input("ENTER ANY NUMBER :"))
# mul=1
# for m in range(1,fac):
#     mul=mul*m
# print(mul)


# FIND THE SUM OF DIGIT OF A NUMBER
# num4=int(input("ENTER ANY NUMBER : "))
# num5=0
# for n in str(num4):
#     num5=num5+int(n)
# print(num5)    


# RESVERSE A GIVEN NUMBER

num6=int(input("ENTER ANY NUMBER : "))
rev=""
for i in str(num6):
    rev=i+rev
print(rev)
