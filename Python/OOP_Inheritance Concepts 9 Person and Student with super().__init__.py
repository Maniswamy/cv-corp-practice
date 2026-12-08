class Person:
    def __init__(self,name):
        self.name=name
class Student(Person):
    def __init__(self,name,roll):
        super().__init__(name)
        self.roll=roll
obj=Student("mani",21)
print(obj.name)
print(obj.roll)        