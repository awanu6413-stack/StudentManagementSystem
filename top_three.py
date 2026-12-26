from add_student import students
from percentage_grade import percentage, grade


def top_three():

    result = []

    for student in students:

        per = percentage(student)

        if per is not None:
            result.append((student, per))

    result.sort(key=lambda x: x[1], reverse=True)

    print("\n===== TOP THREE STUDENTS =====")

    if not result:
        print("No Complete Results Found!")
        return

    for position, (student, per) in enumerate(result[:3], start=1):

        print("\nPosition:", position)
        print("Name:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Percentage:", round(per, 2), "%")
        print("Grade:", grade(per))