def re_arrange_tuples(test_list, ord_list):
    # Convert the list of tuples into a dictionary for easy access
    temp = dict(test_list)
    # Reorder the tuples based on the specified order list
    res = [(key, temp[key]) for key in ord_list]
    # Return the rearranged list of tuples
    return (res)
