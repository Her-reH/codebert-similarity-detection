from collections import Counter

def sum_of_repeated_elements(arr: list) -> int:
    """
    Calculate the sum of repeated elements in a given array.

    Parameters:
    arr (list): A list of integers.

    Returns:
    int: The sum of repeated elements.
    """
    # Handle edge case: empty array
    if not arr:
        return 0

    # Count the frequency of each element
    frequency = Counter(arr)

    # Filter elements that appear more than once and sum them
    repeated_sum = sum(num for num, count in frequency.items() if count > 1)

    return repeated_sum

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3, 2, 4, 3, 5],  # Normal case
        [1, 1, 1, 1],           # All elements are the same
        [],                     # Empty array
        [1, 2, 3, 4],           # No repeated elements
        [5, 5, 6, 6, 7, 7],     # Multiple repeated elements
    ]

    for test in test_cases:
        result = sum_of_repeated_elements(test)
        print(f"Input: {test}")
        print(f"Sum of repeated elements: {result}")
        print("---")
