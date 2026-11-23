def sort_subject_marks(subjectmarks):
    # Sort the subject marks based on the second element (marks) in ascending order
    sorted_marks = sorted(subjectmarks, key=lambda subject: subject[1])
    return sorted_marks
