n=int(input("enter the number:"))
def reverse(n):
    if n==0:
        return 0
    return (n % 10)*10 + reverse(n // 10)
print(reverse(n))