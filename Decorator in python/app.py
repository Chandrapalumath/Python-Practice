print(print('hii'))
# Inner Function Example
def parent():
    print("Printing from parent()")

    def first_child():
        print("Printing from first_child()")

    def second_child():
        print("Printing from second_child()")

    second_child()
    first_child()

parent()

# Returning function example
def parent(num):
    def first_child():
        return "Hi, I'm Elias"

    def second_child():
        return "Call me Ester"

    if num == 1:
        return first_child
    else:
        return second_child
    
def decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

def say_whee():
    print("Whee!")

say_whee = decorator(say_whee)
say_whee()

# Decorators.py
def do_twice(func):
    def wrapper_do_twice():
        func()
        func()
    return wrapper_do_twice


@do_twice
def say_whee():
    print("Whee!")

say_whee()

# Decorating function with argument
def do_twice(func):
    def wrapper_do_twice(name):
        func(name)
        func(name)
    return wrapper_do_twice

@do_twice
def say_whee(name):
    print(f"Whee! {name}")

say_whee("Sayam")

#EXAMPLE OF DECORATOR - function that extends the behaviour of other function
def add_sprinkles(func):
    def wrapper():
        print('Adding Sprinkles')
        func()
    return wrapper

@add_sprinkles
def get_ice_cream():
    print('Here is your ice-creame')

get_ice_cream()