# While Loop
i=0
while i<10:
    print(i)
    i+=1

print('For Loop')
for i in range(1,20,3):
    print(i)

# Destructuring 
friends = [("Rolf", 25),("Anne", 37),("Charlie", 31),("Bob", 22)]

for name, age in friends:
    print(f"{name} is {age} years old")

# Iterating dictionary
friends = {"Rolf": 25,"Anne": 37,"Charlie": 31,"Bob": 22}

#Iterating dictionary keys
for friend in friends:
    print(friend)
#Iterating dictionary values
for friends_age in friends.values():
    print(friends_age)