def find_max_sum(matrix):
    """
    Calculate the maximum sum of elements in any sublist of a given 2D list.
    :param matrix: A 2D list of integers
    :return: The maximum sum of elements in any sublist
    """
    max_sum = float('-inf')  # Initialize with negative infinity
    for row in matrix:
        current_sum = sum(row)  # Use built-in sum function for efficiency
        if current_sum > max_sum:
            max_sum = current_sum
    return max_sum
