
from add_student import students
from percentage_grade import percentage, grade

subjects = ["English", "Math", "Computer"]


def show_all():

    if not students:
        print("No Students Found!")
        return

    for student in students:

        print("\n--------------------")

        print("Name:", student["name"])
        print("Roll Number:", student["roll_no"])

        print("\n----- SUBJECTS & MARKS -----")

        for subject in subjects:
            marks = student["marks"].get(subject, "Not Entered")
            print(subject, ":", marks)

        per = percentage(student)

        if per is not None:
            print("\nPercentage:", round(per, 2), "%")
            print("Grade:", grade(per))

        else:
            print("Marks Not Entered Yet!")
