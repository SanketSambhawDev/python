n=int(input("enter a number:"))
def drome(n,reversed_num=0):
    if n==0:
        return reversed_num

    return drome(n // 10, reversed_num * 10 + n % 10)
A=drome(n)
if A==n:
     print(True)
else:
    print(False)    
    