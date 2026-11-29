def countup(n):
    if n==0:
        return 0
    
    countup(n-1)
    print(n)
    
print(countup(5))