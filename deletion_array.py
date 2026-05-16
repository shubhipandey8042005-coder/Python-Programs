#deletion in array

import array as ar
num=ar.array('i',[10,20,30,40,50,60,70])
print("array before deletion")
for i in num:
    print(i,end=" ")
#del num[3]     #deleting using del keyword
del num[3:5]     #deleting using array slicing
print()
print("array after deletion")
for i in num:
    print(i,end=" ")
