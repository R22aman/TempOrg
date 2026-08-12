num=int(input())
for i in range(1,num+1):
    for j in range(1,num+1):
        if(i==1 or j==num or j==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()