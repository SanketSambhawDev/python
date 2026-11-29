a=input("enter your name:")
b=input("enter the couse name:")
studen={
    "name":a,
    "course":b
}
import json as j
with open("student.json","w") as file:
    j.dump(studen,file)
with open("student.json","r") as file:
    studen=j.load(file)
    print(studen)    