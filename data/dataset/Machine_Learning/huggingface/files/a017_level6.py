def filter_evens(lst):
    """
    Filters out odd numbers from the list and returns a new list with only even numbers.
    :param lst: The input list of integers
    :return: A list containing only even numbers
    """
    return [x for x in lst if x % 2 == 0]
