d={
   balance:1000,
   password:12345}


print('''
------------ACCOUNT DETAILS============
      1.DEPOSITE AMOUNT
      2.WITHDROW AMOUNT
      3.BALANCE
      4.CHANGE PASSWORD
''')

while True:
    choice=int(input("ENTER YOUR CHOICE: "))
    if(choice==1):
        dep=int(input("ENTER YOUR DEPOSITE AMOUNT: "))
        balance=balance+dep
        print("YOUR TOTAL AMOUNT : ",balance)
    elif(choice==2):
        w=int(input("ENTER YOUR WITHDROW AMOUNT: "))
        wa=balance-w
        print("YOUR BALANCE AMOUNT : ",wa)
        if(balance>=w):
            print("YOUR AMOUNT IS SUCCESSFUL WITHDARW :",w)
        else:
            print("YOUR BANK BALANCE IS LOW : ",balance)
    elif(choice==3):
        print("YOUR BALANCE IS :",balance)
    elif(choice==4):
        old=str(input("ENTER YOUR OLD PASSWOR : "))
        if(old==password):
            new=input("ENTER YOUR NEW PASSWORD : ")
        elif(old!=password):
            print("YOUR PASSWORD IS NOT MATCH")
        elif(new==password):
            new==password
            print(new)
            print("YOUR NEW PASSWORD IS UPDATE : ",password)
    else:
        break
            


        
    
