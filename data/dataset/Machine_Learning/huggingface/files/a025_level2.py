def filter_non_matching_tuples(list_a, list_b):
    filtered_list = [item for item in list_a if item not in list_b]
    return filtered_list
