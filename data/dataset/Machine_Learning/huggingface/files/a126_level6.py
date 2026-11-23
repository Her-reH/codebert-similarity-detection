def sort_subject_marks(subjectmarks):
    """
    Sort a list of subject marks based on the marks in ascending order.
    :param subjectmarks: List of tuples containing subject names and marks
    :return: Sorted list of subject marks
    """
    # Use a custom sorting algorithm (bubble sort) instead of the built-in sort function
    n = len(subjectmarks)
    for i in range(n):
        for j in range(0, n - i - 1):
            if subjectmarks[j][1] > subjectmarks[j + 1][1]:
                # Swap the tuples
                subjectmarks[j], subjectmarks[j + 1] = subjectmarks[j + 1], subjectmarks[j]
    return subjectmarks
