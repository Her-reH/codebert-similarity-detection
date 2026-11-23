def empty_tuple(input_tuple):
    temp_list = list(input_tuple)
    temp_list.clear()
    input_tuple = tuple(temp_list)
    return input_tuple
