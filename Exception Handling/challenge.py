
try:
    a=int(input("enter the first number"))
    b=int(input("enter the second number:"))

    c=a/b
except ValueError:
    print("invalid number input")
except ZeroDivisionError:
    print("not devisible")
else:
    print("Division successful",c)
finally:
    print("Program ended")
