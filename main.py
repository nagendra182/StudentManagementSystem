while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")

        with open("students.txt", "a") as file:
            file.write(name + "\n")

        print("Student Added Successfully!")

    elif choice == "2":
        print("\n--- Student List ---")

        try:
            with open("students.txt", "r") as file:
                students = file.read()

                if students:
                    print(students)
                else:
                    print("No students found.")

        except FileNotFoundError:
            print("No students found.")

    elif choice == "3":
        search_name = input("Enter Student Name to Search: ")

        try:
            with open("students.txt", "r") as file:
                students = file.readlines()

                found = False

                for student in students:
                    if student.strip().lower() == search_name.lower():
                        found = True
                        break

                if found:
                    print("Student Found!")
                else:
                    print("Student Not Found!")

        except FileNotFoundError:
            print("No students found.")

    elif choice == "4":
        delete_name = input("Enter Student Name to Delete: ")

        try:
            with open("students.txt", "r") as file:
                students = file.readlines()

            found = False

            with open("students.txt", "w") as file:
                for student in students:
                    if student.strip().lower() != delete_name.lower():
                        file.write(student)
                    else:
                        found = True

            if found:
                print("Student Deleted Successfully!")
            else:
                print("Student Not Found!")

        except FileNotFoundError:
            print("No students found.")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")