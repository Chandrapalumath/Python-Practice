def hundred_numbers():
    i=0
    while i<100:
        yield i
        i+=1
g = hundred_numbers()
print(next(g)) # 0
print(next(g)) # 1
print(list(g)) # 2 to 99 

# RANDOM NUMBER GENERATOR - 
import random

def random_numbers(start, end):
    while True: 
        yield random.randint(start, end)

g = random_numbers(1, 100)

print(next(g))  # random number
print(next(g))  # random number
print(next(g))  # random number
