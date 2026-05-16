#Scope of the variable

x=30
def fun():
    x=20
    print("local variable value:",x)
fun()
print("global variable value:",x)
