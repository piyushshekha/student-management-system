import database 
database.init_db()

while True:
    print("====== student Management system ======")
    print("1. add student ")
    print("2. view all students")
    print("3. update marks")
    print("4. delete student")
    print("5. search student by roll_no")
    print("6. exit")
    
    choice = input("Enter choice (1-6): ")
    if choice == "1": 
        roll = int(input("Enter roll no:"))
        student_exist = database.search_student_by_roll(roll)
        if student_exist:
            print("Error: student with this roll number alrady exists!")
        else:
            name = input("Enter name: ")
            while True:
                marks = float(input("Enter marks:"))
                if 0 <= marks <= 100:
                    break
                else:
                    print("Invalid marks please enter between 0 and 100.")
            city = input("Enter city: ")
            database.add_student(roll,name,marks,city)
    elif choice == "2":
        rows = database.view_all_students()
        for row in rows:
            print(f"roll no: {row[0]} | name: {row[1]} | city: {row[2]} | marks: {row[3]}")
            
    elif choice == "3":
        roll = int(input("Enter roll no:"))
        student= database.search_student_by_roll(roll)
        if not student:
            print("student does not exist!")
        else:
            while True:
                new_marks = float(input("Enter new marks:"))
                if 0 <= new_marks <= 100:
                    break
                else:
                    print("Error: student with this roll number alrady exists!")
            database.update_marks(roll,new_marks)
    elif choice == "4":
        roll_no = int(input("Enter roll no:"))
        student= database.search_student_by_roll(roll_no)
        if not student:
            print("student is not exist")
        else:
            confirm = input(f"are you sure you want to delete {student[1]}? (y/s):")
            if confirm.lower() == "y":
                database.delete_student(roll_no)
            else:
                print("delete cancelled")
    elif choice == "5":
        roll = int(input("Enter your roll no:"))
        row = database.search_student_by_roll(roll)    
        if row:
            print(f"roll no: {row[0]} | name: {row[1]} | city: {row[2]} | marks: {row[3]}")
        else:
            print("student is not exist")            
    elif choice == "6":
        print("goodby !")
        break
    else:
        print("Invalid choice! Enter 1-5.")        
        
