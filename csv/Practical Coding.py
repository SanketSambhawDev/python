a=input("enter the first name:")
b=int(input("enter the first age:"))
p=input("enter the second name:")
q=int(input("enter the second age"))
import csv as c
with open("student.csv","w",newline="") as files:
    data=c.writer(files)
    data.writerow(["name","age"])
    data.writerow([a,b])
    data.writerow([p,q])

with open("student.csv","r") as files:
    data=c.DictReader(files)
    for row in data:
        print(row["name"])
        print(row["age"])


