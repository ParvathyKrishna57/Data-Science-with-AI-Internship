myclass=[]
while True:
    name=input("Enter name:")
    age=int(input("Enter age:"))
    address=input("Enter address:")
    d={"name":name,"age":age,"address":address}
    myclass.append(d)
    choice=input("continue(yes/no):")
    if choice != "yes":
        print("stop")
        break
    else:
        print("continue")
print(myclass)
