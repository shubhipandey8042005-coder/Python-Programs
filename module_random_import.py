#program to import random module

import random
print(random.random())              #print random no from 0.0 to 1.0
print(random.randint(1,100))       #print random no btw 1 to 100
print(random.randrange(1,10,2))  #print odd no btw 1 to 10 ->start from 1(gap of 2)
print(random.choice("python"))    #print any character from given string
print(random.choice([1,2,3,4,5]))  #list
print(random.choice((1,2,3,4,5)))   #tuple
numbers=[1,2,3,4,5]
random.shuffle(numbers)              
print(numbers)                             #print random sort of numbers
