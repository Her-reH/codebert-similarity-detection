def get_minimum_value(numbers):
    """
    Find the minimum value in a list using a loop.
    :param numbers: The list of numbers to find the minimum from
    :return: The minimum value in the list
    """
    if not numbers:
        return None
    minimum = numbers[0]
    for num in numbers:
        if num < minimum:
            minimum = num
    return minimum
