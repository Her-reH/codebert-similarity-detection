def create_spiral_matrix(size):
    if size <= 0:
        return []
    spiral = [row[:] for row in [[0] * size] * size]
    start_row = 0
    end_row = size - 1
    start_col = 0
    end_col = size - 1
    value = 1
    while True:
        if value > size * size:
            break
        for col in range(start_col, end_col + 1):
            spiral[start_row][col] = value
            value += 1
        start_row += 1
        for row in range(start_row, end_row + 1):
            spiral[row][end_col] = value
            value += 1
        end_col -= 1
        for col in range(end_col, start_col - 1, -1):
            spiral[end_row][col] = value
            value += 1
        end_row -= 1
        for row in range(end_row, start_row - 1, -1):
            spiral[row][start_col] = value
            value += 1
        start_col += 1
    return spiral
