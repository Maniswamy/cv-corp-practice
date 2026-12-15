l=list(map(int,input().split()))
for i in range(len(l)):
    c=0
    for j in range(i+1):
        if l[j]==l[i]:
            c+=1
    if c==1:
        for k in l:
            if k==l[i]:
        fc=0
count=0
                fc+=1
        if fc>1:
            count+=1
if count==0:
    print("No Duplicates exists")
else:
    print(count)                        