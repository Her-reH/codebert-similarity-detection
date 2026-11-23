def is_increasing_sequence(numbers):
    """
    Check if the given list of numbers is in increasing order.
    :param numbers: List of integers to check
    :return: True if the list is in increasing order, False otherwise
    """
    for i in range(1, len(numbers)):
        if numbers[i] <= numbers[i - 1]:
            return False
    return True
