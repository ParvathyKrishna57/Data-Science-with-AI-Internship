myclass=[]
while True:
    name=input("Enter name:")
    age=int(input("Enter age:"))
    m1=int(input("Enter mark of English:"))
    m2=int(input("Enter mark of Hindi:"))
    m3=int(input("Enter mark of Malayalam:"))
    total=m1+m2+m3
    d={"name":name,"age":age,"m1":m1,"m2":m2,"m3":m3,"total":total}
    myclass.append(d)
    choice=input("continue(yes/no):")
    if choice != "yes":
        print("stop")
        break
    else:
        print("continue")
print(myclass)

