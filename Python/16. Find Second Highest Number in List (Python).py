l=list(map(int,input().split()))
h1=float("-inf")
h2=h1
for i in l:
    if i>h1:
        h2=h1
        h1=i
    elif i>h2 and i<h1:
        h2=i    
print(h2)        