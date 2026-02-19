# MRO (Method Resolution Order)

# Python uses C3 Linearization Algorithm to determine method lookup order.

class Father:
    def skills(self):
        print("Gardening")

class Mother:
    def skills(self):
        print("Cooking")

class Child(Father, Mother):
    pass

c = Child()
c.skills()
