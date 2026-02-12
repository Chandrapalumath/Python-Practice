class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
    
    def __repr__(self):
        return f'<Car {self.make} {self.model}>'

class Garage:
    def __init__(self):
        self.cars = []

    def __len__(self):
        return len(self.cars)
    
    def add_car(self,car):
        if not isinstance(car, Car):
            raise TypeError(f'Tried to add a `{car.__class__.__name__}` to the garage but you can only add Car object')
        self.cars.append(car)
    
ford = Garage()
try:
    ford.add_car('Fiesta') # Throws an error
except TypeError:
    print('AN Error Occured')
else:
    print('Error does not occured then only it runs but do not provide finally')
finally:
    print('I Always runs')
car = Car('Ford','Feista')
ford.add_car(car)
print(len(ford))   
