def count_tuplex(tuplex, value):
    """
    Count occurrences of a value in a tuple using a different approach.
    :param tuplex: The tuple to search in
    :param value: The value to count
    :return: The count of the value in the tuple
    """
    count = 0
    for item in tuplex:
        if item == value:
            count += 1
    return count
