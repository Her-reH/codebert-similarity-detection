def is_unique(elements):
    """
    Check if all elements in the tuple are unique.
    :param elements: The tuple to check for uniqueness
    :return: True if all elements are unique, False otherwise
    """
    return len(elements) == len(set(elements))
