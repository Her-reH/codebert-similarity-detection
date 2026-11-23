def longest_subsequence_with_diff_one(arr: list) -> int:
    """
    Find the length of the longest subsequence where the difference between adjacent elements is one.

    Parameters:
    arr (list): A list of integers.

    Returns:
    int: The length of the longest subsequence with adjacent difference of one.
    """
    # Handle edge case: empty array
    if not arr:
        return 0

    # Use a dictionary to store the length of the longest subsequence ending at each number
    dp = {}

    for num in arr:
        # Check if the previous number (num - 1) exists in the dictionary
        if num - 1 in dp:
            # If it exists, extend the subsequence ending at num - 1
            dp[num] = dp[num - 1] + 1
        else:
            # Otherwise, start a new subsequence
            dp[num] = 1

    # The result is the maximum value in the dictionary
    return max(dp.values())

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3, 4, 5],  # Normal case
        [5, 4, 3, 2, 1],  # Reverse order
        [1, 3, 5, 7, 9],  # No valid subsequence
        [],               # Empty array
        [1],              # Single element
        [1, 2, 2, 3, 3, 4],  # Duplicates
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]  # Long descending sequence
    ]

    for test in test_cases:
        result = longest_subsequence_with_diff_one(test)
        print(f"Input: {test}")
        print(f"Longest subsequence length: {result}")
        print("---")
