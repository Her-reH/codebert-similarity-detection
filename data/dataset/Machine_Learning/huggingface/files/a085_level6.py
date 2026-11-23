def remove_column(matrix, col_index):
    """
    Remove a specific column from a 2D list.
    :param matrix: The 2D list from which to remove the column
    :param col_index: The index of the column to remove
    :return: The modified 2D list with the column removed
    """
    return [row[:col_index] + row[col_index+1:] for row in matrix]
