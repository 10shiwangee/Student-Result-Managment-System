students={}

while True:
    print("\n===== student Result Managment ====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Find Topper")
    print("5. Calculate Average")
    print("6. Delete Student")
    print("7. Update Student")
    print("8. Show Grades")
    print("9. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 9:
        print("Thank you for using Student Result Managment System!")
        break
    if choice == 1:
        name = input("Enter student name: ")
        marks = int(input("Enter student marks: "))
        students[name] = marks
        print("Student added successfully!")
    if choice == 2:
        for name in students:
            print(name, ":", students[name])

    if choice == 3:
        search_name = input("Enter student name you want to search: ")
        if search_name in students:
            print("Marks:", students[search_name])
        else:
            print("Student not found!")
    if choice == 4:
        highest_marks= 0
        topper_names = []
        for name,marks in students.items():
            if marks>highest_marks:
                highest_marks = marks
                topper_names = [name]
            elif marks == highest_marks:
                topper_names.append(name)

        print("Topper(s): " , "," .join(topper_names))   
        print("Higest Marks:" , highest_marks)     

    if choice == 5:
        no_of_student = len(students)

        if no_of_student ==0:
            print("Dictionary is empty")
        else:
            total_mark =0
            for name,marks in students.items():
                total_marks+=marks
            average = total_mark/no_of_student
            print("Average Mark: " , average)
    if choice == 6:
        student_name = input("Enter the name you want to delete")
        if student_name in students:
            del students[student_name]
            print("Deleted Successfully")
        else:
            print("Student not Found") 

    if choice == 7:
        update_name = input("Enter the name you want to update: ")
        if update_name in students:
            update_mark = int(input("Enter the marks you want to update: "))
            students[update_name] = update_mark
            print("Marks update successfully")
        else:
            print("Name not found")

    if choice == 8:
        for name,marks in students.items():
            if marks>=90:
                print(name, ":" ,marks, ": Grade A")
            elif marks>=80:
                 print(name, ":" ,marks, ": Grade B")
            elif marks>=70:
                print(name, ":" ,marks, ": Grade C")
            elif marks>=60:
                print(name, ":" ,marks, ": Grade D")
            else:
                print(name, ":" ,marks, ": Grade F")
                
                

    

            

        
       
