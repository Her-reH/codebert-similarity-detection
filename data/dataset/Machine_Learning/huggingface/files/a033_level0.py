def max_sum_in_triangle(triangle: list[list[int]]) -> int:
    """
    Find the maximum sum in a given right triangle of numbers.

    The function uses dynamic programming to efficiently compute the maximum sum
    by working from the bottom of the triangle upwards.

    Parameters:
    triangle (list[list[int]]): A right triangle represented as a list of lists,
                                where each row contains one more element than the previous.

    Returns:
    int: The maximum sum from the top to the bottom of the triangle.
    """
    # Edge case: If the triangle is empty, return 0
    if not triangle:
        return 0

    # Start from the second-to-last row and move upwards
    for row in range(len(triangle) - 2, -1, -1):
        for col in range(len(triangle[row])):
            # Update the current cell with the maximum of the two possible paths below it
            triangle[row][col] += max(triangle[row + 1][col], triangle[row + 1][col + 1])

    # The maximum sum is now stored at the top of the triangle
    return triangle[0][0]


# Example usage
if __name__ == "__main__":
    # Test cases
    triangle1 = [
        [2],
        [4, 1],
        [3, 2, 7],
        [1, 5, 3, 2]
    ]

    triangle2 = [
        [5],
        [9, 6],
        [4, 6, 8],
        [0, 7, 1, 5]
    ]

    triangle3 = [
        [1]
    ]

    triangle4 = []  # Empty triangle

    # Test the function
    print("Maximum sum for triangle1:", max_sum_in_triangle(triangle1))  # Expected: 16
    print("Maximum sum for triangle2:", max_sum_in_triangle(triangle2))  # Expected: 26
    print("Maximum sum for triangle3:", max_sum_in_triangle(triangle3))  # Expected: 1
    print("Maximum sum for triangle4:", max_sum_in_triangle(triangle4))  # Expected: 0
