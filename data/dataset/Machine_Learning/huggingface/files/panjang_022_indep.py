from sklearn.linear_model import LogisticRegression
import sys
import os
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import json
import matplotlib.pyplot as plt
import random
from collections import Counter
import joblib
import numpy as np


from collections import Counter

def min_subsets_with_distinct_elements(arr: list) -> int:
    """
    Find the minimum number of subsets with distinct elements.

    Parameters:
    arr (list): A list of elements (can be integers, strings, etc.).

    Returns:
    int: The minimum number of subsets required.
    """
    # Handle edge case: empty list
    if not arr:
        return 0

    # Count the frequency of each element in the list
    frequency = Counter(arr)

    # The minimum number of subsets is the maximum frequency
    return max(frequency.values())

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3, 1, 2, 3],  # Normal case
        [1, 1, 1, 1],        # All elements are the same
        [],                  # Empty list
        [1, 2, 3, 4],        # All elements are unique
        [1, 1, 2, 2, 3, 3],  # Mixed frequencies
        ["a", "b", "a", "c"] # Works with strings too
    ]

    for test in test_cases:
        result = min_subsets_with_distinct_elements(test)
        print(f"Input: {test}")
        print(f"Minimum subsets: {result}")
        print("---")

def are_lines_parallel(line1, line2):
    """
    Check if two given lines are parallel.

    Parameters:
    line1 (tuple): A tuple (a1, b1, c1) representing the first line in the form a1x + b1y + c1 = 0.
    line2 (tuple): A tuple (a2, b2, c2) representing the second line in the form a2x + b2y + c2 = 0.

    Returns:
    bool: True if the lines are parallel, False otherwise.
    """
    # Extract coefficients from the lines
    a1, b1, _ = line1
    a2, b2, _ = line2

    # Two lines are parallel if their slopes are equal.
    # The slope of a line in the form ax + by + c = 0 is -a/b.
    # To avoid division by zero, we compare the cross product of the coefficients:
    # a1 * b2 == a2 * b1
    return a1 * b2 == a2 * b1

# Example usage
if __name__ == "__main__":
    # Test cases
    line1 = (2, 3, 5)  # 2x + 3y + 5 = 0
    line2 = (4, 6, 7)  # 4x + 6y + 7 = 0 (parallel to line1)
    line3 = (1, 2, 3)  # x + 2y + 3 = 0 (not parallel to line1)

    print(f"Are line1 and line2 parallel? {are_lines_parallel(line1, line2)}")  # Expected: True
    print(f"Are line1 and line3 parallel? {are_lines_parallel(line1, line3)}")  # Expected: False

def max_difference(binary_str: str) -> int:
    """
    Find the maximum difference between the number of 0s and 1s in any substring of the given binary string.

    Parameters:
    binary_str (str): The input binary string.

    Returns:
    int: The maximum difference between the number of 0s and 1s in any substring.
    """
    # Handle edge case: empty string
    if not binary_str:
        return 0

    max_diff = 0  # Initialize the maximum difference
    current_diff = 0  # Track the current difference

    for char in binary_str:
        # Update the current difference:
        # +1 for '0', -1 for '1'
        if char == '0':
            current_diff += 1
        elif char == '1':
            current_diff -= 1

        # Reset current_diff if it becomes negative
        if current_diff < 0:
            current_diff = 0

        # Update max_diff if current_diff is greater
        if current_diff > max_diff:
            max_diff = current_diff

    return max_diff


# Test cases
if __name__ == "__main__":
    test_cases = [
        "11000010001",  # Expected: 3 (substring "00001")
        "1111",         # Expected: 0 (all 1s)
        "0000",         # Expected: 4 (all 0s)
        "101010",       # Expected: 1 (substring "0" or "1")
        "",             # Expected: 0 (empty string)
        "1001001",      # Expected: 2 (substring "00")
    ]

    for test in test_cases:
        result = max_difference(test)
        print(f"Input: {test}")
        print(f"Maximum difference: {result}")
        print("---")

def exponentiate_tuples(tuple1: tuple, tuple2: tuple) -> tuple:
    """
    Perform element-wise exponentiation of two tuples.

    Parameters:
    tuple1 (tuple): The base tuple.
    tuple2 (tuple): The exponent tuple.

    Returns:
    tuple: A new tuple with the results of element-wise exponentiation.

    Raises:
    ValueError: If the tuples are of unequal length or contain non-numeric elements.
    """
    # Check if tuples are of equal length
    if len(tuple1) != len(tuple2):
        raise ValueError("Tuples must be of equal length.")

    # Check if all elements are numeric (int or float)
    if not all(isinstance(x, (int, float)) for x in tuple1 + tuple2):
        raise ValueError("Tuples must contain only numeric elements.")

    # Perform element-wise exponentiation
    result = tuple(base ** exponent for base, exponent in zip(tuple1, tuple2))

    return result


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ((2, 3, 4), (1, 2, 3)),  # Normal case
        ((1, 2), (3, 4)),        # Smaller tuples
        ((0, 5), (1, 0)),        # Edge case with zero
        ((2.5, 3.0), (2, 3)),    # Floats and integers
    ]

    for tuple1, tuple2 in test_cases:
        try:
            result = exponentiate_tuples(tuple1, tuple2)
            print(f"Input: {tuple1}, {tuple2}")
            print(f"Result: {result}")
            print("---")
        except ValueError as e:
            print(f"Error: {e}")
            print("---")


if __name__ == "__main__":
    pass
