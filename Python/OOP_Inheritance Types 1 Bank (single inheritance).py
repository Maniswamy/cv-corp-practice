class Bank:
    def __init__(self,balance):
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amount):
        if self.balance<amount:
    def check_balance(self):
            print("Insufficient balance")
        else:    
            self.balance-=amount        
        print(self.balance)
class User(Bank):    
    def __init__(self,name,balance):
        super().__init__(balance)
        self.name=name
    def display(self):
        print(self.name) 
obj=User("mani",1000)
obj.display()
obj.deposit(500)
obj.withdraw(200)
obj.check_balance()           