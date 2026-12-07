res=int(input("ENTER YOUR MARKS :"))
if(res>=33):
    print("YOUR ARE PASS")
    marks=int(input("ENTER YOUR MARKS :"))
    if(marks==80):
        print("YOU GET EQUAL 80 MARKS :")
    elif(marks>80):
        print("YOU GET ABOVE 80 MARKS")
    else:
        print("YOU GET BELOW 80 MARKS :")
else:
    print("YOU ARE FAIL")
