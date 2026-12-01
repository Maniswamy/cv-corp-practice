def is_even(num):
    if num%2==0:
        return True
    else:
        return False
def check(x,num):
    return x(num)
print(check(is_even,7))