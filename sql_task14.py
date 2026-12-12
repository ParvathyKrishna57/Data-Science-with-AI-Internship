import MySQLdb as db
con = db.connect('localhost','root','','datascience')
cur = con.cursor()
while True:
    print("1. Insert Student")
    print("2. Insert Mark")
    print("3. View Marklist")
    print("4. Search Student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))   
    if choice == 1:
        name = input("Enter Name: ")
        department = input("Enter Department: ")
        email = input("Enter Email: ")
        sem = input("Enter Semester: ")
        cur.execute("insert into Student_Reg(Name,Department,Email,Sem) values('%s','%s','%s','%s')" %(name,department,email,sem))
        con.commit()
        print("Student Inserted Successfully")

    elif choice == 2:
        rollno = input("Enter Roll No: ")
        mark = input("Enter Mark: ")
        cur.execute("insert into mark(RegNo,Mark) values('%s','%s')" %(rollno,mark))
        con.commit()
        print("Mark Inserted Successfully")

    elif choice == 3:
        cur.execute("""SELECT student_reg.RollNo,student_reg.Name,student_reg.Department,mark.Mark FROM student_reg JOIN mark ON student_reg.RollNo = mark.RegNo""")
        data = cur.fetchall()
        for i in data:
            print("Roll No:", i[0])
            print("Name:", i[1])
            print("Department:", i[2])
            print("Mark:", i[3])
            print("****************")

    elif choice == 4:
        rollno = input("Enter Roll No to Search: ")
        cur.execute("select * from student_reg where RollNo='%s'" % rollno)
        data = cur.fetchone()
        if data:
            print("Roll No:",data[0])
            print("Name:",data[1])
            print("Department:",data[2])
            print("Email:",data[3])
            print("Semester:",data[4])
        else:
            print("Student Not Found")
    elif choice == 5:
        print("exiting from the program..")
        break
    else:
        print("Invalid Choice")