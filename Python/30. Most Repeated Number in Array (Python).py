l=list(map(int,input().split()))
h=0
for i in range(len(l)):
    c=0
    for j in range(i+1):
        if l[j]==l[i]:
            c+=1
    if c==1:
        fc=0
        for k in l:
            if k==l[i]:
                fc+=1
        if fc>h:
v=0
            h=fc
            v=l[i]
if h==1:
    print("NO such number exists")
else:                
    print(v)            