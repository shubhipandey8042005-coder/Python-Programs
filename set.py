# Program to demonstrate set in python
s={1,2,3}                              #set of integers
print(s)

s={1,2.3,5.8}
print(s)                              #set of numbers(integer and floating point numbers)

s={'a','e','i','o','u'}                  #set of characters
print(s)

s={"python","c++","java"}      #set of strings
print(s)

s={1,2,3,"python",(1,2)}       #set of mixed data types
print(s)

s={(1,2,3,4,5)}                     #set of tuple
print(s)

'''s={[1,2,3,4,5]}                     #TypeError: unhashable type: 'list'
print(s)                            #set is mutable doesnt support mutable in their code

s={{1:"one",2:"two"}}           #TypeError: unhashable type: 'dict'
print(s)'''

s={1,2,3,1,1,1}                   #set removes duplicate items
print(s)                              #{1,2,3}

s=set()
print(type(s))                     #class 'set'



