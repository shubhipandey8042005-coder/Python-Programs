#tuple data type

t=(1,2,3,4,5,6)            #tuple of integers
print(t)
t=(1,2.5,3,9.5)           #tuple of numbers(int and floating point)
print(t)
t=(1,3.4,"python",'a')    #tuple of mixed data types
print(t)
t=(1,2,3,[4,5])             #tuple with list as an element
print(t)
t=('a','b','c')                  #tuple of characters
print(t)
t=('python','java','c++')   #tuple of strings
print(t)

#sequence without parenthesis is treated as tuple by default
t=1,2,3
print(type(t))

t="hello","world"
print(type(t))                   #string is also treated as tuple by default(using comma ,)
