import database 
database.init_db()

while True:
    print("====== student Management system ======")
    print("1. add student ")
    print("2. view all students")
    print("3. update marks")
    print("4. delete student")
    print("5. exit")
    
    choice = input("Enter choice (1-5): ")
    if choice == "1":
        roll = int(input("Enter roll no:"))
        name = input("Enter name: ")
        marks = float(input("Enter marks:"))
        city = input("Enter city: ")
        database.add_student(roll,name,marks,city)
    elif choice == "2":
        rows = database.view_all_students()
        for row in rows:
            print(f"roll no: {row[0]} | name: {row[1]} | city: {row[2]} | marks: {row[3]}")
            
    elif choice == "3":
        roll = int(input("Enter roll no:"))
        new_marks = float(input("Enter new marks:"))
        database.update_marks(roll,new_marks)
    elif choice == "4":
        roll_no = int(input("Enter roll no:"))
        database.delete_student(roll_no)
    elif choice == "5":
        print("goodby !")
        break
    else:
        print("Invalid choice! Enter 1-5.")        