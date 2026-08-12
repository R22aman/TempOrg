def Function1(val):
    if val==1:
        return 1
    return val*Function1(val-1)

num=int(input())
ans=Function1(num)
print(ans)