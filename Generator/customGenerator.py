class FirstHundredGenerator:
    def __init__(self):
        self.number = 0

    def __next__(self):
        if self.number < 100:
            current = self.number
            self.number += 1
            return current
        else:
            raise StopIteration()
        
my_gen = FirstHundredGenerator()
print(my_gen.number)
print(next(my_gen))
print(my_gen.number)
# for i in range(100):
#   print(next(my_gen))  Throws Error

#Making the Generator as Iterable
# Approach 1
class FirstHundredIterable:
    def __iter__(self):
        return FirstHundredGenerator()
    
# Approach 2
class FirstHundredGenerator:
    def __init__(self):
        self.number = 0

    def __next__(self):
        if self.number < 100:
            current = self.number
            self.number += 1
            return current
        else:
            raise StopIteration()
    def __iter__(self):
        return self

print(sum(FirstHundredIterable()))

# Another Apprach to make Iterable
# Iterable can be made either by making the __iter__ or by implementing the __len__ and __getitem__

class AnotherIterable:
    def __init__(self):
        self.cars = ['Fiesta','Focus']

    def __len__(self):
        return len(self.cars)
    
    def __getitem__(self, i):
        return self.cars[i]
    
for car in AnotherIterable():
    print(car)
