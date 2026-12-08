l=list(map(int,input().split()))
index=int(input())
if -len(l)<=index<len(l):
    l.pop(index) 
    print(*l)   
    
    print("Invalid Index Input")
else: