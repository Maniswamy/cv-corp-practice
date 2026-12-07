l=list(map(int,input().split()))
if len(l)<5:
    print("Invalid Inputs")
else:
    l.reverse() 
    print(*l)   