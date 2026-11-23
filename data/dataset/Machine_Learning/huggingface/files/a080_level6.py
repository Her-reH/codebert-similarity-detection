def find_smallest_elements(elements, count):
    """
    Find the smallest 'count' elements in a list using sorting.
    :param elements: The list of numbers
    :param count: The number of smallest elements to find
    :return: A list of the smallest 'count' elements
    """
    sorted_elements = sorted(elements)
    return sorted_elements[:count]
