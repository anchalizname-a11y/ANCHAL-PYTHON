account={}

print('''
     ----Account detail---
     1.creating Account 
     2.check balance
     3.deposit amount
     4.withdraw amount
     5.pin change
     6.account holder detail
     7.exit
''')


# while True:
#     choice=int(input("enter a your choice=-:"))

#     if(choice==1):
#         if account:
#             print("account already exist")
#         else:
#             name=input("Enter your name-:")
#             pin=int(input("Enter your pin-:"))
#             accNo=int(input("Enter your account no-:"))
#             balance=int(input("Enter your balance-:"))

#             if(pin>999 and pin<9999):
#                 account["name"]=name
#                 account["pin"]=pin
#                 account["balance"]=balance
#                 account["accno"]=account
#                 print("account is created")    
#             else:
#                 print("please enter valid pin")    
#     elif(choice==2):
#         if(account):
#             name=input("enter your name-: ")
#             pin=int(input("Enter your pin-:"))

#             if(account["name"]==name and account["pin"]==pin):
#                 print("your current balance",account["balance"])
#             else:
#                 print("pin is wrong")    
#         else:
#             print("account does not exist")            



while True:
    choice=int(input("ENTER YOUR CHOICE : "))
    if(choice==1):
        if account:
            print("ALREADY ACCOUNT IS EXIST")
        else:
            name=(input("ENTER YOUR NAME :"))
            pin=int(input("ENTER YOUR PIN : "))
            accno=int(input("ENTER YOUR ACCOUNT NUMBER : "))
            balance=int(input("ENTER YOUR BALANCE : "))

            if(pin>999 and pin<9999):
                account["name"]=name
                account["pin"]=pin
                account["balance"]=balance
                account["accno"]=accno
                print("ACCOUNT IS CREATED ")
            else:
                print("invalid pin")    
       
    elif(choice==2):
     if(account):
         name=input("ENTER YOUR NAME : ")
         pin=int(input("ENTER YOUR PIN : "))
         if (account["name"]==name and account["pin"]==pin):
                print("YOUR CURRENT ACCOUNT",account["balance"])
         else:
                print("YOUR PIN IS WRONG :")
     else:
       print("ACCOUNT DOES NOT EXIST ")
    elif(choice==3):
        if(account):
            pin=int(input("ENTER YOUR PIN : "))
            if(account["pin"]==pin):
                amount=int(input("ENTER YOUR AMOUNT :"))
                if(amount>0):
                    account["balance"]=account["balance"]+amount
                    print("AMOUNT IS DEPOSITE : ",account["balance"])
                else:
                    print("PLS ENTER VALID AMOUNT : ")
            else:
               print("pls enter valid pin ")            
        else:
            print("ACCOUNT IS NOT EXISTS")
    elif(choice==4):
        if(account):
            pin=int(input("ENTER YOUR PIN :"))   
            if(account["pin"]==pin):
               amount=int(input("ENTER YOUR AMOUNT : "))  
               if(amount>0 and amount<balance):
                   account["balance"]=account["balance"]-amount
                   print("AMOUNT IS WITHDRAW :",account["balance"])  
               else:
                   print("AMOUNT IS LOW")
            else:
                print("PIN IS WRONG ")    
        else:
            print("ACCOUNT IS NOT EXISTS")        
    elif(choice==5):
        if account:
            oldpin=int(input("enter your old pin : "))
            if(oldpin==account["pin"]):
                newpin=int(input("ENTER YOUR NEW PIN : "))
                account["pin"]=newpin
                print("YOUR NEW PIN",newpin)
            else:
                print("INVALID PIN")
        else:
            print("ACCOUNT DOES NOT EXIST")
