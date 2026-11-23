def delete_column(matrix, col_index):
    for row in matrix:
        del row[col_index]
    return matrix
