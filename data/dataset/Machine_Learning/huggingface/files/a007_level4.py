def filter_data(students, h, w):
    filtered_students = {}
    for student_id, student_data in students.items():
        if student_data[0] >= h and student_data[1] >= w:
            filtered_students[student_id] = student_data
    return filtered_students
