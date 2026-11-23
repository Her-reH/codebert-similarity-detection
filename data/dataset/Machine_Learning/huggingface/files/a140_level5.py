def flatten_and_transpose(matrix):
    flattened = []
    for row in matrix:
        flattened.extend(row)
    transposed = list(map(tuple, zip(*flattened)))
    return str(transposed)
