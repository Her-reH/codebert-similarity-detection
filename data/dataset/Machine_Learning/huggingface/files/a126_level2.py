def sort_subject_grades(grades):
    # grades = [('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)]
    grades.sort(key=lambda subject: subject[1])
    return grades
