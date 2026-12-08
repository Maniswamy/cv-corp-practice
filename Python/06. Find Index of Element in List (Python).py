l=list(map(int,input().split()))
key=int(input())
if key not in l:
    print("No Element Found")
else:
    for i in range(len(l)):
        if l[i]==key:
            print(i,end=" ")    