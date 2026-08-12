num=int(input())
counter=1
for i in range(0,num):
    for j in range(0,i+1):
        print(counter,end=" ")
        counter+=1
    print()