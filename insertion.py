#program for inserting element in array
import array as ar
num=ar.array('i',[10,20,30,40])
print("array before insertion")
for i in num:
    print(i,end=" ")
num.insert(1,60)
print()
print("array after insertion")
for i in num:
    print(i,end=" ")
