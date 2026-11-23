def rearrange_tuples(input_list, order_list):
    # Create a dictionary from the input list of tuples
    dict_from_list = {k: v for k, v in input_list}
    # Reorder the tuples based on the order list
    reordered_tuples = [(item, dict_from_list[item]) for item in order_list]
    return reordered_tuples
