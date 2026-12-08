class Father:
    def skills(self):
        print("father class")
class Mother:
    def skills(self):
        print("mother class")
class Child(Father,Mother):
    pass
obj=Child()    
obj.skills()
print(Child.mro())