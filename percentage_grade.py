from add_student import students

subjects = ["English", "Math", "Computer"]


def percentage(student):

    if len(student["marks"]) != len(subjects):
        return None

    total = sum(student["marks"].values())

    return total / len(subjects)


def grade(per):

    if per >= 80:
        return "A+"

    elif per >= 70:
        return "A"

    elif per >= 60:
        return "B"

    elif per >= 50:
        return "C"

    elif per >= 40:
        return "D"

    else:
        return "Fail"