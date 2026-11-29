a=input("enter first name:")
b=input("enter second name:")
c=input("enter third name")

with open("students.txt", "w") as file:
    file.write(a + "\n")
    file.write(b + "\n")
    file.write(c + "\n")



with open("students.txt","r") as file:
    for line in file:
        print(line.strip())