n=int(input("entyer the number:"))
def product(n):
    if n==0:
        return 1
    return n%10 * product(n//10)
if n==0:
    print(0)
else:
 print(product(n))