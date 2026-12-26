from add_student import add_student
from edit_marks import edit_marks
from show_all import show_all
from top_three import top_three


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. Edit Marks")
    print("3. Show All Students")
    print("4. Show Top Three")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        edit_marks()

    elif choice == "3":
        show_all()

    elif choice == "4":
        top_three()

    elif choice == "5":
        print("Program Closed!")
        break

    else:
        print("Invalid Choice!")