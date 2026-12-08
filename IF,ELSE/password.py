password=input("ENTER YOUR PASSWORD : ")
if(len(password)>8):
    print("YOUR PASSWORD LENTH IS MORE THAN 8")
    num=input("enter your confirm password-: ")
    if(password==num):
        print("YOUR PASSWORD IS CORRECT")
    else:
        print("YOUR PASSWORD IS INCORRECT")
else:
    print("YOUR PASSWORD LENGTH IS LESS THAN 8")