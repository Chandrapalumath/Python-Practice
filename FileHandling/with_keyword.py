# The with keyword is similar to the using keyword in c sharp 
# for this we do not manually need to write file.close the program
# cotext automatically closes the connection when reach to the enf of with defination
# This can also be used with db and it simplifies the code
import json
cars=[]
with open('cars_json.txt','w') as file:
    json.dump(cars, file)

# You do need to write 
file.close()

