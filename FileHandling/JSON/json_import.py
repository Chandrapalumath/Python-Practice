import json
import os

base_dir = os.path.dirname(__file__)   # folder where app1.py lives
file_path = os.path.join(base_dir, "friend_json.txt")

file = open(file_path,'r')
file_contents = json.load(file) # read file and convert it to dictionary

file.close()

print(file_contents['friends'][0])

cars = [
    {'make': 'Ford', 'model':'Fiesta'},
    {'make': 'Ford', 'model':'Focus'}
]

file_path = os.path.join(base_dir, "cars_json.txt")
file = open(file_path, 'w')
json.dump(cars, file)
file.close()

