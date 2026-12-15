l=list(map(int,input().split()))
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
count=0
        if fc==1:
            count+=1
if count==0:
    print("No Unique Elements")
else:
    print(count)    