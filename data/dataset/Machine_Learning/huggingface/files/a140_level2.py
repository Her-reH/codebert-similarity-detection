def flatten_matrix(input_matrix):
    flattened = [element for sublist in input_matrix for element in sublist]
    result = list(zip(*flattened))
    return str(result)
