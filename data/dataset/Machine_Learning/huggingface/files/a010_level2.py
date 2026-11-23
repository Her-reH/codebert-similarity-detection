def rearrange_tuples(input_list, order_list):
    temp_dict = dict(input_list)
    result = [(item, temp_dict[item]) for item in order_list]
    return result
