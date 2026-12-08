class A:
    def display(self):
        print("A class")
class B(A):
    def display(self):
        print("B class")
class C(B):
    def display(self):
        print("C class")
obj=C()
obj.display()
print(C.mro())