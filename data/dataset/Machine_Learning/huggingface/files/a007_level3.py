def filter_data(students, h, w):
    # Create a dictionary with students who meet the height and weight criteria
    result = {k: s for k, s in students.items() if s[0] >= h and s[1] >= w}
    # Return the filtered dictionary
    return result
