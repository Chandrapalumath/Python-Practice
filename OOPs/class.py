class Dog:
    species = "Canine"  # Class attribute

    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age  # Instance attribute

# Creating an object of the Dog class
dog1 = Dog("Buddy", 3)

print(dog1.name) 
print(dog1.species)

class Student:
    name = ''
    grades = ''
    def __init__(self, new_name, new_grades):
        self.name = new_name
        self.grades = new_grades

    def average(self):
        return sum(self.grades) / len(self.grades)
    
student_one = Student('Rolf Smith', [70, 88, 90, 99])
print(student_one.name)

# To call average method we do have 2 ways
print(student_one.average())
print(Student.average(student_one))
print(student_one)