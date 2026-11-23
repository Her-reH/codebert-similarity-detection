def frequency_lists(list1):
    # Flatten the nested list into a single list
    list1 = [item for sublist in list1 for item in sublist]
    # Initialize an empty dictionary to store frequencies
    dic_data = {}
    # Iterate through each number in the flattened list
    for num in list1:
        # If the number is already in the dictionary, increment its count
        if num in dic_data.keys():
            dic_data[num] += 1
        else:
            # If the number is not in the dictionary, add it with a count of 1
            key = num
            value = 1
            dic_data[key] = value
    # Return the dictionary with frequency counts
    return dic_data
