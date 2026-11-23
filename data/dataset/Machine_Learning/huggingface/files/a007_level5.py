def filter_students(students, height, weight):
    filtered = {}
    for key, value in students.items():
        if value[0] >= height and value[1] >= weight:
            filtered[key] = value
    return filtered
