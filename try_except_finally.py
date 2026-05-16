#try_except finally
a=10
b=2
try:
    c=a/b
    print(c)                  #generate built in exception without try
except ZeroDivisionError:
    print("divided by zero error")
else:
    print("no exception occurs")
finally:
    print("this will always executes whether exception occurs or not")

