import functools
user = {'username':'Chandrapal', 'access_level':'admin'}
def user_has_permission(access_level):
    def my_decorator(func):
        @functools.wraps(func)
        def secure_func(panel):
            if user.get('access_level') == access_level:
                return func(panel)
        return secure_func
    return my_decorator 
def my_function(panel):
    return f'Password for {panel } panel is 1234.'
# mf = user_has_permission('admin')
# sf = mf(my_function)
# sf('asdfasdfasdf')



# def a(*args, **kwargs):
#     pass

# @a
# def b():
#     pass

# # res = a(b)
# res = b()

print(my_function.__name__) # my_function
print(my_function('ADMIN')) # Password for panel is 1234.
# print(user_has_permission(my_function)) # <function my_function at 0x0000023ABDAEDBC0>