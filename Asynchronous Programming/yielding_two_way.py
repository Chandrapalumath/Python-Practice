from collections import deque

friends = deque(('Rolf', 'Jose', 'Charlie', 'Jen', 'Anna'))

def get_friend():
    yield from friends

g = get_friend()
print(next(g))