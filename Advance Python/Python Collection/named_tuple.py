"""
A namedtuple is another object that we can use like a tuple, where each of the elements of the tuple has a name. In addition, the tuple itself also has a name.

It improves on tuples by making more explicit what it means.

Take this as an example using normal tuples:
"""
from collections import namedtuple

# account = ('Saving', 1000)

Account = namedtuple('Amount',['name','balance'])

account = Account('Checking', 1850.90)
print(account.name)
print(account.balance)

name, balance = account  # tuple destructuring

Account('checking', balance=1850.90)  # use positional or named arguments

Account._make(('checking', 1850.90))

accounts = [
    ('checking', 1850.90),
    ('savings', 3658.00),
    ('credit', -450.00)
]

account_tuples = map(Account._make, accounts)
for name,balance in account_tuples:
    print(f"{name} : {balance}")
account._asdict()  # returns an OrderedDict representing the tuple