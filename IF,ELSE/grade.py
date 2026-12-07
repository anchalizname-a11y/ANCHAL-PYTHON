marks=int(input("ENTER YOUR MARKS : "))
if(marks>100 or marks<0):
    result="INVALID MARKS"
elif(marks>=90):
    result="A+"
elif(marks>=80):
    result="A"
elif(marks>=70):
    result="B"
elif(marks>=60):
    result="B+"
elif(marks>=50):
    result="C"
elif(marks>=40):
    result="D"
elif(marks<33):
    result="FAIL"

print(result)    


    


