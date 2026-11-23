def find_max_path(triangle, size):
    # Start from the second last row and move upwards
    for i in range(size - 2, -1, -1):
        for j in range(len(triangle[i])):
            # Update the current cell with the maximum of the two adjacent cells below it
            triangle[i][j] += max(triangle[i + 1][j], triangle[i + 1][j + 1])
    # The maximum sum will be at the top of the triangle
    return triangle[0][0]
