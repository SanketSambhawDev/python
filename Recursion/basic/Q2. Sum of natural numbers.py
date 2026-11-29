
def add(n):
    if n==0:
        return 0
    result=n+add(n-1)
    print(result)
    return result
add(5)
