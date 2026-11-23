def sum_of_three_lowest_positive(numbers: list) -> int:
    """
    Calculate the sum of the three lowest positive numbers in a given list.

    Parameters:
    numbers (list): A list of numbers (can include positive, negative, or zero values).

    Returns:
    int: The sum of the three lowest positive numbers. If there are fewer than three positive numbers, returns the sum of all available positive numbers.
    """
    # Filter out non-positive numbers (negative and zero)
    positive_numbers = [num for num in numbers if num > 0]

    # Handle edge cases where there are fewer than three positive numbers
    if len(positive_numbers) < 3:
        return sum(positive_numbers)  # Return the sum of all available positive numbers

    # Sort the positive numbers in ascending order
    sorted_positive_numbers = sorted(positive_numbers)

    # Sum the first three numbers (the three lowest positive numbers)
    return sum(sorted_positive_numbers[:3])

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3, 4, 5],  # Normal case
        [-1, -2, -3, 4, 5],  # Contains negative numbers
        [0, 0, 1, 2],  # Contains zeros
        [10],  # Only one positive number
        [-1, -2, -3],  # No positive numbers
        [5, 1, 3, 2, 4]  # Unsorted list
    ]

    for test in test_cases:
        result = sum_of_three_lowest_positive(test)
        print(f"Input: {test}")
        print(f"Sum of the three lowest positive numbers: {result}")
        print("---")
