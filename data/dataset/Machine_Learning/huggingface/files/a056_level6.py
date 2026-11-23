def assign_freq(test_list):
    """
    Assign frequency to elements in the list using a dictionary.
    :param test_list: The list to calculate frequencies for
    :return: A string representation of the list with frequencies
    """
    freq_dict = {}
    for item in test_list:
        if item in freq_dict:
            freq_dict[item] += 1
        else:
            freq_dict[item] = 1
    result = [(item, count) for item, count in freq_dict.items()]
    return str(result)
