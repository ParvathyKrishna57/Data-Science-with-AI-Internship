import func1 as fn
while True:
    print("\n Menu driven Program ")
    print("1 . addition")
    print("2 . subtract")
    print("3 . multiply")
    print("4 . division")
    print("5 . Exit")
    choice=int(input("Enter your choice"))
    if choice == 5:
        print("Exiting the program...")
        break
    a=int(input("Enter first digit: "))
    b=int(input("Enter second digit: "))
    if choice == 1:
        print("Result : ",fn.add(a,b))
    elif choice == 2:
        print("Result :",fn.sub(a,b))
    elif choice == 3:
        print("Result :",fn.multi(a,b))
    elif choice == 4:
        print("Result :",fn.div(a,b))
    else:
        print("Invalid choice !")
        
    
