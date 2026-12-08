l=list(map(int,input().split()))
sum=0
c=0
for i in l:
    if i%2==1:
        sum+=i
        c+=1
if c==0:
    print("No Odd Numbers")
else:
    print(f"{sum/c:.2f}")            