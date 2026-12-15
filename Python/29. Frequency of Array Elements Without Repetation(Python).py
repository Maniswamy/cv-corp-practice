l=list(map(int,input().split()))
for i in range(len(l)):
    c=0
    for j in range(i+1):
        if l[i]==l[j]:
            c+=1
    if c==1:
        for k in l:
        fc=0
            if k==l[i]:
                fc+=1
        print(l[i],"->",fc)            