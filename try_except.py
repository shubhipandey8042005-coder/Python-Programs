#try_except
a=10
b=0
try:
    c=a/b
    print(c)                  #generate built in exception without try
except ZeroDivisionError:
    print("divided by zero error")
