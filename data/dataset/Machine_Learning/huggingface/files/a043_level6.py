def remove_duplicate_rows(data):
    """
    Remove duplicate rows from a list of lists by converting each row to a tuple of unique elements.
    :param data: List of lists to process
    :return: Set of unique rows
    """
    unique_rows = set()
    for row in data:
        # Convert each row to a tuple of unique elements and add to the set
        unique_rows.add(tuple(sorted(set(row))))
    return unique_rows
