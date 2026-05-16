#program to demonstrate escape sequence
print(" Single quote escape sequence")
#s='hey what's up'      error
s='Hey What \'s up?'
print(s)

print("  Double quote escape sequence:")
#s="This is "Python" class"           error
s="This is  \" python \" class "
print(s)


print("\n New line escape sequence:")
print("Multi-Line strings \n can be created \n using escape sequence")

print(" \t  Tab escape sequence:")
print("Hello\tWorld")

print(" \b Backspace escape sequence")
print("Hello \bworld")

print("Raw string:")
print(r"Hello \n World")              #r-->raw string used for ignoring the work of backslash n,t

      
