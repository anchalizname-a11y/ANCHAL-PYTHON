reach={
    "small":200,
    "medium":300,
    "large":500,
    "unlimited":1200,
}

print('''   
       ------------show your choice-------
       1.show all plans
       2.select your plan
       3.reacharge
       4.check balance
       5.exit

''')

b=1000

while True:
    choice=int(input("enter your choice : "))
    if(choice==1):
        for key,value in reach.items():
            print(key,":",value)
    elif(choice==2):
       plan=input("enter your plan : ")
       print("your selected plan",reach[plan])
    elif(choice==3):
        succ=input("enter your plan name : ")
        if succ in reach:
            price=reach[succ]
            if(b>price):
             b=b-price
             print("your recharge is successful")
            elif(b<price):
                print("YOUR AMOUNT IS LOW ")
            else:
                print("INVALID ")
    
    elif(choice==4):
        print("YOUR BALANCE IS : ",b)
    elif(choice==5):
        print("thank you for recharge.....")
        break
    else:
        print("INVALID CHOICE")
        


          
    
