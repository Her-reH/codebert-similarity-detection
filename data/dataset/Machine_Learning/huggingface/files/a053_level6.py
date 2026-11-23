def group_keyvalue(pairs):
    """
    Groups key-value pairs into a dictionary where each key maps to a list of values.
    :param pairs: A list of key-value tuples
    :return: A dictionary with grouped values
    """
    grouped = {}
    for key, value in pairs:
        if key not in grouped:
            grouped[key] = []
        grouped[key].append(value)
    return grouped
