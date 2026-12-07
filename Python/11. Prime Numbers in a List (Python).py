l=list(map(int,input().split()))
for i in l:
    fc=0
    for j in range(1,i+1):
        if i%j==0:
            fc+=1
    if fc==2:
        print(i,end=" ")   
        c+=1
c=0
if c==0:
    print("No Prime Numbers")