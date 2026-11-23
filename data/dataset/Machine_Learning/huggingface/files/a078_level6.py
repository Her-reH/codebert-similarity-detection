def find_largest_negative(numbers):
    """
    Find the largest negative number in a list.
    :param numbers: List of numbers to search through
    :return: The largest negative number, or None if no negatives exist
    """
    negatives = [num for num in numbers if num < 0]
    if not negatives:
        return None
    return max(negatives)
