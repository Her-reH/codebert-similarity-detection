def re_arrange_tuples(test_list, ord_list):
    # Create a dictionary from the list of tuples
    temp_dict = dict(test_list)
    
    # Reorder the tuples based on the order list
    rearranged_list = []
    for key in ord_list:
        rearranged_list.append((key, temp_dict[key]))
    
    return rearranged_list
