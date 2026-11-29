limit=(int(input("enter a number:")))
def fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 1
    result=fibonacci(n-1)+fibonacci(n-2)
    return result
for n in range(0,8):
   a= (fibonacci(n))
   if a<=limit:
       print(a)
   else:
       break