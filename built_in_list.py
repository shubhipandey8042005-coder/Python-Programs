#Program of Built in List Methods

print("len() method:")
ls=[1,2,3,4,5,6]
print(len(ls))


print("list() Method:")
ls="Python"
print(list(ls))                       #converting string into list


ls=('P','y','t','h','o','n')
print(list(ls))                       #converting tuple into list

ls=list()
print(ls)                              #[]


print("sort() Method:")
ls=[34,56,76,30,7]
ls.sort()                              #sort according to ascending order(by default)
print(ls)
ls.sort(reverse=True)          #sort according to descending order
print(ls)
ls=[1,2,3,4,5,6]


print("reverse() Method:")
ls=[34,54,67,30,7]
ls.reverse()                         #reverse the list
print(ls)


print("min() Method:")
ls=[34,56,36,78,76]
print(min(ls))
print("max() Method:")
print(max(ls))
print("sum() Method:")
print(sum(ls))


print("pop() Method:")
ls=['a','e','i','o','u']
ls.pop()                                #by default delete last element                   
ls.pop(1)                              #deleting using index number
print(ls)

print("remove() Method:")
ls=['a','e','i','o','u']
ls.remove('e')
print(ls)

print("insert() Method:")
ls=['a','e','i','o','u']
ls.insert(1,'b')
print(ls)

print("append() Method:")
colors=["red","green"]
colors.append("blue")              #add only one arguement(element)
print(colors)

print("extend() Method:")
colors=['red','green']
list2=[2,3]...........++-
colors.extend(['blue','orange'])
colors.extend(list2)
print(colors)

print("count() Method:")
ls=[1,14,17,18,19,2,18]
print(ls.count(18))


print("index() Method:")
ls=[1,14,17,18,19,2,18]
print(ls.index(18))                   #it count the 1st index (priority)of element

print("clear() Method:")
ls=[1,2,3,4,5,6,7,8]
#del ls                                    #becoz it delete whole list and give error
ls.clear()                                 #it gives empty list
print(ls)


      
