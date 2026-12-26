students = []

def add_student():

    name = input("Enter Student Name: ")
    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll Number Already Exists!")
            return

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": {}
    }

    students.append(student)

    print("Student Added Successfully!")