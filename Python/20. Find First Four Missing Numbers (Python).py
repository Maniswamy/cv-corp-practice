l=list(map(int,input().split()))
c=0
small=float("inf")
for i in l:
    if i<small:
        small=i
while c<4:
m=small+1        
    if m not in l:
        print(m,end=" ")
        c+=1
        
    m+=1
            