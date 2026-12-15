l=list(map(int,input().split()))
for i in range(len(l)):
    for j in  range(i+1):
    c=0
        if l[i]==l[j]:
            c+=1
    print(l[i],"->",c)        