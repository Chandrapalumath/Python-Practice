import functools
user = {'username':'Chandrapal', 'access_level':'admin'}

def user_has_permission(func):
    @functools.wraps(func)
    def secure_func(*args, **kwargs):
        if user.get('access_level') == 'admin':
            return func(*args, **kwargs)
    return secure_func

@user_has_permission
def my_function(panel):
    return f'Password for {panel } panel is 1234.'

"""
@user_has_permission
def my_function2():
    return f'Password for panel is 1234.'

the above function will throw an type error since in the secure function we want the 
argument in the decortor but we are not providing the argument at the time of calling so 
inorder to solve this issue that my function will run for all of the cases then we make it 
generic using the *args and **kwargs in the secure function 

The args is for tuple like values
and kwargs is for dictionary like named values
"""
@user_has_permission
def my_function2():
    return f'Password for panel is 1234.'

print(my_function.__name__) # my_function
print(my_function('ADMIN')) # Password for panel is 1234.
print(my_function2()) 
print(user_has_permission(my_function)) # <function my_function at 0x0000023ABDAEDBC0>