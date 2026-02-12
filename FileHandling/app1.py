import os

base_dir = os.path.dirname(__file__)   # folder where app1.py lives
file_path = os.path.join(base_dir, "data.txt")


name = input('Enter your name ')
my_file = open(file_path, 'w')
my_file.write(name)
my_file.close()

my_file = open(file_path, 'r')
file_content = my_file.read()

print(file_content)
my_file.close()