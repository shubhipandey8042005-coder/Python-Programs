#set operations

print("Unioun:")
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a|b)
print(b|a)

print("Intersection:")
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a&b)                               #written common elements
print(b&a)


print("Difference:")
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a-b)                                  #written elements whic are in 1 set not in another

print(b-a)


print("Symmetric Difference:")
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a^b)                                        #written no common elements
print(b^a)













