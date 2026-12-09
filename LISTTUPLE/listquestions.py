# PRINT THE LAST ELEMENT OF A LIST
# ADD AN ELEMENT AT A SPECIFIC POSITION EQUAL TO
# COUNT A HOW MANY TIME AN ELEMENT APPPER IN A LIST 
# FIND A INDEX OF PARTICULAR ELEMENT


list=[1,2,4,6,55,6,5,3,3,3,3]
print(list[10])
list.insert(2,66)
print(list)
print(list.count(3))
print(list.index(55))



# PRINT ELEMENTS AT EVEN AND ODD INDEX POSITIONS USING SLICING
#  CREATE A NEW LIST BY COMBIN TWO LIST 

list=[2,33,44,12,7,90,85,45,22]
print(list[0:8:2])
print(list[1:8:2])
print(list[::2])

list1=[2,8,99,89,77,78]
list2=[98,88,78,33,23]
list1.extend(list2)
print(list)


# CHECK WEATHER A LIST CONTAIN BOTH 10 AND 20

list=[1,89,99,77,10,20]
if(10 in list and 20 in  list):
    print("10 and 20 both in the list")
else:
    print("ONE AND BOTH IS MISSING")


list=[2,23,22,45,[11,22,33,44]]
print(list)

list1=[[9,8,7,6],[3,4,5,6,77]]
print(list1[1])