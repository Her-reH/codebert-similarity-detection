def verify_unique(elements):
    """
    Check if all elements in the tuple are unique.
    :param elements: The tuple to verify
    :return: True if all elements are unique, False otherwise
    """
    seen = set()
    for item in elements:
        if item in seen:
            return False
        seen.add(item)
    return True
