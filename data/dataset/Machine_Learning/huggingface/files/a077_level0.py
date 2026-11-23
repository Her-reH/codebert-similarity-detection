def count_subsequences_with_product_less_than_k(arr: list, k: int) -> int:
    """
    Count the number of subsequences in a non-negative array where the product of elements is less than k.

    Parameters:
    arr (list): A list of non-negative integers.
    k (int): The threshold value for the product.

    Returns:
    int: The number of valid subsequences.
    """
    # Edge case: If k is 0 or negative, no valid subsequences exist
    if k <= 0:
        return 0

    # Initialize the count of valid subsequences
    count = 0

    # Sort the array to handle the problem efficiently
    arr.sort()

    # Use a sliding window approach to count valid subsequences
    left = 0
    product = 1

    for right in range(len(arr)):
        # Update the product with the current element
        product *= arr[right]

        # If the product exceeds or equals k, move the left pointer
        while product >= k and left <= right:
            product //= arr[left]
            left += 1

        # Add the number of valid subsequences ending at the current right index
        count += right - left + 1

    return count


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4], 10),  # Normal case
        ([1, 1, 1], 2),      # All elements are the same
        ([], 5),             # Empty array
        ([5], 5),            # Single element
        ([2, 3, 4], 1),      # No valid subsequences
        ([1, 2, 3], 100)     # All subsequences are valid
    ]

    for arr, k in test_cases:
        result = count_subsequences_with_product_less_than_k(arr, k)
        print(f"Input array: {arr}, k: {k}")
        print(f"Number of subsequences with product < {k}: {result}")
        print("---")
