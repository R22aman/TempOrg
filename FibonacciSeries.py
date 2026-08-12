def Function1(val):
    if val<=1:
        return 1
    return Function1(val-1)+Function1(val-2)
num=int(input())
arr=[]
for i in range(num+1):
    arr.append(str(Function1(i)))
print("0 "+" ".join(arr))