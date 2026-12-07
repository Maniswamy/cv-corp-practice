l=list(map(int,input().split()))
index=int(input())
value=int(input())
l.insert(index,value)
for i in l:
    print(i)