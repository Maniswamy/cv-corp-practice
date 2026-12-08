class Vehicle:
    pass
class Car(Vehicle):
    def wheels(self):
        print("4 wheels")
class Bike(Vehicle):
    def wheels(self):
        print("2 wheels")
obj1=Bike()
obj2=Car()
obj1.wheels()
obj2.wheels()