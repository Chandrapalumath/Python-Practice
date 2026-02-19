import functools
user = {'username':'Chandrapal', 'access_level':'admin'}

def user_has_permission(func):
    @functools.wraps(func)
    def secure_func(panel):
        if user.get('access_level') == 'admin':
            return func(panel)
    return secure_func

@user_has_permission
def my_function(panel):
    return f'Password for {panel } panel is 1234.'

print(my_function.__name__) # my_function
print(my_function('ADMIN')) # Password for panel is 1234.
print(user_has_permission(my_function)) # <function my_function at 0x0000023ABDAEDBC0>