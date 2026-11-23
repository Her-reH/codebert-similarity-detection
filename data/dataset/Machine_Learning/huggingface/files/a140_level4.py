def matrix_to_list(test_list):
    # Flatten the nested list
    flattened = [element for sublist in test_list for element in sublist]
    # Transpose the flattened list
    transposed = list(zip(*flattened))
    # Convert the result to a string
    result = str(transposed)
    return result
