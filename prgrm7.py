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
print(myclass)

for stud in myclass:
    print("Name  :",stud["name"])
    print("Age  :",stud["age"])
    print("Mark1 :",stud["m1"])
    print("Mark2  :",stud["m2"])
    print("Mark3:",stud["m3"])
    print("Total :", int(stud[m1])+int(stud[m2])+int(stud[m3]))
    print("")
