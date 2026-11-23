def rearrange_tuples_based_on_order(input_list, order_list):
    # Create a dictionary to map keys to their corresponding values
    key_value_map = {k: v for k, v in input_list}
    # Reorder the tuples based on the provided order list
    reordered_tuples = []
    for key in order_list:
        if key in key_value_map:
            reordered_tuples.append((key, key_value_map[key]))
    return reordered_tuples
