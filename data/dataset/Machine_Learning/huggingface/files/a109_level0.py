def sum_of_subarray_products(arr):
    """
    Calculate the sum of products of all possible subarrays of the given array.

    Parameters:
    arr (list): A list of integers.

    Returns:
    int: The sum of products of all subarrays.
    """
    n = len(arr)
    total_sum = 0

    # Iterate through all possible starting points of subarrays
    for i in range(n):
        product = 1  # Initialize product for the current subarray
        # Iterate through all possible ending points of subarrays
        for j in range(i, n):
            product *= arr[j]  # Update product for the current subarray
            total_sum += product  # Add the product to the total sum

    return total_sum

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3],  # Normal case
        [1],        # Single element
        [],         # Empty array
        [0, 0, 0],  # All zeros
        [2, 3, 4],  # Another normal case
    ]

    for test in test_cases:
        result = sum_of_subarray_products(test)
        print(f"Input: {test}")
        print(f"Sum of subarray products: {result}")
        print("---")
