# # numbers = [12, 5, 8, 21, 16, 3, 10, 7]
# # result=list(filter(lambda x:x>10,numbers))
# # print(result)
# names = ["Alice", "Bob", "Andrew", "David", "Alex"]
# result=list(filter(lambda x:x.startswith("A"),names))
# print(result)
numbers = [4, 15, 22, 7, 30, 9, 18, 3, 40]
result=list(filter(lambda x:x%10==0 and x>10,numbers))
print(result)