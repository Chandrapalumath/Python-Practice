from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass 
    
    
    @abstractmethod
    def name(self):
        pass 


    def walk(self):
        print('Walking...')

class Dog(Animal):
    def __init__(self, name, age):
        self._name1 = name
        self.age1 = age
    def sound(self):
        return "Bark"
    
    @property
    def name(self):
        self.x = 10
        return self._name1
    
    @property
    def age(self):
        return self.age
    
    @age.setter
    def age(self, val):
        self.age1 = val

    @name.setter
    def name(self, value):
        self._name1 = value

    def walk(self):
        print('DOG Walking...')

dog = Dog('Sheru', 10)
print(dog.sound())
print(dog.name)
dog.name = 'asdf'
dog.age = 10
print(dog.name)
dog.walk()

# animal = Animal()  
# TypeError: Can't instantiate abstract class Animal with abstract methods make_sound