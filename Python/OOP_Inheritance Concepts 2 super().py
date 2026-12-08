class A:
    def show(self):
class B(A):
    def show(self):
        print("A class")
        print("B class")
        super().show()
obj=B()
obj.show()