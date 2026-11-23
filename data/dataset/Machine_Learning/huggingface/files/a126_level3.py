def subject_marks(subjectmarks):
    # Sort the list of tuples based on the second element (marks)
    subjectmarks.sort(key = lambda x: x[1])
    # Return the sorted list
    return subjectmarks
