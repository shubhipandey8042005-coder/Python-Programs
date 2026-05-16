#catching specific execution
#multiple_except
a=[1,2,3]
try:
    print(a[3])                #generate built in exception without try
except ZeroDivisionError:
    print("divided by zero error")
except IndexError:
    print("index out of range error")           #Run according to exception
else:
    print("no exception occurs")
