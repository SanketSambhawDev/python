numbers = [2, 4, 6, 9, 10]
print(any(x%2!=0 for x in numbers))
numbers = [12, 18, 24, 30, 36]
print(all(x%6==0 for x in numbers))