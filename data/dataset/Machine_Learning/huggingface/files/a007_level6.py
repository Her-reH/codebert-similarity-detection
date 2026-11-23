def filter_students_by_size(students, height, weight):
    """
    Filters students based on minimum height and weight requirements.
    :param students: Dictionary of students with their height and weight
    :param height: Minimum height requirement
    :param weight: Minimum weight requirement
    :return: Filtered dictionary of students
    """
    filtered_students = {}
    for student, dimensions in students.items():
        if dimensions[0] >= height and dimensions[1] >= weight:
            filtered_students[student] = dimensions
    return filtered_students
