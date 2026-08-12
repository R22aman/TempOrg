num=int(input())
answer=0
times=len(str(num))
temp=num
while temp:
    dig=temp%10
    answer+=dig**times
    temp//=10
print("YES" if num==answer else "NO")
print("Done")