import os

base_dir = os.path.dirname(__file__)   # folder where app1.py lives
friends_file_path = os.path.join(base_dir, "people.txt")
nearby_friends_file_path = os.path.join(base_dir, "nearby_friends.txt")

friends = input('Enter three friend names, seperated by commas (no spaces, please) :').split(',')

people = open(friends_file_path,'r')
people_nearby = [line.strip() for line in people.readlines()]

people.close()

friends_set = set(friends)
people_nearby_set = set(people_nearby)

friends_nearby_set = friends_set.intersection(people_nearby_set)

nearby_friends_file = open(nearby_friends_file_path,'w')

for friend in friends_nearby_set:
    print(f'{friend} is nearby! Meet up with them.')
    nearby_friends_file.write(f'{friend}\n')

nearby_friends_file.close()
