friends_last_seen = {
    'Rolf': 31,
    'Jen': 1,
    'Anne': 7
}

print(id(friends_last_seen))

friends_last_seen = {
    'Rolf': 31,
    'Jen': 1,
    'Anne': 7
}

print(id(friends_last_seen))

friends = friends_last_seen
print(id(friends)) # Points to same id
friends['Rolf'] = 0
print(id(friends))
print(friends_last_seen['Rolf'])

# int, string, float, tuple these are immutable you cannot change them

age = 20

def increase_age(current_age):
    current_age = current_age + 1

print(id(age))
increase_age(age)
print(id(age)) # remains same
print(age) # Remains 20


primes = [2, 3, 5]

print(id(primes))
# primes = primes # Points to same id
# primes = primes + [7,11] # Points to different id
primes+= [7, 11] # points to same id
print(id(primes))

s = 'Chandrapal'
print(s)
print(id(s))
s= s.lower() # points to different id 
print(id(s))
s = 'Chandra pal'
s1 = 'Chandra pal'
print('String Immutability : ', id(s) == id(s1))
print(id(s))
print(id(s1))

#STRING INTERN
import sys

a = sys.intern("Chandra pal")
b = sys.intern("Chandra pal")

print(id(a) == id(b)) 

# Default Parameter Mutability
def create_account(name: str, holder: str, account_holders: list = []):
    account_holders.append(holder)

    return {
        'name': name,
        'main_account_holder': holder,
        'account_holders': account_holders
    }

a1 = create_account('checking', 'Rolf')
a2 = create_account('savings', 'Jen')

print(a2)
"""
{'name': 'savings', 'main_account_holder': 'Jen', 'account_holders': ['Rolf', 'Jen']}
This is the output of the above line since we haven;t provided the Rolf in the second call
then also in the output. BECAUSE the memory to list is allocated only one time in case of default so
you are able to see 2 data so this is the default paramater immutability

The solution to the problem is:

"""
def create_account(name: str, holder: str, account_holders = None):
    if not account_holders:
        account_holders = []
    account_holders.append(holder)

    return {
        'name': name,
        'main_account_holder': holder,
        'account_holders': account_holders
    }

a1 = create_account('checking', 'Rolf')
a2 = create_account('savings', 'Jen', ['Rolf'])
print(a2)


def create_account(name: str, holder: str, account_holders = 0):
    account_holders += 1

    return {
        'name': name,
        'main_account_holder': holder,
        'account_holders': account_holders
    }

a1 = create_account('checking', 'Rolf')
a2 = create_account('savings', 'Jen')

print(a2)