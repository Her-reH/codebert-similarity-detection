def matrix_to_list(test_list):
    # Flatten the nested list into a single list
    temp = [ele for sub in test_list for ele in sub]
    # Transpose the flattened list and convert it into tuples
    res = list(zip(*temp))
    # Return the result as a string representation
    return (str(res))
