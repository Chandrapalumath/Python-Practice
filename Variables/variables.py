age = 30 # integer
PI = 3.12345678901234567890 # constant float

print(age)
print(PI)

# whenever you do the division you always got a float
math_operation = 1+1/2
print(math_operation)

# if you want the integer division use //  -> this just removed all the numbers after decimal
math_operation = 1+1//2
print(math_operation)

math_operation = 1%2
print(math_operation)

a = 17.5
b = 5
x = a + b - 9
print(x)

my_string = "Chandrapal"
my_string = "Hello from \" Chandrapal \""

multiline = """
Hi this is 
a multiline
string
"""

'''
MULTILINE COMMENTS
'''
print(multiline)

# yOU CANNOT DO THIS IN PYTHON 
# print('Hii ' + age)

print('Hii '+ str(age))

print(f"Hii {age}") # This is known as f-string or formatted string

# ISSUE WITH FORMATING STRINGS
name = 'Chandrapal'
greetings = f"Hello {name}"
print(greetings)  # Hello Chandrapal
name = 'Ankit'
print(greetings)  # Hello Chandrapal

# so variable value change but no change in the greeting to solve this - 
greetings = "Hello {}"
fgreetings = greetings.format(name)
print(fgreetings)
name='Chandrapal'
fgreetings = greetings.format(name)
print(fgreetings)

finalgreeting = 'How are you {name}'
greetings = finalgreeting.format(name='Sayam')
print(greetings)

# another_greeting = f'How are you, {name1}?'
# print(another_greeting)  This will throw an error

name = 'Jose'
friend = 'Rolf'
phrase = name + ' is friends with ' + friend
print(phrase)