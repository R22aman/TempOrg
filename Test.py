# tempArray=list(map(int,input().strip().split()))
# print(tempArray)
# def func(a,b):
#     try:
#         return a/b
#     except ZeroDivisionError:
#         return "inf"
#     finally:
#         print("done")
# print(func(10,0))
# for i in range(2,6):
#     if i%5==0:
#         print("found")
#         break
#     else:
#         print("not found")


'''this is try except else and finally'''

def func1(a,b):
    try:
        return a/b
    except :
        return "Cannot divide with Zero"
    else:
        print("this is else block")
    finally:
        print("this is finally block")

print(func1(10,0)) 

