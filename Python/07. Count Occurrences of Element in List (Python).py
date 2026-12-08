l=list(map(int,input().split()))
v=int(input())
if v not in l:
    print("No Element Found")
else:
    print(l.count(v))    