# account={}

# print('''
# --------------ACCOUNT DETAILS------------
#        1.create a account
#        2.deposite
#        3.withdraw
#        4.check balance
#        5.change pin
#        6.exist

# ''')
# while True:
#     choice=int(input("ENTER YOUR CHOICE : "))
#     if(choice==1):
#         if account:
#           print("ALREADY EXISTS")
        
#         else:
#          name=input("ENTER YOUR NAME :")
#          pin=int(input("ENTER YOUR pin :"))
#          accno=int(input("ENTER YOUR accno :"))
#          balance=int(input("ENTER YOUR BALANCE : "))

#          if(pin>999 and pin<99999):
#            account["name"]=name
#            account["pin"]=pin
#            account["accno"]=accno
#            account["balance"]=balance
#            print("ACCOUNT IS CREATED")
#          else:
#             print("ENTER YOUR VALID PIN :")
#     elif(choice==2):
#        if(account):
#           pin=int(input("ENTER YOUR PIN :"))  
#           if(account["pin"]==pin):
#              amount=int(input("ENTER YOUR DEP AMOUNT : "))
#              if(amount>0):
#                 account["balance"]=account["balance"]+amount
#                 print("YOUR TOTAL AMOUNT IS :",account["balance"])
#              else:
#                 print("INVALID AMOUNT")
#           else:
#              print("ENTER YOUR VALID PIN")
#        else:
#           print("YOUR ACCOUNT IS NOT CREATED ")
#     elif(choice==3):
#      if(account):
#         pin=int(input("ENTER YOUR PIN :"))   
#         if(account["pin"]==pin): 
#          amount=int(input("ENTER YOUR WITHDRAW AMOUNT : "))
#          if(amount<balance):
#            account["balance"]=account["balance"]-amount
#            print("YOUR BALANCE IS :",account["balance"])
#          else:
#            print("ENTER BALANCE IS LOW")
#         else:
#            print("PIN IS WRONG")
#      else:
#         print("YOUR ACCOUNT IS NOT CREATED")   
#     elif(choice==4):
#        if(account):
#          pin=int(input("ENTER YOUR PIN : "))
#          if(account["pin"]==pin):
#             print("YOUR BALANCE IS ",account["balance"])
#          else:
#             print("INVALID PIN")
#        else:
#           print("YOUR ACCOUNT IS NOT CREATED ")
#     elif(choice==5):
#        if(account):
#           pin=int(input("ENTER YOUR PIN : "))
#           if(account["pin"]==pin):
#              newpin=int(input("ENTER YOUR NEW PIN :"))
#              account["pin"]=newpin
#              print("YOUR NEW PIN :", newpin)
#           else:
#              print("INVALID PIN")
#        else:
#           print("YOUR ACCOUNT DOES NOT EXISTS ")
#     else:
#        print("THANK YOU")
#        break     




fruit=["apple","banana","orange"]

for i in fruit:
  print(i)

num=[]
for n in range(0,10):
  num=num+[n]
print(num)

l=[1,2,4,8]
print(l[0])
print(l[3])