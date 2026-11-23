def frequency_lists(list1):
    dic_data = {}
    flattened_list = [item for sublist in list1 for item in sublist]
    
    for num in flattened_list:
        if num in dic_data:
            dic_data[num] += 1
        else:
            dic_data[num] = 1
    
    return dic_data
