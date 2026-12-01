def calculator(a,b,operation):
   return operation(a,b)
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
print(calculator(10,5,add))    
print(calculator(10,5,subtract))    