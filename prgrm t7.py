myclass=[]
while True:
    name=input("Enter name:")
    age=int(input("Enter age:"))
    m1=int(input("Enter mark of English:"))
    m2=int(input("Enter mark of Hindi:"))
    m3=int(input("Enter mark of Malayalam:"))
    d={"name":name,"age":age,"m1":m1,"m2":m2,"m3":m3}
    myclass.append(d)
    choice=input("continue(yes/no):")
    if choice != "yes":
        print("stop")
        break
    else:
        print("continue")
search=input("Enter the name to search")
for stud in myclass:
    if stud["name"]==search:
        print(stud)
        break
else:
    print("Student is not found!!!")
