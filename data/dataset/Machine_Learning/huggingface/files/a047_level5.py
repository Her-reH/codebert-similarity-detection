def clear_tuple(test_tup):
    # Convert the tuple to a list and clear it
    temp_list = list(test_tup)
    while temp_list:
        temp_list.pop()
    # Convert the empty list back to a tuple
    return tuple(temp_list)
