def zigzag_pattern(row, col):
    if (row == 0 and col == 0):
        return 1
    if (col == 0):
        return 0
    return zigzag_pattern(row, col - 1) + zigzag_pattern(row - 1, row - col)
