def subject_marks(subjectmarks):
    # Sort the subject marks based on the second element (marks) in ascending order
    sorted_marks = sorted(subjectmarks, key=lambda x: x[1])
    return sorted_marks
