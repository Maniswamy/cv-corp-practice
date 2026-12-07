l=list(map(int,input().split()))
for i in l:
    next=i+1
    while True:
        for j in range(1,next+1):
            if next%j==0:
                fc+=1
        fc=0
        if fc==2:
            print(next,end=" ")
            break
        else:
            next+=1
    if i<0:
        i=abs(i)
        