n = int(input("Enter the number: "))

def reverse(n, reversed_num=0):
    if n == 0:
        return reversed_num

    return reverse(n // 10, reversed_num * 10 + n % 10)

print(reverse(n))