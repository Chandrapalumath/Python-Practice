import time

def powers(limit):
    return [x**2 for x in range(limit)]

start = time.time()
print(start)
# powers(50000000) 
end = time.time()

print(end -start)

# To compare 2 statements we use
import timeit

print(timeit.timeit("[x**2 for x in range(10)]"))
print(timeit.timeit("list(map(lambda x: x**2, range(10)))"))