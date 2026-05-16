#program of list operations

print("Updation:")
colours=['Red','Blue','Purple','Black']
colours[3]='White'
print(colours)

print("1.Deleting an element of list using index position:")
ls=[1,2,3,4,5,6,7,8,9,10]
ls.pop(2)                                        #by default delete last value=10
print(ls)

print("2.Deleting an element of list using its value :")
ls.remove(4)                                                                  
print(ls)

print("3.Deleting an element using list slice :")
del ls[5:7]
print(ls)                                          #delete element on 5,6(size-1)

print("4.Deleting a list using del statement:")
del ls                                              #deleting a list elements and also object 
#print(ls)

print("Concatenation:")
list1=[1,2,3,4,5]
list2=[6,7,8,9,10]
list3= list1+list2
print(list3)

print(" Repetition:")
ls=['Hello']
print(ls*5)

print("Indexing:")
vowels=['a','e','i','o','u']
print(vowels[0])
print(vowels[-1])

print("Slicing:")
colours=['Red','Blue','Purple','Black','Green','Yellow','Brown','Orange']
print(colours[2:7])
print(colours[:5])
print(colours[3:])
print(colours[0:6:2])                       #start,step,stop(leave one )



print("Membership:")
ls=[1,2,3,4,5]
print(2 in ls)
print(5 in ls)
print(2 not in ls)
print(5 not in ls)





