#updation in array

import array as ar
num=ar.array('i',[10,20,30,40,50,60,70])
print("array before updation")
for i in num:
    print(i,end=" ")
#num[2]=50             #updating only one element
num[2:5]=ar.array('i',[1,2,3])   #updating three elements using array slicing
print()
print("array after updation")
for i in num:
    print(i,end=" ")
