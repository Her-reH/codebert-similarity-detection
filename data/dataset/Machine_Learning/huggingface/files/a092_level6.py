def validate_tuple(test_tup):
    """
    Check if all elements in the tuple are truthy.
    :param test_tup: The tuple to validate
    :return: True if all elements are truthy, False otherwise
    """
    for element in test_tup:
        if not element:
            return False
    return True
