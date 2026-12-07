l=list(map(int,input().split()))
l1=l.copy()
for i in range(len(l1)):
    for j in range(i+1,len(l1)):
        if  l1[i]>l1[j]:
            l1[i],l1[j]=l1[j],l1[i]
if l==l1:
    print("SORTED")
else:
    print("NOT SORTED")                