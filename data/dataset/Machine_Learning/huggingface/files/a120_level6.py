def sum_nested_list(items):
    """
    Calculate the sum of all elements in a nested list.
    :param items: The nested list to sum
    :return: The total sum of all elements
    """
    return sum(
        sum_nested_list(item) if isinstance(item, list) else item
        for item in items
    )
