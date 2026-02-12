class A:
    def __init__(self):
        print('Hii constructor called')

    def __del__(self):
        print("Destructor called")

 
a = A()



"""
1. Initialization and Construction
__new__: To get called in an object's instantiation.
__init__: To get called by the __new__ method.
__del__: It is the destructor.
2. Numeric magic methods
__trunc__(self): Implements behavior for math.trunc()
__round__(self,n): Implements behavior for the built-in round()
__abs__(self): Implements behavior for the built-in abs()
__neg__(self): Implements behavior for negation
__pos__(self): Implements behavior for unary positive 
3. Arithmetic operators
__add__(self, other): Implements behavior for the + operator (addition).
__sub__(self, other): Implements behavior for the - operator (subtraction).
__mul__(self, other): Implements behavior for the * operator (multiplication).
__truediv__(self, other): Implements behavior for the / operator (true division).
__mod__(self, other): Implements behavior for the % operator (modulus).
4. String Magic Methods
__str__(self): Defines behavior for when str() is called on an instance of your class.
__repr__(self): To get called by built-int repr() method to return a machine readable representation of a type.
__hash__(self): It has to return an integer, and its result is used for quick key comparison in dictionaries.
__bool__(self): Returns True or False to determine the truth value of an object, used in conditions and bool() calls.
__dir__(self): This method to return a list of attributes of a class.
5. Comparison magic methods
__eq__(self, other): Defines behavior for the equality operator, ==.
__ne__(self, other): Defines behavior for the inequality operator, !=.
__lt__(self, other): Defines behavior for the less-than operator, <.
__gt__(self, other): Defines behavior for the greater-than operator, >.
__ge__(self, other): Defines behavior for the greater-than-or-equal-to operator, >=.

"""