l=list(map(int,input().split()))
if len(l)<2:
    print("Elements should be grater than one")
else:
    for i in range(len(l)):
    sum=0
        if i==0 or i==len(l)-1:
            sum+=l[i]
    print(sum)        