def extract_unique_elements(nested_list):
    """
    Extracts unique elements from a nested list while preserving order.
    :param nested_list: A list of lists containing elements
    :return: A list of unique elements in the order they first appeared
    """
    seen = {}
    result = []
    for sublist in nested_list:
        for item in sublist:
            if item not in seen:
                seen[item] = True
                result.append(item)
    return result
