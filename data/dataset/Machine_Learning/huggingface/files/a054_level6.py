def count_frequencies(nested_list):
    """
    Count the frequency of elements in a nested list.
    :param nested_list: A list of lists containing elements
    :return: A dictionary with elements as keys and their frequencies as values
    """
    flat_list = sum(nested_list, [])  # Flatten the nested list
    frequency_dict = {}
    for element in flat_list:
        frequency_dict[element] = frequency_dict.get(element, 0) + 1
    return frequency_dict
