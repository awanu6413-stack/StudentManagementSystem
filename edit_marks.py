from add_student import students

subjects = ["English", "Math", "Computer"]

def edit_marks():

    roll_no = input("Enter Roll Number: ")

    for student in students:

        if student["roll_no"] == roll_no:

            for subject in subjects:

                while True:
                    try:
                        marks = int(input(f"Enter {subject} Marks: "))

                        if 0 <= marks <= 100:
                            student["marks"][subject] = marks
                            break

                        else:
                            print("Marks must be between 0 and 100!")

                    except ValueError:
                        print("Enter Numbers Only!")

            print("Marks Updated Successfully!")
            return

    print("Student Not Found!")