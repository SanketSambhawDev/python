def power(a,b):
    if b==0:
        return 1
    result=a*power(a,b-1)
    
    return result
    
print(power(2,4))