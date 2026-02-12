age =25
result = age>18 and age<65
print(result)

print(bool(0)) # False, zero
bool(13) # True

bool("") # False, empty string
bool("hello") #true

bool([]) #False, empty list 
bool([1,3,5]) # true

default_greeting = "there"
name= input('Enter your name: {optional}')
print(f"'{name}'")

user_name = name or default_greeting

print(f"Hello, {user_name}")