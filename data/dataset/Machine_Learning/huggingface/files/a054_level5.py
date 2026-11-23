def count_frequencies(nested_list):
    flattened_list = []
    for sublist in nested_list:
        flattened_list.extend(sublist)
    
    frequency_dict = {}
    for item in flattened_list:
        frequency_dict[item] = frequency_dict.get(item, 0) + 1
    
    return frequency_dict
