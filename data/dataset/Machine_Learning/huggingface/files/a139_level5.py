def count_unique_sublists(input_list):
    frequency_map = {}
    for sublist in input_list:
        key = tuple(sublist)
        if key not in frequency_map:
            frequency_map[key] = 0
        frequency_map[key] += 1
    return frequency_map
