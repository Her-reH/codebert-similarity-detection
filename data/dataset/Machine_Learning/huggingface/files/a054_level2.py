def count_frequencies(nested_list):
    flattened_list = [element for inner_list in nested_list for element in inner_list]
    frequency_dict = {}
    for item in flattened_list:
        if item in frequency_dict.keys():
            frequency_dict[item] += 1
        else:
            key = item
            value = 1
            frequency_dict[key] = value
    return frequency_dict
