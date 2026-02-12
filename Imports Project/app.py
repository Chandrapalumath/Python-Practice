import file_operations
# from file_operations import save_to_file
from file_operations import read_file
file_operations.save_to_file('Chandrapal','data.txt')

print(read_file('data.txt'))