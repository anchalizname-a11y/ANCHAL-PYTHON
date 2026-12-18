# produts={
#     "shirt":1200,
#     "pent":2000,
#     "mobile":20000,
#     "tshirt":800
# }

# print('''
#      -----show your choices----
#      1.show all produts
#      2.add to cart
#      3.remove to cart
#      4.show cart all produts
#      5.total price
#      6.exit
# ''')

# cart={}

# while True:
#     choice=int(input("enter your choice-: "))
#     if(choice==1):
#         for key,value in produts.items():
#             print(key,":",value)
#     elif(choice==2):
#         item=input("add to cart do you want-: ") 
#         qty=int(input("enter qty-: ")) 
#         if item in produts:
#             cart[item]=cart.get(item,0)+qty
#             print(item,"add to cart")
#         else:
#             print("product is not availble")   
#     elif(choice==3):
#         item=input("remove item do you want-: ")

#         if item in cart:
#             del cart[item]
#             print(item,"is remove")
#         else:
#             print("item is not in cart")      
#     elif(choice==4) :
#         if cart:
#             for key,value in cart.items():
#                 print(key,":",value)
#         else:
#             print("cart is empty")        
#     elif(choice==5):
#      total=0  
#      for key,value in cart.items():
#       price=produts[item]*qty
#       total=total+price
#       print(item,"X",qty,"=","RS",price)
#       print("total",total)
#     elif(choice==6):
#         print("thanks for shoping...")
#         break
#     else:
#         print("invalid choice")







product={
       "mango": "100",
       "apple": "70",
       "banana": "50",
}
print(''' 
    ----show your choices----
    1.show all product 
    2.add to cart
    3.remove from cart
    4.show cart all product
    5.total price
    6.exit


 ''')
cart=[]

while True:
    choice=int(input("enter your choice"))
    if(choice==1):
     for key,value in product.items():
      print(key,":",value)
    elif(choice==2):
      item=input("add to cart what you want")
      qty=int(input("enter qty"))
      if item in product:
        cart[item]=cart.get(item,0)+qty
        print(item,"add to cart")  
      else:
        print("product is not available")
    elif(choice==3):
       item=input("remove iyem do you want")   
       if item in cart:
             del cart[item] 
             print(item,"is remove")
       else:
         print("item is not in cart ") 

                                               
    
    elif(choice==4):  
     if cart:
       for key,value in cart.items():
        print(key,":",value)
       else:
        print("cart is empty")
    elif(choice==5):
        total=0
        for key,value in cart.items():
          price=product[item]*qty
        total=total+price
        print(item,"x",qty,"=","rs",price)
        print("total,total")
    elif(choice==6):
        print("thanks for shoping...") 
        break
    else:
        print("invalid choice")     
    
        
    






                         
            

