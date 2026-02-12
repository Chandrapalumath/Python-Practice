def greet():
    print('Hello')

hello = greet

hello()


def average(seq):
    return sum(seq) / len(seq)

# the same dunction as lambda function

avg = lambda seq: sum(seq) / len(seq)
total = lambda seq: sum(seq) 
top = lambda seq: max(seq)

operations = {
    "average":avg,
    "total":total,
    "top":top
}

# The above code can be written as 
"""

operations = {
    "average":lambda seq: sum(seq) / len(seq),
    "total": lambda seq: sum(seq) ,
    "top": lambda seq: max(seq)
}

"""

students = [
    {"name":"Rolf", "grades":(67, 90, 95, 100)},
    {"name":"Bob", "grades":(56, 78, 80, 90)},
    {"name":"Jen", "grades":(98, 90, 95, 99)},
    {"name":"Anne", "grades":(100, 100, 95, 100)},
]

for student in students:
    name = student["name"]
    grades = student["grades"]

    print(f"Student: {name}")
    operation = input("Enter 'average', 'total', or 'top': ")

    # if operation == "average":
    #     print(avg(grades))

    # if operation == "total":
    #     print(total(grades)) 

    # if operation == "top":
    #     print(top(grades))

    operation_function = operations[operation]
    print(operation_function(grades))
