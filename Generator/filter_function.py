def starts_with_r(friend):
    return friend.startswith('R')

friends = ['Rolf','Jose','Randy','Anna','Mary']
start_with_r = filter(starts_with_r, friends) # arg1 : function that returns true or false

# print(next(start_with_r)) -> Rolf
# print(next(start_with_r)) -> Randy

print(list(start_with_r)) # -> ['Rolf' , 'Randy']
print(list(start_with_r)) # -> []

start_with_r = filter(lambda friend: friend.startswith('R'), friends)

another_starts_with_r = (f for f in friends if f.startswith('R'))
