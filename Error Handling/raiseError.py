class Garage:
    def __init__(self):
        self.cars = []

    def __len__(self):
        return len(self.cars)
    
    def add_car(self,car):
        raise NotImplementedError("We can't add cars to the garage yet")
    
ford = Garage()
# ford.add_car('Fiesta') # Throws thw not implemented error
print(len(ford))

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
# ford.add_car('Fiesta') # Throws an error
car = Car('Ford','Feista')
ford.add_car(car)
print(len(ford))   
