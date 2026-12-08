class Employee:
    def salary(self):
class Manager(Employee):
    def salary(self):
        total=super().salary()+500
obj=Employee()
        print(total)
obj1=Manager()
# obj.salary()
obj1.salary()
        base_salary=100000
        print(base_salary)
        return base_salary