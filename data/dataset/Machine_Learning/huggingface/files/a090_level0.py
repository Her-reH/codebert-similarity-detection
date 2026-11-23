def generate_spiral_matrix(n: int) -> list[list[int]]:
    """
    Generate an n x n matrix filled with elements from 1 to n^2 in spiral order.

    Parameters:
    n (int): The size of the square matrix.

    Returns:
    list[list[int]]: The generated spiral matrix.
    """
    # Handle invalid input
    if n <= 0:
        return []

    # Initialize an n x n matrix filled with zeros
    matrix = [[0 for _ in range(n)] for _ in range(n)]

    # Define the starting and ending boundaries
    start_row, end_row = 0, n - 1
    start_col, end_col = 0, n - 1

    # Initialize the current number to fill in the matrix
    current_number = 1

    while start_row <= end_row and start_col <= end_col:
        # Fill the top row from left to right
        for i in range(start_col, end_col + 1):
            matrix[start_row][i] = current_number
            current_number += 1
        start_row += 1

        # Fill the right column from top to bottom
        for i in range(start_row, end_row + 1):
            matrix[i][end_col] = current_number
            current_number += 1
        end_col -= 1

        # Fill the bottom row from right to left
        if start_row <= end_row:
            for i in range(end_col, start_col - 1, -1):
                matrix[end_row][i] = current_number
                current_number += 1
            end_row -= 1

        # Fill the left column from bottom to top
        if start_col <= end_col:
            for i in range(end_row, start_row - 1, -1):
                matrix[i][start_col] = current_number
                current_number += 1
            start_col += 1

    return matrix


# Test cases
if __name__ == "__main__":
    # Test with n = 3
    print("n = 3:")
    for row in generate_spiral_matrix(3):
        print(row)

    # Test with n = 1
    print("\nn = 1:")
    for row in generate_spiral_matrix(1):
        print(row)

    # Test with n = 4
    print("\nn = 4:")
    for row in generate_spiral_matrix(4):
        print(row)

    # Test with invalid input (n = 0)
    print("\nn = 0:")
    print(generate_spiral_matrix(0))
